"""Configuration without embedding credentials in artifacts."""
import math
import os
import tomllib
from importlib.resources import files
from pathlib import Path

import yaml


JUDGE_APPLICATION = "judge-hash.application.toml"


def judge_application_path(path=None):
    if path is not None:
        return Path(path)
    default = Path(JUDGE_APPLICATION)
    return default if default.exists() else None


def load_judge_application(path):
    if path is None:
        return {}
    with Path(path).open("rb") as stream:
        config = tomllib.load(stream)
    unknown = config.keys() - {"judge", "metrics"}
    if unknown:
        raise ValueError("Unknown application configuration sections: " + ", ".join(sorted(unknown)))
    for section, settings in config.items():
        if not isinstance(settings, dict):
            raise ValueError(f"[{section}] must be a TOML table")
    if "metrics" in config:
        from drbenchpro.metrics.coverage import resolve_parameters
        config["metrics"] = resolve_parameters(config["metrics"])
    return config


def _apply_judge_overrides(defaults, judge):
    unknown = judge.keys() - defaults.keys()
    if unknown:
        raise ValueError("Unknown [judge] options: " + ", ".join(sorted(unknown)))
    llm = judge.get("llm", {})
    if not isinstance(llm, dict):
        raise ValueError("[judge.llm] must be a TOML table")
    unknown = llm.keys() - (defaults["llm"].keys() | {"model"})
    if unknown:
        raise ValueError("Unknown [judge.llm] options: " + ", ".join(sorted(unknown))
                         + ". Use environment variables for API keys and base URLs.")
    config = {**defaults, **judge, "llm": {**defaults["llm"], **llm}}
    if type(config["chunk_size"]) is not int or config["chunk_size"] < 0:
        raise ValueError("[judge].chunk_size must be a nonnegative integer")
    retry_sizes = config["retry_chunk_sizes"]
    if not isinstance(retry_sizes, list) or any(type(size) is not int or size < 1 for size in retry_sizes):
        raise ValueError("[judge].retry_chunk_sizes must be an array of positive integers")
    for key, value in llm.items():
        default = defaults["llm"].get(key, "")
        if key in {"temperature", "timeout", "backoff_seconds"}:
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"[judge.llm].{key} must be a finite number")
        elif type(value) is not type(default):
            raise ValueError(f"Invalid type for [judge.llm].{key}")
        if (key.endswith("_env") and not value.strip()
                or key in {"timeout", "max_retries"} and value <= 0
                or key == "backoff_seconds" and value < 0
                or key == "temperature" and not 0 <= value <= 2):
            raise ValueError(f"Invalid value for [judge.llm].{key}")
    return config


def load_config(kind, path=None):
    application_path = None
    if kind == "evaluation" and (path is None or Path(path).suffix.lower() == ".toml"):
        application_path = judge_application_path(path)
        path = None
    resource = Path(path) if path else files("drbenchpro").joinpath("resources", "configs", kind + ".yaml")
    config = yaml.safe_load(resource.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("Configuration must be a mapping")
    if application_path is not None:
        judge = load_judge_application(application_path).get("judge", {})
        config = _apply_judge_overrides(config, judge)
    return config


def resolve_model(config):
    settings = dict(config)
    for field, default_env in (("api_key", "MODEL_API_KEY"), ("base_url", "MODEL_BASE_URL"), ("model", "MODEL_NAME")):
        settings[field] = str(settings.get(field) or os.getenv(settings.get(field + "_env", default_env), "")).strip()
        if not settings[field]:
            raise ValueError(f"Set {settings.get(field + '_env', default_env)} or config {field}")
    return settings

def public_settings(value):
    if isinstance(value, dict):
        return {k: public_settings(v) for k, v in value.items() if k.lower() not in {"api_key", "authorization", "headers", "token", "password"}}
    if isinstance(value, list):
        return [public_settings(v) for v in value]
    return value
