# 聚变数据格式规范 (Data Formats)

聚变数据在 MDSplus、eqdsk/G-file、IMAS/IDS、HDF5/NetCDF 之间流转。本文件锁定各格式的字段约定、读取方式和元数据管理规则。

## 1. eqdsk / G-file（平衡数据）

### 1.1 用途
EFIT/LIUQE 等平衡重建代码输出的 G-EQDSK 文件，保存磁面平衡解。文件名常为 `g<shot>.<time>`（如 `g060000.03000`）。

### 1.2 文件结构（G-EQDSK 格式，Free/Fixed 两种）
- **第一行**：标识字符串（48 字符），通常含 shot/time/机器名。
- **第 2-5 行**：`nw, nh`（网格数），`rdim, zdim`（R/Z 域 m），`rcentr, bcentr`（参考 R 与真空场 B0 T），`rleft, zmid`。
- **第 6 行起**：`fpol(nw)`（F = R·B_φ 分布），`pres(nw)`（压强 Pa），`ffprim(nw)`，`pprime(nw)`。
- **随后**：`psirz(nw, nh)`（极向磁通 ψ 网格，Wb/rad），`qpsi(nw)`（安全因子 q 剖面）。
- **末尾**：边界与限制器坐标 `nbbbs, limitr` 及对应 (R,Z) 点列。
- 单位约定：长度 m，磁通 Wb/rad，压强 Pa，磁场 T。

### 1.3 派生量（读取后需计算）
- ψ 归一化：ψ_N = (ψ − ψ_axis) / (ψ_boundary − ψ_axis)。
- ρ_tor = sqrt((Φ − Φ_axis) / (Φ_edge − Φ_axis))，其中 Φ 由 q(ψ) 积分。
- 磁面几何：R(ψ,θ)、Z(ψ,θ) 由等值线追踪得到；r/a、κ、δ、V_p 从几何计算。
- q-profile、磁剪切 s、比压 β_p、l_i 由 fpol/pres/pprime 派生。

### 1.4 Python 读取（要点）
```python
# 使用 omfit_eqdsk 或自写解析
from omfit_eqdsk import OMFITgeqdsk
g = OMFITgeqdsk("g060000.03000")
psi = g["AuxQuantities"]["PSIRZ"]     # 极向磁通网格
q   = g["AuxQuantities"]["QPSI"]      # q 剖面
```

## 2. MDSplus（放电数据存储）

### 2.1 用途
托卡马克数据采集与存储标准（EAST、DIII-D、KSTAR、JET 等广泛使用）。Tree/Node 层次结构。

### 2.2 树结构 (tree structure)
- **Tree**：每个 shot 一个树，或按子系统分树（如 `EFIT01`、`ELECTRONS`、`MAGNETICS`）。
- **Node**：信号节点，如 `\EFIT01::TOP.RESULTS.A_EQDSK`。
- **信号命名惯例**：诊断缩写 + 参数，如 `\ELECTRONS::TOP.TE.PROFILE`。
- **时间基**：每个信号带 dimension（时间轴），单位存于 node 的 units 属性。

### 2.3 常用访问模式
```python
import MDSplus as mds
tree = mds.Tree("EFIT01", shot)        # 打开树
node = tree.getNode(r"\RESULTS.A_EQDSK")
data = node.data()                     # 读信号
time = node.dim_of().data()            # 读时间轴
```
- 务必读取 node 的 `units`、`error` 属性，勿假设单位。

## 3. IMAS / IDS（ITER 集成建模）

### 3.1 用途
ITER Integrated Modeling & Analysis Suite 的标准数据结构（IMAS Data Dictionary）。IDS（Interface Data Structure）是物理量组织单元。

### 3.2 核心 IDS
- `core_profiles`：T_e、T_i、n_e、n_i、旋转、q 剖面。
- `equilibrium`：平衡解（磁面、ψ、q、β、几何）。
- `summary`：全局量（I_p、B_t、储能、P_aux、β_N、q_95）。
- `distributions`：分布函数。
- `mhd_linear` / `mhd_nonlinear`：MHD 稳定性结果。
- `waves`、`nbi`、`ic_antennas` 等：加热源。

### 3.3 访问规范
- 用 `imas` Python 接口或 `pyimas`：`ids.get("core_profiles")`。
- IDS 时间片组织：每个 time slice 一个记录。
- 元数据（单位、坐标、误差）随 IDS 字段携带，读取时务必校验。

## 4. HDF5 / NetCDF（通用科学数据）

### 4.1 约定
- 用于跨语言、跨平台交换剖面/多维数据。
- 建议分组：`/profiles/te`, `/profiles/ne`, `/equilibrium/psi`, `/metadata`。
- 每个 dataset 附带 `units`、`coordinate_system`、`shot`、`time` 属性。

### 4.2 最小元数据（FAIR）
| 字段 | 说明 |
|------|------|
| `shot` / `pulse` | 放电号 |
| `time` | 时间基 |
| `machine` | 装置名 |
| `units` | 物理单位 |
| `quantity` | 物理量名（标准 IMAS/IDS 名称优先） |
| `source` | 数据来源（诊断/代码） |
| `calibration_version` | 标定版本 |

## 5. 元数据管理与红线

- **单位随数据走**：任何导出的数组必须带 units；丢失单位的数据视为不可用。
- **shot/time 双主键**：聚变数据以 (shot, time) 唯一标识一个状态，勿只存 shot。
- **坐标必须声明**：径向坐标是 ρ_tor 还是 ρ_pol 还是 r/a，务必显式声明。
- **误差/不确定度**：诊断数据应携带误差；剖面拟合输出应带误差条。
- **平衡版本**：剖面必须绑定其对应的 EFIT/LIUQE 平衡版本与时间片。
- **不发明字段名**：优先复用 IMAS Data Dictionary 的字段名与单位，便于互操作。
