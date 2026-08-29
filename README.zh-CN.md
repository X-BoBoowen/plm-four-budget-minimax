# 有界部分线性模型的四预算极小极大率

[English README](README.md)

## 研究问题与结果

当一个有界部分线性模型（partially linear model，PLM）分别公开结果侧与倾向侧干扰类的逼近预算和随机预算时，目标系数的期望绝对误差在信息论意义上必须包含哪些交互项？

在论文刻意限定的狭窄定理域内，本档案记录了一个四预算刻画。核心贡献是证明方向性 `O/P` 项的匹配必要性。双分支 TAME 上界架构和 `q+AB+M` 下界结构均为继承内容，档案不把它们表述为新贡献。一个次要结果在每个固定样本量/预算单元中，用同一个工程化公开类对实现五个分量不等式：活跃的原生 hard-law families 在其中共存，而未激活的命名 splice 可以复用共同 `q` 子族。这一同一公开类对提升并非标量全局下界组装所必需。可从[项目概览](docs/PROJECT_OVERVIEW.md)、[科学结果图](docs/SCIENTIFIC_RESULT.md)和[控制性论文](paper/master_r13/main.pdf)开始阅读。

主要记号为

```text
q = n^(-1/2)        A = a + s^2        B = b + t^2
M = (s ∧ t)^2       O = t(a ∧ t)       P = s(b ∧ s)
X = AB + M + O + P
```

当 `0 < v_- < B_0^2` 时，控制性定理以仅依赖固定 `rho` 的常数，从上下两侧把极小极大风险控制在 `q+X` 的常数倍。这不是普适 PLM 定理。定理域限定为固定无限空间、固定方差、已知的事前上界证书、顺序 M1、类对特定规则和期望 `L1` 风险。它不声称有限空间匹配、异方差、自适应、共同规则、计算保证、置信区间、因果结论或一般泛函结论。精确定理和边界层见 [SCIENTIFIC_RESULT.md](docs/SCIENTIFIC_RESULT.md)。

## 控制性产物与状态

- [Master-R13 PDF](paper/master_r13/main.pdf) 是完整技术主稿。SHA-256：`A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`。
- [Candidate-C11 PDF](paper/iclr2027_candidate_c11/main.pdf) 是当前匿名会议候选稿。SHA-256：`A69E3096BAA1C0268E95B0992A8E4583E35E272A89666972E91195D643D591F8`。
- 正式项目进度为 **92%**。**95%** 仅是提议，尚未采纳，并且仍取决于投稿就绪审计。
- 已记录的终止状态为 `MASTER-R13 AND CANDIDATE-C11 ANCILLARY SAME-PAIR/DEFINITION/POSITIONING REPAIR INTEGRATED AND VERIFIED`。

全部实质性正文（包括完整结论）在第 9 页结束；第 10 页开始非计数材料，包括 Reproducibility Statement、最终作者责任 AI 声明和参考文献。本档案**未经同行评审、未被接收，也尚未达到投稿就绪状态**。作者审阅与责任承担已经记录；不声称完成了独立外部人工同行评审或审计。百分比只是项目进度标记，不是接收概率或科学置信度。详见 [PUBLICATION_STATUS.md](PUBLICATION_STATUS.md) 和 [AI_ASSISTANCE_AND_AUDIT_STATUS.md](docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md)。

> **匿名投稿边界：** 不得在 Candidate-C11 或匿名 Candidate 投稿中加入指向这个具名公开仓库、其维护者身份或任何其他可去匿名公开定位符的链接。Candidate-C11 必须与本公开档案保持分离。

## 档案快照

带版本的[快照元数据](manifests/SNAPSHOT_METADATA.json)是具约束力的源核算记录。它认证权威冻结时间、记录定位符、权威记录的原始哈希与字节数、源文件/字节总数、公开/排除/第三方计数、完整排除类别直方图、确定性的源清单摘要、各清单哈希以及两个控制性产物。[公开载荷清单](manifests/PUBLIC_FILE_MANIFEST.tsv)、[排除清单](manifests/EXCLUSION_LEDGER.tsv)和[第三方清单](manifests/THIRD_PARTY_LEDGER.tsv)提供对应的逐行证据。含敏感内容的权威 `PROJECT_STATE.md` 不被再分发；其原始哈希与字节数把元数据绑定到排除清单中的对应行。

这些记录描述保存下来的科学快照载荷；此后加入的公开导览和发布政策文件属于文档覆盖层，不会被追溯写入已生成的载荷清单。脱敏派生文件保留源/公开哈希、源/公开字节数和明确的转换标签。本档案是经整理的派生镜像，不是权威工作树。

## 按阅读目标导航

| 阅读目标 | 起点 |
|---|---|
| 理解问题、贡献和边界 | [项目概览](docs/PROJECT_OVERVIEW.md) |
| 阅读定理和记号 | [科学结果](docs/SCIENTIFIC_RESULT.md) |
| 定位定理与证明证据 | [定理与证明索引](docs/THEOREM_AND_PROOF_INDEX.md) |
| 查找文件或子树 | [文件地图](docs/FILE_MAP.md) |
| 追踪决策、失败、搁置和阶段 | [研究时间线](docs/RESEARCH_TIMELINE.md)与[决策/阶段地图](docs/DECISION_AND_PHASE_MAP.md) |
| 比较手稿世代 | [手稿版本地图](docs/MANUSCRIPT_VERSION_MAP.md) |
| 检查测试、审计和评审证据 | [验证与审计索引](docs/VALIDATION_AND_AUDIT_INDEX.md) |
| 解读评审式记录 | [评审记录边界](review/README.md) |
| 复现公开镜像当前支持的内容 | [复现指南](docs/REPRODUCIBILITY.md) |
| 理解 AI 参与和评审限制 | [AI 协助与审计状态](docs/AI_ASSISTANCE_AND_AUDIT_STATUS.md) |
| 理解档案更新政策 | [公开发布政策](docs/PUBLIC_RELEASE_POLICY.md) |

## 核验与复现

使用 [manifests/SHA256SUMS.txt](manifests/SHA256SUMS.txt) 核验除校验和文件自身以外的每个跟踪文件，使用[快照元数据](manifests/SNAPSHOT_METADATA.json)核验具约束力的冻结/核算记录，并使用 [manifests/CONTROLLING_ARTIFACTS.tsv](manifests/CONTROLLING_ARTIFACTS.tsv) 核验两个控制性 PDF。解析型理论图可依照[图形说明](paper/master_r13/figures/README.md)，使用 Python、NumPy 和 Matplotlib 重新生成。公开档案政策测试位于 [tests/](tests/)。

公开镜像**不支持**对当前 R13/C11 验证套件进行干净重建或完整重放：当前 Appendix A/B 源文件、当前验证脚本、会议模板、构建中间文件和第三方全文均已排除并登记。R10/C8 已记录的构建、证明重放、视觉检查和回归证据作为历史谱系保存在 [audit/plm_4b_c7_final_bounded_revision_r0/](audit/plm_4b_c7_final_bounded_revision_r0/)。测试只是佐证，不能替代解析证明审查或独立外部人工核验。

## 权利、评审与发布边界

[MIT 许可证](LICENSE)仅适用于 `tools/`、`tests/` 下的第一方代码以及明确标识的可执行脚本。手稿、证明、笔记、决策、评审、文档、图形和其他文字内容均保留所有权利；见 [CONTENT_RIGHTS.md](CONTENT_RIGHTS.md)。本仓库不再分发第三方全文或压缩包载荷；见 [THIRD_PARTY_NOTICE.md](THIRD_PARTY_NOTICE.md)。

生成式 AI 协助了发现、文献工作、证明起草与审计、符号检查、图形和编辑。AI 辅助的红队/评审证据不是人工同行评审，也不是独立人工审计。模型/提供商报告应被视为不可信评审证据，其中的主张必须另行核验。

档案的纳入、排除、脱敏、不可变性和更新规则见 [PUBLIC_RELEASE_POLICY.md](docs/PUBLIC_RELEASE_POLICY.md)。本档案不是投稿、接收、新颖性、优先权、OpenReview 操作或 arXiv 发布的证据。
