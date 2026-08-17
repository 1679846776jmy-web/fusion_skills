# 聚变特有文献源与路由 (Fusion-Specific Literature Sources & Routing)

本文件是 `fusion-academic-search` 的聚变路由层，叠加在通用多源 MCP 后端
(PubMed / CrossRef / arXiv / Scopus / ScienceDirect) 之上。**不改动 MCP 服务器代码**：
下面这些聚变特有源大多没有稳定的公共 REST API，按"人工/网页检索 → 元数据导入
→ 回到 DOI/期刊页面核实"的路径处理，与通用源的 T1→T2→T3 回退链并行。

> 术语与缩写一律以 `../../fusion-shared/core/terminology-ledger.md` 为准；
> 装置参数以 `../../fusion-shared/core/machine-database.md` 为准。

## 1. 源总览

| 源 | 覆盖 | 检索入口类型 | 典型用途 |
|----|------|--------------|----------|
| IAEA INIS | 全球核科学与聚变文献、会议录、技术报告 | 网页检索 (人工) | 老文献、机构报告、国际会议 |
| ITER Publications | ITER 设计/工程/物理、ITER Organization 论文 | 网页检索 (人工) | ITER 设计、集成、技术 |
| PPPL Publications | PPPL 装置 (NSTX-U、LTX-β 等) 与理论 | 网页/机构库 (人工) | 球形托卡马克、理论 |
| Nuclear Fusion (NF) 提前在线版 | 旗舰聚变期刊、online-first | 期刊网页 (人工) | 最新实验/理论结果 |
| Nuclear Fusion / PPCF / PST / PRL 期刊入口 | 聚变/等离子体/通用物理期刊 | CrossRef/arXiv 兜底 + 期刊页 | 权威结果核实 |

## 2. 各源路由说明

### 2.1 IAEA INIS（International Nuclear Information System）

- **是什么**：IAEA 维护的免费书目数据库，覆盖核科学与技术（含聚变）的期刊论文、
  会议录、IAEA 技术文件（TECDOC）、机构报告，时间跨度长、国际覆盖广。
- **何时用**：需要找 20 世纪以来的经典文献、FEC/IAEA 聚变能大会（IAEA Fusion
  Energy Conference, FEC）会议论文、国家实验室技术报告，或通用源（CrossRef/arXiv）
  覆盖不到的机构文献时。
- **如何路由**：
  1. 用 `references/fusion-keyword-routing.md` 选定子领域关键词；
  2. 在 INIS 网页检索框中输入英文关键词（INIS 以英文题录为主）；
  3. 用装置名（EAST / DIII-D / KSTAR / W7-X / JET / ITER / CFETR，见
     `../../fusion-shared/core/machine-database.md`）作为附加过滤词；
  4. 命中记录多为题录（可能无 DOI），关键字段回 DOI / 期刊页 / 出版社记录核实。
- **注意**：无稳定公共 API，按人工检索处理；结果若缺 DOI 需标注"来源=INIS，待核实"。

### 2.2 ITER Publications

- **是什么**：ITER Organization 公开发表的论文、设计描述、技术报告与集成文档。
- **何时用**：检索 ITER 设计物理（Scenario、破裂缓解、偏滤器、包层/氚增殖）、
  装置工程（超导磁体、第一壁/偏滤器材料）、以及 ITER 基线相关模拟时。
- **如何路由**：
  1. 用 ITER 相关关键词（ITER baseline、disruption mitigation、divertor、
     blanket、TBR、ELM control）＋ 术语表规范写法；
  2. 在 ITER 出版物页面按主题/年份浏览或检索；
  3. 论文版结果通常也进入 CrossRef/arXiv，可回 DOI 核实并做去重。
- **注意**：设计值（如 500 MW、15 MA、Q≥10）务必按
  `../../fusion-shared/core/machine-database.md` 第 10 节"引用红线"标注为设计目标。

### 2.3 PPPL Publications（Princeton Plasma Physics Laboratory）

- **是什么**：PPPL 的装置（NSTX-U 球形托卡马克、LTX-β、已退役 TFTR 档案）与
  理论/模拟组公开发表的论文和报告。
- **何时用**：检索球形托卡马克 (ST) 物理、高 β 运行、锂化/壁处理、快离子、
  MHD 稳定性等 PPPL 强项主题时。
- **如何路由**：
  1. 关键词取 ST 相关术语（spherical tokamak、NSTX-U、high β_N、lithium
     coating、fast ion，见术语表）；
  2. 在 PPPL 出版物页或 Princeton 机构库检索；
  3. 期刊论文同时进 CrossRef，用 DOI 去重并回期刊页核实。
- **注意**：NSTX→NSTX-U 升级后参数已变，引用前确认版本（machine-database 第 10 节）。

### 2.4 Nuclear Fusion（NF）提前在线版（online-first）

- **是什么**：IAEA 旗舰聚变期刊《Nuclear Fusion》的 accepted / online-first 区，
  抢先收录未分配卷期的最新论文。
- **何时用**：跟踪最新聚变实验/理论结果、写综述或做文献监测时，避免漏掉"刚接收"论文。
- **如何路由**：
  1. 在 NF 网站 online-first 区按子领域关键词浏览；
  2. 命中论文记录 DOI（已分配），回 CrossRef 获取结构化元数据；
  3. 与 `fusion-literature-pipeline` 的每日监测联动，把 online-first 作为优先源。
- **注意**：online-first 论文的卷期/页码尚未定型，引用时用 DOI 优先。

### 2.5 期刊入口（NF / PPCF / PST / PRL）

| 期刊 | 出版方 | 覆盖 | 入口策略 |
|------|--------|------|----------|
| Nuclear Fusion (NF) | IAEA | 聚变旗舰，实验+理论+综述 | 期刊页 / CrossRef |
| Plasma Physics and Controlled Fusion (PPCF) | IOP | 聚变与等离子体物理 | 期刊页 / CrossRef |
| Plasma Science and Technology (PST) | IOP (中科院等离子体所) | 聚变与等离子体科学与技术 | 期刊页 / CrossRef |
| Physical Review Letters (PRL) | APS | 通用物理，重大聚变/等离子体结果 | 期刊页 / CrossRef / arXiv |

- **路由原则**：期刊名作为检索过滤词，`container_title` 过滤比全文关键词过滤更可靠；
  关键数值结果回到期刊页/预印本核实，不凭二级索引摘要下结论。
- **分级与加权**：见 `references/fusion-journal-tiers.md`。

## 3. 与通用源的分工

| 需求 | 通用源 (MCP) | 聚变源 (本文件) |
|------|--------------|-----------------|
| 期刊论文/预印本发现 | CrossRef / arXiv / Semantic Scholar | NF online-first、PPCF/PST/PRL 入口 |
| 机构报告/会议录/老文献 | 覆盖弱 | IAEA INIS、ITER、PPPL Publications |
| 引用计数/他引审计 | CrossRef / Semantic Scholar / Scopus | 不适用（回到通用源） |
| 装置/设计参数核实 | 不适用 | machine-database + 各装置官方文档 |

## 4. 检索红线

- 聚变特有源多为人工检索，结果标注来源并回到 DOI/期刊页核实，不把题录当最终事实。
- 术语用规范写法（H-mode、ELM、SOL、q_95、β_N、T_e，见术语表"拼写红线"）。
- 装置参数区分设计值/运行值，引用前查 `machine-database` 并核对版本。
