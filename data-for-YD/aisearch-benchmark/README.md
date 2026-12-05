# AISearch Deep Research 参考树

从「AISearch测试检索」空间原文选取五个项目主题。每题以一个项目为根，从阶段报告、核对单和复查记录中选出 10 条互补的知识分支，沿原文证据追到最多三层。每保留一条父子关系，就写成一条可独立判定的评测要点。题面只交代研究目标和截止时间，评审用树保留方向、细节、证据位置和条件。 [DRBench Pro §3.1–3.4](https://arxiv.org/html/2611.34852v1#S3)

| 主题 | 一级 | 二级 | 三级 | 评测要点 |
| --- | ---: | ---: | ---: | ---: |
| [星桥知识接入](reference-trees/aisearch-01-xingqiao.md) | 10 | 14 | 3 | 27 |
| [青岚岗位与梯队](reference-trees/aisearch-02-qinglan.md) | 10 | 11 | 2 | 23 |
| [同舟团队实践](reference-trees/aisearch-03-tongzhou.md) | 10 | 10 | 3 | 23 |
| [合序组织协作](reference-trees/aisearch-04-hexu.md) | 10 | 10 | 2 | 22 |
| [澄明会议改善](reference-trees/aisearch-05-chengming.md) | 10 | 10 | 3 | 23 |
| 合计 | 50 | 55 | 13 | 118 |

## 实验输入

- 将 [queries.jsonl](queries.jsonl) 和 [AISearch 原文目录](../AISearch测试检索/) 提供给被测系统。五题均以 2026 年 11 月 27 日为截止日。材料中安排的 12 月 4 日复核按计划事项判定。
- 由评审使用 [cases.jsonl](cases.jsonl)。每行一题，题目和评测要点的字段与官方样例一致。 [DRBench Pro 官方样例第 92 行](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro/viewer/cases/test?row=92)
- [evidence.jsonl](evidence.jsonl) 用题目 ID 和评测要点 ID 关联出处。每条出处含仓库相对路径、Markdown 行号或 PDF 页码，以及定位摘录。跨文档要点需要合并核对列出的证据。
- 五份 Markdown 从同一批 `cases.jsonl` 记录展开，便于人工阅览。评审可接受含义一致的表述，并依据原文核对每项陈述的时间、状态及适用条件。

这批树按原文证据密度选取下层关系，适合先用作试评。人工一致性和模型表现需通过实际报告验证。
