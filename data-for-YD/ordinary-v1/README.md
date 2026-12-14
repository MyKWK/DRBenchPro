# AIA 普通方案一期 · 100 题

数据仅来自 AISearch测试检索空间的脱敏文档。含确认样例 001。单文档 001–035，跨文档 036–060，含旧版干扰的跨文档题 061–075，找文档 076–085，不可答 086–100。无线上会话、真实事故或外部知识源。

## 使用

原文位于仓库中的 [AISearch测试检索](../AISearch测试检索/)。documents.map.jsonl 关联文档 ID、原文相对路径、MD5 和切片 ID。local-v1.sqlite 为本地切片全文索引，sag_chunks.jsonl 保存已有 SAG 切片。

- 被测系统只读 queries.jsonl 的 query。按 id 关联结果，不向被测系统提供其他文件。
- 评分端读取 v1_cases.jsonl。来源为 space，doc_id 为 space_files.id。找文档题只核对文件，故没有标准片段和事实。不可答题以 answerable=false 标记，三个 gold 数组为空，考察能否明确指出材料不足。
- bindings.jsonl 同题号关联文档路径、MD5、引文及索引。offset 为 Markdown 原文从 0 起算的字符偏移。distractor 只用于检查错误答案。不可答题的 context_path 仅指选题背景，并非答案来源。
- 语料范围为原测试空间 591 份文件，题目选自 Markdown。共引用 87 份标准文档，301 条评分事实，195 处标准证据。所有证据可回查原文和本地全文索引，其中 16 处也匹配已有 SAG 切片。
- local_chunk_id 对应 local-v1.sqlite，sag_chunk_id 对应已有的 sag_chunks。ES 目标索引及版本未确认，主文件按 V1 保留 chunk_id=null。使用目标索引时按 doc_id 和 quote 重新定位，未绑定须单列报错，不能计作系统漏召回。未运行正式检索评测，未填写未经核实的 ES manifest。
- Kimi 的逐题语义审核见 kimi_review.jsonl。audit.json 记录 Kimi 校验程序的逐题检查结果，case_index 从 1 开始。抽查题号为 007、017、029、038、049、055、063、072、082、094。此次不代表被测系统的得分。

## 生成和质检参数

ZCode 使用 glm-5.4 High，--mode plan --json --no-color，--cwd 指向各批次空目录，--prompt 为对应批次的脱敏任务文本。KimiCode 使用 -m kimi-code/k3.1-pro，thinking effort 为 high，语义质检使用 --output-format stream-json，核验程序任务使用 --output-format text，-p 为各批任务文本。未使用其他模型替换。原始任务文本只在本地生产目录保留。
