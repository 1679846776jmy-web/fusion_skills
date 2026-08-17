# IMAS / IDS 访问规范 (IMAS/IDS Access Specification)

> 字段约定以 `../fusion-shared/core/data-formats.md` 第 3 节为准。本文件把它展开为可操作步骤。
> 术语、符号规范见 `../fusion-shared/core/terminology-ledger.md`；参数定义见 `../fusion-shared/core/parameter-definitions.md`。

## 1. 何时用本文件

当任务涉及 IMAS Data Dictionary、IDS（Interface Data Structure）、ITER 集成建模数据、或需要从 IMAS 兼容数据中读取 `core_profiles` / `equilibrium` / `summary` 时加载本文件。先读 `../fusion-shared/core/data-formats.md` 第 3 节确认 IDS 字段名，再按本文操作。

## 2. 核心 IDS 速查

| IDS | 物理量 | 常用字段（标准名，勿自造） |
|-----|--------|---------------------------|
| `core_profiles` | T_e、T_i、n_e、n_i、旋转、q 剖面 | `profiles_1d` 数组，每个元素含 `grid`, `electrons.temperature`, `electrons.density`, `ions`, `rotation` |
| `equilibrium` | 平衡解（磁面、ψ、q、β、几何） | `time_slice[]`，含 `profiles_1d.psi`, `profiles_1d.q`, `global_quantities.beta_tor`, `boundary` |
| `summary` | 全局量 | `time`, `ids_properties`, `global_quantities.ip`, `global_quantities.b_tor_vacuum_r`, `global_quantities.beta_normal`, `global_quantities.q_95`, `global_quantities.energy_thermal` |
| `distributions` | 分布函数 | 快离子/热粒子分布 |
| `mhd_linear` / `mhd_nonlinear` | MHD 稳定性 | 模式数 m/n、增长率 |
| `waves` / `nbi` / `ic_antennas` | 加热源 | 功率、频率、几何 |

字段名一律复用 IMAS Data Dictionary 的官方拼写；不确定时回到 `data-formats.md` 第 3.2 节或官方 Data Dictionary，不要发明 `TE`、`ne_profile` 之类的自造名。

## 3. 访问步骤（pyimas / imas Python 接口）

```python
import imas  # 或 pyimas 包装层

# 打开一个 IMAS 兼容 pulse（machine + shot + run）
entry = imas.DBEntry(imas.imasdef.MDSPLUS_BACKEND, "ITER", shot, run)
entry.open()
core = entry.get("core_profiles")        # 拉取 core_profiles IDS
eq   = entry.get("equilibrium")          # 拉取 equilibrium IDS
summary = entry.get("summary")           # 拉取 summary IDS
entry.close()
```

读取要点：

1. **时间片组织**：每个 IDS 的物理量按 `time` 数组组织为 time slice，一条记录对应一个时刻。切片前先对齐 `core_profiles.time`、`equilibrium.time_slice[].time` 与 `summary.time`。
2. **元数据校验**：每个字段随数据携带单位（`units`）、坐标（`grid` 的 `rho_tor_norm` / `psi_norm`）、误差（`*_error_upper` / `*_error_lower`）。读取后必须校验：
   - 径向坐标是 `rho_tor_norm`（ρ_tor）还是 `psi_norm`（ψ_N）还是 `r/a`；
   - T_e、n_e 的单位（eV 或 keV、m^-3 或 10^19/10^20 m^-3）；
   - 是否携带误差条。
3. **绑定平衡版本**：`core_profiles` 必须绑定其对应的 `equilibrium` 版本与时间片（data-formats.md 第 5 节红线）。记录平衡版本号（如 EFIT/LIUQE 版本字符串）。
4. **勿假设单位**：任何缺失 `units` 的字段视为不可用，回退到 `summary` 或诊断原始数据核对。

## 4. 最小读取清单（校验表）

| 检查项 | 通过标准 |
|--------|---------|
| IDS 存在性 | `entry.get("<ids>")` 返回非空，字段名拼写与 Data Dictionary 一致 |
| 时间对齐 | `core_profiles.time` 与目标时间片的 `equilibrium.time_slice[].time`、`summary.time` 一致（或显式声明插值） |
| 坐标声明 | 径向坐标明确（ρ_tor / ψ_N / r/a），全文一致 |
| 单位声明 | 每个数组带 `units`；T/n 单位与参数定义口径一致 |
| 误差携带 | 诊断或剖面数据带误差条；拟合输出带误差 |
| 平衡版本 | 剖面绑定 equilibrium 版本字符串与时间片 |

## 5. 常见失败模式

| 症状 | 原因 | 处理 |
|------|------|------|
| `core_profiles` 为空 | 该 pulse 未写入该 IDS，或 backend/entry 不对 | 检查 `imas.DBEntry` 的 backend、machine、shot、run |
| 时间不齐 | 不同 IDS 的 time 基不同 | 用公共 time 基对齐或显式插值 |
| 单位错 | 未读 `units`，默认当成 keV / m^-3 | 读 `units` 并做换算 |
| 坐标歧义 | ρ_tor 与 ψ_N 混用 | 统一声明，详见 data-formats.md 第 5 节 |
