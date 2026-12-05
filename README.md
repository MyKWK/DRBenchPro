# AISearch Deep Research 评测数据集

这套数据用于评估系统能否从项目原文中查找、核对并综合事实，回答开放式研究问题。语料来自「AISearch测试检索」空间的模拟项目，包含 **591 份原始文件、5 道研究题和 118 条评测要点**。

五道题分别围绕星桥知识接入、青岚岗位与梯队、同舟团队实践、合序组织协作和澄明会议改善，统一以 2026 年 11 月 27 日为截止日期。

## 数据位置

评测数据集中在 [data-for-YD](data-for-YD/)。

| 内容 | 位置 | 说明 |
| --- | --- | --- |
| 项目原文 | [AISearch测试检索](data-for-YD/AISearch测试检索/) | 保留原目录层级和文件名，含 529 份 Markdown、31 份 Excel 和 31 份 PDF。 |
| 研究题面 | [queries.jsonl](data-for-YD/aisearch-benchmark/queries.jsonl) | 每行一道题，包含题目 ID 和自然语言问题。 |
| 评测文件 | [cases.jsonl](data-for-YD/aisearch-benchmark/cases.jsonl) | 每行一道题，沿用 DRBench Pro 的字段格式。每题有一棵参考树，每条边对应一项评测要点。 |
| 原文证据 | [evidence.jsonl](data-for-YD/aisearch-benchmark/evidence.jsonl) | 按题目 ID 和要点 ID 关联 140 处原文摘录，附仓库相对路径、Markdown 行号或 PDF 页码。 |
| 参考树预览 | [reference-trees](data-for-YD/aisearch-benchmark/reference-trees/) | 五份可直接阅读的 Markdown，按层级展开评测要点并链接原文。 |

## 如何使用

给被测系统提供题面和项目原文。评审使用评测文件核对报告覆盖了哪些要点，并通过证据文件回查出处。五棵树的分层情况和评审口径见 [评测数据说明](data-for-YD/aisearch-benchmark/README.md)。

本仓库基于 DRBench Pro，复用其评测文件格式和评分工具。原版基准及其说明见 [DRBench Pro 数据说明](data-for-YD/README.md) 和 [上游项目](https://github.com/ZJU-REAL/DRBenchPro)。

## 评测配置

从仓库根目录启动时，[judge-hash.application.toml](judge-hash.application.toml) 同时管理裁判模型、请求设置和广度／深度权重。API 密钥和接口地址通过环境变量提供。评测命令可用 `--config` 选择另一份 TOML，分别保存不同实验的参数。 [评测运行说明](src/drbenchpro/evaluation/README.md) · [权重与评分说明](src/drbenchpro/metrics/README.md)
