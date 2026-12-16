# Deep Research 知识问询 · 老板题一期

共 100 道独立编号的问题。题目以业务负责人追问事实的口吻提出，答案需要结合多份材料辨析口径、还原变化或核对原因。排除请示、行政建议和代为决策。统一以 2026 年 11 月 27 日为截止日，其后的复核安排只作为计划。

## 自行测试

1. 只把 [queries.jsonl](queries.jsonl) 的 query 和 [AISearch 测试原文](../../AISearch测试检索/) 提供给被测系统。按 case_id 留存检索命中及回答。普通 V1 管线可用 [v1_queries.jsonl](v1_queries.jsonl)，其中题号字段为 id。两个文件题面与编号一致。
2. 盲测完成后打开 [逐题复核](逐题复核.html)，按题号查找参考答案、评分要点、文件和原文位置。纯文本版本见 [问题清单](问题清单.md) 和 [参考答案与评分树](参考答案与评分树.md)。不要将交付目录加入知识库。
3. 回答质量使用 [cases.jsonl](cases.jsonl)，依据 [evidence.jsonl](evidence.jsonl) 按 case_id 和 rubric_id 查找证据。每题三个分支分别给出判断、事实和进一步核实依据，另有一个综合解释，共 10 个要点。接受含义相同的说法。部分下层要点保留整段原文，只评估与上层判断相关的事实。允许明确指出证据不足。
4. 检索评估使用 [v1_cases.jsonl](v1_cases.jsonl) 的 gold_docs、gold_chunks、gold_claims 和 [bindings.jsonl](bindings.jsonl) 的文档与引文位置。文件路径相对 AISearch测试检索，行号从 1 开始，字符偏移从 0 开始。evidence.jsonl 的文件路径相对 DRBenchPro 仓库。

## 检索口径

[qrels.tsv](qrels.tsv) 为本地索引的已标正例，字段为 case_id、chunk_id、relevance。同题的同一切片只计一次。本地切片对应 [ordinary-v1](../../ordinary-v1/) 下的 local-v1.sqlite。另有 57 处引文在已有 sag_chunks.jsonl 的同文档内唯一匹配，已填入 sag_chunk_id。尚未核对生产索引，保留 V1 的 gold_chunks.chunk_id 为 null。更换切片或索引时依照 doc_id 和 quote 重新定位，把未绑定的证据单列报告。

按题分别在 K=5、10、30 截断去重后的切片排名。令 H 为命中的已标正例数量，G 为本题已标正例总数。固定返回 K 条时，Precision@K = H/K，Recall@K = H/G，F1@K = 2H/(K+G)。每项分别对题目取算术平均。保留每题结果。检索测试结果见 [基准报告](../基准/基准报告.md)。

## 数据范围与局限

- 语料映射共 591 个文件。出题使用其中 327 篇脱敏 Markdown 的开头节选，每篇最多取前 780 个字符，并剔除部分模板段落。最终引用 179 篇文档。按每题文档数统计为3 篇 7 题、4 篇 53 题、5 篇 33 题、6 篇 7 题。
- 共 1000 个评分要点，600 处题目与原文的关联，按文档和位置去重后为 341 处。每题六段引文，来自 3 至 6 篇文档。映射为 440 个题目与本地切片的组合。
- 证据集中在每篇的首个本地切片，正例集未穷尽其他等价段落。未标注命中可能同样有效，比较系统时应复核这些结果。这套数据主要检验跨文档综合和证据辨析，不能单独代表长文深处的检索效果。
- 逐题审核题面并去重，Grok 审核了全部入选题的参考解答、分支与引文。主审另对照原文抽查 20 题。见 [逐题审核](reviews.jsonl)、[抽查记录](主审抽查.md) 和 [统计](audit.json)。审核意见中的材料编号可用 reviews.jsonl 内的 reference_codes 对照题内评分点。退回题不计入正式集。数据按 DRBenchPro 和普通 V1 两种结构导出，独立于原有题库。

## 生成参数

- KimiCode 出题，模型 K3.1 Pro，配置为 High。参数 `kimi -m kimi-code/k3.1-pro --output-format text -p "当批出题要求与脱敏材料"`。
- Codex 逐题审核，检查知识问询范围、多来源需求、问题预设、自然程度与重复题意。
- MiniMax M4 High 生成解答、判断与引文选择。参数 `mcode exec --model minimax/MiniMax-M4 --effort high --advisor off --max-steps 1 --timeout 18m --output-format text --input -`。按引文编号解析文档和切片。评分点内引用的内部段号在导出时改为对应题内评分点编号。
- Cursor Agent 的 Grok 4.7 Extra-high 终审。参数 `agent --trust --model grok-4.7-xhigh --mode ask --print --output-format text "当批题目、标注和脱敏材料"`。伙伴在空目录中处理给定材料，任务文本和批次记录仅在本机工作目录保存。
