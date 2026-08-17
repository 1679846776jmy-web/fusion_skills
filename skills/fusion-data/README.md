# `fusion-data` 技能

[English](README_EN.md)

`fusion-data` 用于准备、审查或修改 Data Availability statement、数据仓储计划、数据集引用和 FAIR 元数据清单，并管理聚变领域实验数据（IMAS/IDS 访问、MDSplus tree、eqdsk 元数据与聚变 FAIR 原则）。

## 适合用它做什么

- 起草可放入稿件的 Data Availability statement。
- 审查“数据可向通讯作者索取”“原始数据见补充材料”等表述是否充分。
- 为每个支撑论文结论的数据集匹配仓储、accession、DOI、许可证或访问条件。
- 区分公开数据、受控访问数据、第三方数据、补充材料数据和不适用场景。
- 将中文作者笔记转成投稿可用英文，并列出需要作者确认的信息。
- 对旗舰 `Nature Article` 检查声明位置、强制仓储、审稿访问、中心代码、材料和结构数据文件。
- 用 pyimas 读取 `core_profiles` / `equilibrium` / `summary`，按时间片组织并校验元数据。
- 遍历 MDSplus 的 shot/tree/node 信号路径，读取常用诊断信号与 units。
- 管理 eqdsk 元数据：shot/time/平衡版本/坐标声明，与剖面绑定。
- 按聚变 FAIR 原则组织数据：可发现/可访问/可互操作/可复用，shot+time 双主键。

## 典型请求

- “帮我把这篇稿子的 Data Availability 写成投稿风格。”
- “这些数据有一部分不能公开，帮我写受控访问说明。”
- “检查我的数据声明是否缺 accession、仓储或许可证。”
- “用 pyimas 读这次放电的 core_profiles 和 summary，校验时间片和单位。”
- “这个 MDSplus 树里平衡剖面在哪个 node？怎么读 units？”
- “给这份 eqdsk 补上 shot/time/平衡版本元数据，并和剖面绑定。”

## 你需要提供

- 支撑每个图表或结论的数据来源。
- 数据是否已上传、仓储链接、accession、DOI、embargo 或访问限制。
- 代码、材料、实验方案和第三方数据的可用性边界。
- 聚变数据任务中：shot 号、时间片、装置名、平衡版本和诊断/代码来源。

## 产出

- 可粘贴的英文 Data Availability statement。
- 数据集到图表/结论的映射表。
- 缺失信息清单和 FAIR / DataCite 元数据检查。
- 对受限数据、第三方数据或补充材料数据的保守表述建议。
- 聚变数据访问代码片段、MDSplus 信号路径说明、eqdsk 元数据清单或 FAIR 核对表。

## 边界

- 不会编造 accession、DOI、许可证、仓储记录或访问限制。
- 信息缺失时，会给出可用草稿和短确认清单，而不是假装完整。
- 受伦理、隐私、商业或第三方协议限制的数据，需要作者提供真实限制条件。
- 聚变字段约定以 `../fusion-shared/core/data-formats.md` 为准，不发明字段名或单位。

## 相关技能

- `fusion-experiment-log`：把放电日志和原始附件整理成可追溯数据来源。
- `fusion-statistics`：检查统计报告和 source data 表述。
- `fusion-response`：回应审稿人关于数据可用性的质疑。
- `fusion-shared`：术语表、参数定义、数据格式与装置参数库的共享来源。
