# 聚变数据 FAIR 原则 (Fusion Data FAIR Principles)

> FAIR 元数据最小集见 `../fusion-shared/core/data-formats.md` 第 4–5 节。本文件把 FAIR 四原则落到聚变数据的具体做法。
> 标准参数定义见 `../fusion-shared/core/parameter-definitions.md`；术语见 `../fusion-shared/core/terminology-ledger.md`。

## 1. 何时用本文件

当任务需要评估或组织聚变数据的可发现/可访问/可互操作/可复用性，或设计数据归档方案时加载本文件。先读 `../fusion-shared/core/data-formats.md` 第 4 节的最小元数据表。

## 2. FAIR 四原则 × 聚变落地

| 原则 | 通用要求 | 聚变落地 |
|------|---------|---------|
| **可发现 (Findable)** | 持久标识 + 丰富元数据 + 可检索记录 | 以 `(shot, time)` 双主键 + 装置名 + 物理量名（复用 IMAS/IDS 字段）建立索引；eqdsk/MDSplus/IMAS 记录可检索 |
| **可访问 (Accessible)** | 标准协议可解析；访问条件明确 | MDSplus/IMAS 兼容后端（MDSPLUS_BACKEND、HDF5 后端）；受限数据声明访问委员会与流程 |
| **可互操作 (Interoperable)** | 社区格式 + 共享词表 + 单位 | 用 IMAS Data Dictionary 字段名、eqdsk/G-file 标准、MDSplus tree；单位随数据走（eV、m^-3、T、Wb/rad） |
| **可复用 (Reusable)** | 许可证 + 出处 + 方法 + 版本 | 记录平衡版本、诊断标定版本、处理脚本、误差；声明坐标口径（ρ_tor / ψ_N / r/a） |

## 3. 最小元数据（必填）

每个导出/归档的数据对象至少携带（data-formats.md 第 4.2 节）：

| 字段 | 说明 | 示例 |
|------|------|------|
| `shot` / `pulse` | 放电号 | `60000` |
| `time` | 时间基 | `3000`（ms） |
| `machine` | 装置名 | `EAST` |
| `units` | 物理单位 | `eV`, `m^-3`, `T`, `Wb/rad` |
| `quantity` | 物理量名（标准 IMAS/IDS 名称优先） | `electrons.temperature`, `profiles_1d.q` |
| `source` | 数据来源（诊断/代码） | `ECE`, `EFIT01` |
| `calibration_version` | 标定版本 | `TS-2024Q3` |

## 4. shot+time 双主键（核心红线）

聚变数据以 `(shot, time)` 唯一标识一个等离子体状态：

- **勿只存 shot**：同一 shot 不同时间片的剖面、平衡、加热功率都不同，只存 shot 无法定位状态。
- **剖面必须绑定平衡版本与时间片**：`core_profiles` / 剖面数据引用其对应 eqdsk 的 (shot, time, 平衡版本)。
- **跨库对齐**：MDSplus、IMAS、eqdsk 三处的 (shot, time) 必须一致；不一致时显式声明插值或对齐规则。

## 5. IMAS 字段复用（互操作性红线）

- **不发明字段名**：优先复用 IMAS Data Dictionary 的官方字段名与单位，便于跨装置、跨代码互操作。
- **物理量命名**：T_e → `electrons.temperature`，n_e → `electrons.density`，q → `profiles_1d.q`，ψ → `profiles_1d.psi`。
- **单位口径**：n_e 统一 m^-3 或 10^19/10^20 m^-3；T_e 用 eV 或 keV；全文一致（parameter-definitions.md 第 7 节）。

## 6. FAIR 审计清单

| 检查项 | 通过标准 |
|--------|---------|
| Findable | (shot, time, machine, quantity) 索引齐全，可检索 |
| Accessible | 数据可从 MDSplus/IMAS 后端或持久仓储解析；受限数据有访问流程 |
| Interoperable | 字段名复用 IMAS/IDS；单位随数据走；坐标口径声明 |
| Reusable | 平衡版本、标定版本、处理脚本、误差、许可证齐全 |

## 7. 常见失败模式

| 症状 | 原因 | 处理 |
|------|------|------|
| 只有 shot 无 time | 忽略双主键 | 补 time 基，绑定具体时间片 |
| 字段名自造 | 未复用 IMAS/IDS | 改回 Data Dictionary 官方字段名 |
| 单位丢失 | 导出数组未带 units | 补 units；缺失视为不可用 |
| 坐标未声明 | ρ_tor / ψ_N / r/a 混用 | 显式声明并全文一致 |
| 无平衡版本 | 剖面与平衡脱钩 | 记录 equilibrium_version 并绑定 |
