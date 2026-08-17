# MDSplus Tree 结构说明 (MDSplus Tree Structure)

> 树/节点命名惯例见 `../fusion-shared/core/data-formats.md` 第 2 节。本文件展开 shot/tree/node 访问与常用信号路径。
> 装置参数（EAST、DIII-D、KSTAR、JET 等）见 `../fusion-shared/core/machine-database.md`。

## 1. 何时用本文件

当任务需要从 MDSplus 中定位或读取放电信号（平衡剖面、电子温度/密度、磁诊断、辐射功率等）时加载本文件。先读 `../fusion-shared/core/data-formats.md` 第 2 节确认 tree/node 命名惯例。

## 2. 树结构 (shot / tree / node)

MDSplus 数据按三层组织：

1. **Shot**：放电号，唯一标识一次放电。树以 shot 编号打开（如 `mds.Tree("EFIT01", 60000)`）。
2. **Tree**：一个 shot 内按子系统分树。常见树名：
   - `EFIT01` / `EFIT` — 平衡重建结果（含 `A_EQDSK`）
   - `ELECTRONS` — 电子密度/温度（`TE`、`NE`）
   - `IONS` — 离子温度/旋转（`TI`、`VROT`）
   - `MAGNETICS` — 磁诊断（磁探针/Mirnov 线圈、Rogowski 线圈）
   - `SUMMARY` — 全局量（I_p、B_t、储能、P_aux）
   - `RF` / `NBI` — 加热系统功率
3. **Node**：信号节点，路径形如 `\TREE::TOP.<SUBTREE>.<SIGNAL>`。

## 3. 常用信号路径

| 物理量 | 典型 node 路径（示意，以实际树为准） | 单位来源 |
|--------|-----------------------------------|---------|
| 平衡解 / G-file | `\EFIT01::TOP.RESULTS.A_EQDSK` | node `units` |
| 电子温度剖面 | `\ELECTRONS::TOP.TE.PROFILE` | node `units` |
| 电子密度剖面 | `\ELECTRONS::TOP.NE.PROFILE` | node `units` |
| 离子温度 | `\IONS::TOP.TI.PROFILE` | node `units` |
| 等离子体电流 | `\MAGNETICS::TOP.IP` 或 `\SUMMARY::TOP.IP` | node `units` |
| 环向磁场 | `\SUMMARY::TOP.BT` | node `units` |
| 磁储能 | `\SUMMARY::TOP.WMHD` | node `units` |
| 辐射功率 | `\SUMMARY::TOP.PRAD` 或 bolometry 树 | node `units` |

> 各装置实际路径不同（EAST/DIII-D/KSTAR/JET 各有命名习惯）。以上为通用示意，务必以目标装置官方 tree 文档核对，不凭记忆写死路径。

## 4. 读取模式（units 必须读）

```python
import MDSplus as mds

tree = mds.Tree("EFIT01", shot)          # 打开树
node = tree.getNode(r"\RESULTS.A_EQDSK") # 取节点
data = node.data()                       # 读信号值
time = node.dim_of().data()              # 读时间轴（dimension）
units = node.units                       # 读单位（切勿假设）
# error = node.error  # 若节点带误差属性则一并读取
```

读取红线（与 data-formats.md 第 5 节一致）：

1. **读 `units` 与 `error`**：不假设信号单位（A、V、T、m^-3、W/m^3）。
2. **读 `dim_of()`**：每个信号带 dimension（时间轴），读取时同时取时间基。
3. **shot/time 双主键**：定位一次状态用 (shot, time)，勿只存 shot。
4. **不发明路径**：路径按装置官方 tree 文档，找不到时向用户确认，不猜测。

## 5. 定位流程（查信号路径）

1. 确认装置（EAST / DIII-D / KSTAR / JET …）与 shot 号。
2. 列出 shot 下的 tree 列表，找到对应子系统树。
3. 进入 tree 后遍历 `TOP` 下的 subtree/node，匹配物理量名。
4. 读 `node.units`、`node.dim_of()` 确认单位与时间基。
5. 找不到目标信号时，返回候选路径清单向用户确认，不臆造。

## 6. 常见失败模式

| 症状 | 原因 | 处理 |
|------|------|------|
| `Tree not found` | shot 或 tree 名不对 | 确认 shot 号、tree 名（区分大小写） |
| 数据为空 | 该 shot 未写入该信号 | 检查 node 是否存在、诊断是否启用 |
| 单位缺失 | 未读 `units` | 读 `units`；缺失则视为不可用并回退诊断原始数据 |
| 时间轴错位 | 只读了 `data()` 没读 `dim_of()` | 同时读 `dim_of().data()` |
