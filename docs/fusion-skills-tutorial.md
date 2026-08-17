# Fusion Skills 使用教程

本教程面向聚变领域科研人员，介绍如何安装、触发和使用 `fusion_skills` 库中的 16 个技能，覆盖从文献检索、论文阅读、数据分析、写作、绘图到审稿回复的完整科研流程。

## 目录

- [1. 安装与准备](#1-安装与准备)
- [2. 技能体系总览](#2-技能体系总览)
- [3. 共享知识库 fusion-shared](#3-共享知识库-fusion-shared)
- [4. 写作链路：writing → polishing → figure](#4-写作链路writing--polishing--figure)
- [5. 文献链路：academic-search → literature-pipeline → reader](#5-文献链路academic-search--literature-pipeline--reader)
- [6. 审稿链路：reviewer → response → statistics](#6-审稿链路reviewer--response--statistics)
- [7. 数据链路：data → experiment-log → proposal](#7-数据链路data--experiment-log--proposal)
- [8. 分析链路：data-analysis → diagnostics → machine-ops](#8-分析链路data-analysis--diagnostics--machine-ops)
- [9. 常见问题 (FAQ)](#9-常见问题-faq)

---

## 1. 安装与准备

### 1.1 前提

- 一个支持 `SKILL.md` 的 Agent（Claude Code、Codex、OpenClaw、OpenCode 等）。
- 需要运行 Python 脚本时，安装 Python 3.8+（`fusion-data-analysis` 的脚本为纯标准库，无需额外依赖）。
- 需要 `fusion-academic-search` 的 MCP 检索服务时，安装其依赖并配置 `PUBMED_EMAIL`。

### 1.2 安装

推荐用 `npx skills`（需 Node.js 18+）：

```bash
# 查看可安装技能
npx skills add 1679846776jmy-web/fusion_skills --list

# 全量安装到 Codex
npx skills add 1679846776jmy-web/fusion_skills --global --agent codex --skill '*' --yes --copy
```

或 clone 后手动复制（Claude Code 场景）：

```bash
git clone https://github.com/1679846776jmy-web/fusion_skills.git
```

**关键规则**：复制或引用整个技能目录，不要只复制 `SKILL.md`。许多技能依赖 `references/`、`static/`、`manifest.yaml`、脚本和 `fusion-shared/` 共享文件。

---

## 2. 技能体系总览

| 链路 | 技能 | 一句话定位 |
|------|------|-----------|
| 写作 | `fusion-writing` | 起草/重建手稿章节与投稿材料 |
| 写作 | `fusion-polishing` | 润色/翻译为聚变期刊风格英文 |
| 写作 | `fusion-figure` | 投稿级聚变科研图 |
| 文献 | `fusion-academic-search` | 聚变文献多源检索与核验 |
| 文献 | `fusion-literature-pipeline` | 自动化文献推送管线 |
| 文献 | `fusion-reader` | 论文全文阅读与参数提取 |
| 审稿 | `fusion-reviewer` | 模拟聚变审稿 |
| 审稿 | `fusion-response` | 审稿意见回复 |
| 审稿 | `fusion-statistics` | 放电统计与不确定度 |
| 数据 | `fusion-data` | 数据可用性 / IMAS / MDSplus / FAIR |
| 数据 | `fusion-experiment-log` | 放电日志 |
| 数据 | `fusion-proposal` | 聚变基金申报书 |
| 分析 | `fusion-data-analysis` | 平衡/剖面/输运/MHD/边缘分析 |
| 分析 | `fusion-diagnostics` | 8 种诊断分析 |
| 分析 | `fusion-machine-ops` | 装置运营与放电设计 |
| 共享 | `fusion-shared` | 术语/常数/参数/数据格式/装置库（共享，不单独触发） |

---

## 3. 共享知识库 fusion-shared

`fusion-shared` 是全库的单一事实来源，其他技能通过相对路径按需加载，**不要复制它的内容**。

| 文件 | 用途 |
|------|------|
| `core/terminology-ledger.md` | 353 条聚变术语双语对照 + 符号规范（H-mode、ELM、SOL、q_95、β_N、T_e 等） |
| `core/physics-constants.md` | 物理常数、聚变反应能量、单位约定与换算 |
| `core/parameter-definitions.md` | 标准参数定义（β_N、q_95、τ_E、n_GW、λ_q 等） |
| `core/data-formats.md` | eqdsk/G-file、MDSplus、IMAS/IDS、HDF5/NetCDF 字段规范 |
| `core/machine-database.md` | 主要装置参数库（EAST、DIII-D、NSTX-U、KSTAR、W7-X、JET、ITER、CFETR） |
| `core/consistency-sweep.md` | 论文一致性检查（术语/单位/数值/图表对账） |
| `journal-formats/*.md` | 7 种聚变期刊投稿格式 |

**示例**：写论文时不确定 `H-mode` 还是 `H mode`、`ELMs` 还是 `ELM's`，让 Agent 加载 `terminology-ledger.md`；引用装置参数前让 Agent 核对 `machine-database.md`。

---

## 4. 写作链路：writing → polishing → figure

### 4.1 从结果起草手稿（fusion-writing）

`fusion-writing` 按 `paper_type` 轴加载不同规范：

- `experimental`：装置描述段（机器参数、位形、加热方案）、放电选取逻辑、可重复性论述。
- `simulation`：模型方程、数值方法、网格/收敛性、基准验证。
- `diagnostic`：系统设计、标定方法、分辨率/视场、典型结果。
- `material`：材料/样品、辐照/dpa、氚滞留、表征方法。

**示例提示词**：

```text
根据这些 EAST 放电结果和图件，使用 fusion-writing 起草一篇 Nuclear Fusion 风格的摘要和实验方法段。
装置：EAST，I_p=0.6 MA，B_t=2.5 T，LSN 位形，NBI+LHCD 加热。
```

### 4.2 润色为期刊英文（fusion-polishing）

`fusion-polishing` 锁定聚变术语规范并扫描漂移：

```text
把这段中文放电结果润色成 PPCF 风格英文，保持学术含义不变，统一术语（H-mode、ELMs、q_95、β_N、T_e）。
```

### 4.3 生成科研图（fusion-figure）

`fusion-figure` 支持聚变特有图型：

```text
根据这个径向剖面 CSV（rho, Te, ne, q），使用 fusion-figure 生成投稿级的 Te/ne/q 剖面三面板图，导出 SVG 和 PNG。
```

图型参考见 `references/fusion-figure-types.md`（磁面图、径向剖面、时间演化、稳定性图、H-mode 转换图、偏滤器排热图、中子产额图），绘图工具见 `references/fusion-python-tools.md`（eqdsk 读取、freegs、matplotlib）。

---

## 5. 文献链路：academic-search → literature-pipeline → reader

### 5.1 检索聚变文献（fusion-academic-search）

按子领域路由关键词（见 `references/fusion-keyword-routing.md`），聚变文献源见 `references/fusion-sources.md`（IAEA INIS、ITER Publications、PPPL Publications、NF 在线版等）。

```text
检索托卡马克偏滤器脱靶的最新文献，按子领域关键词路由，给出 Tier1/2/3 分级和引用指标表。
```

### 5.2 自动化推送（fusion-literature-pipeline）

```text
帮我配置一个聚变文献推送管线，每天检索托卡马克 MHD 稳定性和偏滤器物理的最新论文，按期刊权重评分后推送到本地归档。
```

### 5.3 精读与参数提取（fusion-reader）

```text
把这篇 Nuclear Fusion 论文做成图文对应的中英文对照 reader，提取 I_p、B_t、n_e、T_e、q_95、β_N、τ_E 并关联到装置。
```

阅读辅助见 `references/fusion-paper-anatomy.md`（摘要"装置/放电/诊断"三要素），参数提取见 `references/fusion-parameter-extraction.md`。

---

## 6. 审稿链路：reviewer → response → statistics

### 6.1 模拟审稿（fusion-reviewer）

`fusion-reviewer` 按四类门控检查（见 `references/fusion-domain-review-gates.md`）：

- 等离子体物理门控：平衡一致性、能量守恒、边界条件。
- 诊断门控：标定溯源性、分辨率、系统误差。
- 模拟门控：网格收敛性、模型适用性、基准验证。
- 工程门控：设计余量、安全裕度、可制造性。

```text
从 Nuclear Fusion 审稿人视角评估这篇稿件，按四类门控逐项检查，输出三份互盲 reviewer report。
```

### 6.2 回复审稿意见（fusion-response）

```text
根据这封返修邮件，为每位审稿人写逐点回复和 cover letter，标出修改稿需要标红的位置。
```

回复模板见 `references/fusion-rebuttal-patterns.md`（功率平衡不闭合、平衡不一致、诊断标定不足、网格收敛不足等场景的 before/after 模板）。

### 6.3 统计与不确定度（fusion-statistics）

```text
分析这组 20 个相似放电的 shot-to-shot 变异性，给出均值、方差和误差棒；对 Te 剖面拟合给出梯度 R/L_T 的误差。
```

方法见 `references/shot-to-shot-variability.md`、`ensemble-averaging.md`、`diagnostic-uncertainty.md`、`profile-fit-errors.md`。

---

## 7. 数据链路：data → experiment-log → proposal

### 7.1 数据可用性与元数据（fusion-data）

```text
为这篇 EAST 论文写 Data Availability 声明，说明 MDSplus 树、eqdsk 平衡和 IMAS 元数据的存放与访问方式。
```

见 `references/imas-access.md`、`mdsplus-tree.md`、`eqdsk-metadata.md`、`fusion-fair.md`。

### 7.2 放电日志（fusion-experiment-log）

```text
记录今天 EAST 实验的放电日志：shot 号、Ip/Bt/κ/δ、加热功率、密度目标、位形和启用的诊断。
```

模板见 `templates/discharge-log.md`（YAML frontmatter + 正文）、`templates/shot-index.md`、`templates/anomaly-log.md`（破裂/异常）。

### 7.3 基金申报书（fusion-proposal）

```text
帮我起草一份科技部聚变专项申报书的研究方案部分，突出创新点和可行性。
```

申报书结构见 `references/doe-ofes-proposal.md`、`eurofusion-proposal.md`、`most-fusion-proposal.md`（中文）。

---

## 8. 分析链路：data-analysis → diagnostics → machine-ops

这三个是聚变专属技能，覆盖从数据到物理量的完整分析链。

### 8.1 数据分析（fusion-data-analysis）

按 `analysis_type` 轴加载对应 fragment：

```text
读取这个 G-file（g060000.03000），计算 ψ_N、ρ_tor、q 剖面和磁剪切，然后做 Te/ne 剖面拟合并计算功率平衡，检查能量守恒是否闭合。
```

- 平衡重建：`static/fragments/equilibrium.md`，G-file 格式见 `references/gfile-format.md`。
- 剖面分析：`static/fragments/profile.md`。
- 输运分析：`static/fragments/transport.md`，公式见 `references/power-balance-formula.md`。
- MHD 稳定性：`static/fragments/mhd-stability.md`。
- 边缘等离子体：`static/fragments/edge-plasma.md`。
- OMFIT 集成：`references/omfit-workflow-templates.md`。

**可复用脚本**（纯标准库）：

```bash
python skills/fusion-data-analysis/scripts/read_eqdsk.py g060000.03000
python skills/fusion-data-analysis/scripts/fit_profile.py --help
python skills/fusion-data-analysis/scripts/power_balance.py --help
```

### 8.2 诊断分析（fusion-diagnostics）

按 `diagnostic` 轴加载对应 fragment：

```text
对这个 Thomson 散射信号做温度/密度反演，给出误差传播和空间对齐说明。
```

8 种诊断的标定/反演/不确定度流程见 `static/fragments/*.md`，共享方法见 `references/calibration-principles.md`、`inversion-methods.md`、`uncertainty-propagation.md`。

### 8.3 装置运营（fusion-machine-ops）

```text
设计一个 EAST H-mode 放电场景：Ip/Bt/κ/δ、NBI+LHCD 加热功率、密度目标、LSN 位形；标出 β_N 和 n/n_GW 运行点。
```

场景模板见 `references/scenario-templates.md`，破裂分析见 `static/fragments/disruption.md` + `references/disruption-mitigation.md`。

---

## 9. 常见问题 (FAQ)

**Q1：为什么有的技能触发后要读 `fusion-shared`？**
A：术语、常数、参数定义、数据格式、装置参数都集中在 `fusion-shared`，其他技能按需加载，避免重复、保证一致。

**Q2：`fusion-data-analysis` 的脚本需要装 numpy/MDSplus 吗？**
A：不需要。`read_eqdsk.py`、`fit_profile.py`、`power_balance.py` 均为纯标准库实现，可直接运行。

**Q3：论文里该写 `H-mode` 还是 `H mode`？**
A：`H-mode`（连字符）；`ELMs`（复数不加撇号）；`SOL` 全大写；`q_95`、`β_N`、`T_e` 用下标。详见 `fusion-shared/core/terminology-ledger.md`。

**Q4：如何保证论文术语/单位/数值一致？**
A：用 `fusion-polishing` 或直接运行 `python skills/fusion-shared/scripts/check_consistency.py <稿件.md>` 扫描变体，配合 `core/consistency-sweep.md` 做完整对账。

**Q5：引用装置参数以什么为准？**
A：以 `fusion-shared/core/machine-database.md` 为单一事实来源，投稿前再核对装置官方文档/最新文献。

**Q6：我想扩展一个聚变子领域的 skill，该怎么做？**
A：遵循仓库的贡献流程（见 README「贡献与开发」）：新建 `skills/fusion-<topic>/`，写 `SKILL.md` + 中英文 `README`，把聚变知识放进 `fusion-shared`，最后更新技能索引表。
