# eqdsk 元数据管理 (eqdsk / G-file Metadata Management)

> G-EQDSK 文件结构与单位约定见 `../fusion-shared/core/data-formats.md` 第 1 节。本文件聚焦元数据管理规则。
> 平衡相关术语（ψ、q、β_p、l_i、R_axis 等）见 `../fusion-shared/core/terminology-ledger.md` 与 `../fusion-shared/core/parameter-definitions.md`。

## 1. 何时用本文件

当任务涉及 eqdsk/G-file 的归档、命名、元数据补全、剖面绑定或坐标声明时加载本文件。先读 `../fusion-shared/core/data-formats.md` 第 1 节确认文件结构。

## 2. eqdsk 元数据字段（最小集）

一个可复用的 eqdsk 必须携带以下元数据。文件名惯例 `g<shot>.<time>`（如 `g060000.03000`），但文件名不足以承载全部元数据，应另存 sidecar 或数据库记录：

| 字段 | 示例 | 说明 |
|------|------|------|
| `shot` | `60000` | 放电号（主键之一） |
| `time` | `3000` | 时间片（ms，主键之一） |
| `machine` | `EAST` | 装置名（见 machine-database.md） |
| `equilibrium_version` | `EFIT01-<run>` / `LIUQE` | 平衡重建代码与版本 |
| `equilibrium_type` | `EFIT` / `LIUQE` | 重建代码类型 |
| `filename` | `g060000.03000` | G-file 文件名 |
| `nw` / `nh` | `65` / `65` | 网格数（文件第 2 行） |
| `rdim` / `zdim` | `m` | R/Z 计算域（文件第 2 行） |
| `rcentr` / `bcentr` | `1.85` / `2.5` | 参考 R（m）与真空场 B0（T）（文件第 3 行） |
| `coordinate_system` | `R-Z (cylindrical)` | 坐标系声明 |
| `psi_norm` / `rho_tor` | — | 派生径向坐标，需显式声明口径 |
| `profiles_bound` | `core_profiles / ne / te` | 绑定的剖面数据引用 |

## 3. 元数据红线（与 data-formats.md 第 5 节一致）

1. **shot/time 双主键**：eqdsk 以 (shot, time) 唯一标识一个平衡状态，归档时两者缺一不可。
2. **坐标必须声明**：径向坐标是 ρ_tor（`ρ = sqrt((Φ−Φ_axis)/(Φ_L−Φ_axis))`）还是 ψ_N 还是 r/a，务必显式声明；派生坐标公式见 data-formats.md 第 1.3 节。
3. **与剖面绑定**：剖面数据必须绑定其对应的平衡版本与时间片。换平衡版本（如 EFIT 重跑、LIUQE 重算）后，剖面引用必须同步更新，否则出现"新剖面配旧平衡"的错位。
4. **平衡版本可追溯**：记录 `equilibrium_version`（代码 + run/日期），便于复现与审稿时说明。
5. **单位随文件走**：长度 m、磁通 Wb/rad、压强 Pa、磁场 T（data-formats.md 第 1.2 节）；读取器不得默认单位。

## 4. 元数据补全/校验清单

| 检查项 | 通过标准 |
|--------|---------|
| shot/time | 均有值，与 MDSplus/IMAS 中的 (shot, time) 一致 |
| machine | 装置名与 machine-database.md 一致 |
| 平衡版本 | `equilibrium_version` 非空，可追溯到重建代码与输入 |
| 坐标声明 | 明确 ρ_tor / ψ_N / r/a 口径 |
| 网格与域 | `nw`/`nh`、`rdim`/`zdim` 与文件头一致 |
| 派生量口径 | q_95、β_p、l_i 的派生方式与参数定义一致 |
| 剖面绑定 | 每个剖面记录引用对应 eqdsk 的 (shot, time, 版本) |
| 单位 | 磁通/压强/磁场单位显式声明 |

## 5. Python 读取后的元数据回填

```python
from omfit_eqdsk import OMFITgeqdsk
g = OMFITgeqdsk("g060000.03000")
psi = g["AuxQuantities"]["PSIRZ"]   # 极向磁通网格
q   = g["AuxQuantities"]["QPSI"]    # q 剖面

# 回填元数据（shot/time/机器/平衡版本从文件头或外部记录取，勿只靠文件名）
meta = {
    "shot": 60000,
    "time": 3000,
    "machine": "EAST",
    "equilibrium_version": "EFIT01-run042",
    "coordinate_system": "R-Z",
    "radial_coord": "psi_norm",   # 显式声明口径
}
```

## 6. 常见失败模式

| 症状 | 原因 | 处理 |
|------|------|------|
| 剖面与平衡错位 | 换了平衡版本但剖面未重绑 | 同步更新剖面引用的 (shot, time, 版本) |
| 坐标歧义 | 未声明 ρ_tor 还是 ψ_N | 显式声明并全文一致 |
| 单位默认 | 读取器未读文件头单位约定 | 按 data-formats.md 第 1.2 节单位读取 |
| 只有文件名 | 元数据未落库 | 补 sidecar/数据库记录，勿只靠 `g<shot>.<time>` 命名 |
