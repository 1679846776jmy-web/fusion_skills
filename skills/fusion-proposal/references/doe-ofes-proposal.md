# DOE OFES 申报书结构与评审要点 (US DOE Office of Fusion Energy Sciences Proposal)

> 结构骨架与评审要点参考。正式申报以 DOE 最新 Funding Opportunity Announcement (FOA) / DE-FOA 与 Grants.gov 为准；本文件用于先锁定结构与评审逻辑，再走 proposal-first 流程。

## 1. 何时用本文件

当申报目标为美国能源部聚变能源科学处（DOE OFES）资助（基础聚变科学研究、等离子体科学、燃烧等离子体、材料、理论/计算等）时加载。OFES 与 DOE 其他项目一样走**同行评审（peer/merit review）**，按固定评审准则打分。

## 2. 申报书结构 (Proposal Structure)

| 部分 | 内容 | 要点 |
|------|------|------|
| Project Summary / Abstract | 一段式摘要 | 目标、方法、预期影响；公开可读，勿含专有信息 |
| Narrative / Technical Approach | 技术路线正文 | 科学问题 → 假设 → 方法 → 里程碑 → 风险 |
| Research Plan | 分年度研究计划 | 任务分解、时间线、Go/No-Go 里程碑 |
| Personnel & Qualifications | 团队与资历 | PI、co-PI、关键人员角色与分工 |
| Facilities & Resources | 设施与资源 | 装置机时、计算资源、诊断、实验条件 |
| Budget & Budget Justification | 预算与说明 | 人力、设备、差旅、间接成本逐项说明 |
| Data Management Plan (DMP) | 数据管理计划 | 数据共享、格式、归档（与 FAIR 对齐） |
| Current & Pending Support | 现有/在审资助 | 避免重复资助 |
| Biosketches & References | 简历与参考文献 | 按 FOA 格式 |

## 3. DOE 标准评审准则 (Merit Review Criteria)

DOE 同行评审通常按以下准则打分（按 FOA 权重）：

| 准则 | 中文 | 评审问题 |
|------|------|---------|
| Scientific and/or Technical Merit | 科学/技术价值 | 目标是否重要、是否推动领域边界、假设是否可检验 |
| Appropriateness of the Proposed Method or Approach | 方法/路线的恰当性 | 方法能否回答科学问题、是否有备选方案、风险是否可控 |
| Competency of Applicant's Personnel and Adequacy of Proposed Resources | 团队能力与资源充分性 | 团队是否胜任、设施/资源是否足够 |
| Reasonableness and Appropriateness of the Proposed Budget | 预算合理性 | 预算是否与工作量匹配、是否必要且充分 |

## 4. OFES 特有评审要点

- **项目与 OFES 优先方向对齐**：基础等离子体科学、燃烧等离子体科学（ITER/相关）、发现等离子体科学、材料、理论/模拟等；明确本提案属于哪个优先领域。
- **里程碑与 Go/No-Go**：OFES 重视可度量的里程碑（milestones），应写出可验证的年度目标与决策点。
- **数据与代码**：聚变数据遵循 FAIR（shot+time 双主键、IMAS/MDSplus/eqdsk 标准），DMP 应体现（可引用 `../fusion-shared/core/data-formats.md` 的字段约定）。
- **多机构协作**：涉及装置机时（DIII-D、NSTX-U 等）需说明机时申请与团队访问安排。

## 5. 申报前检查清单

| 检查项 | 通过标准 |
|--------|---------|
| FOA 对齐 | 明确引用 FOA 编号与目标领域，不偏离指南范围 |
| 摘要 | 一段式、公开可读、含目标与预期影响 |
| 技术路线 | 科学问题 → 假设 → 方法 → 里程碑 → 风险闭环 |
| 里程碑 | 可度量、带 Go/No-Go 决策点与时间 |
| 团队 | PI/co-PI 角色分工明确，资历与任务匹配 |
| 预算 | 逐项说明，与工作量一致，无重复资助 |
| 数据管理 | 含 DMP，聚变数据 FAIR 与字段标准 |
| 合规 | 遵循 FOA 的页数、字体、附件、提交系统要求 |

## 6. 常见失败模式

| 症状 | 原因 | 处理 |
|------|------|------|
| 目标空泛 | 未对齐 OFES 优先方向 | 引用具体 FOA 领域与科学问题 |
| 无里程碑 | 只有笼统"开展研究" | 补可度量年度目标与 Go/No-Go |
| 方法单一无备选 | 未考虑风险 | 补备选路线与风险应对 |
| 预算与任务脱节 | 逐项说明缺失 | 按人力/设备/差旅逐项 justify |
| 数据无 FAIR | 缺 DMP 或字段标准 | 按 fusion-data FAIR 补齐 |
