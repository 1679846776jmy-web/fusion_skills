# OMFIT 工作流模板 (OMFIT Workflow Templates)

OMFIT（One Modeling Framework for Integrated Tasks）模块链式调用与数据传递规范。覆盖
平衡→剖面→输运→稳定性→边缘的链式工作流模板。数据格式与元数据规则见
`../fusion-shared/core/data-formats.md`，参数定义见
`../fusion-shared/core/parameter-definitions.md`。模块/类名以所安装 OMFIT 版本为准（不同版本
模块名略有差异），使用前核对；本文件给出典型链式模式而非硬编码字段。

## 1. 通用链式模式 (Generic chaining)

典型自上而下数据流：

```
EFIT (平衡)  →  kinetic profiles (剖面映射/拟合)  →  TRANSP/ONETWO/TGYRO (输运)
                                                      ↘
                       DCON/ELITE (MHD 稳定性)  →  EPED/ELM (边缘/pedestal)
```

- 每个下游模块的输入来自上游模块的标准输出对象，不手抄数字。
- 平衡对象（geqdsk）是链的根：所有剖面/输运/稳定性模块都绑定同一平衡（stance §1）。

## 2. 模块链式调用模板 (Module chains)

### 2.1 平衡 → 剖面

```
efit = OMFIT['EFIT01']                 # 平衡对象（含 geqdsk）
eq   = efit['AuxQuantities']           # ψ/q/pres/几何
# 剖面映射：把诊断剖面映射到 eq 的通量坐标（R→ρ）
```

- 用平衡的 `R`, `Z`, `psi` 网格做 R→ρ_tor 映射（`static/fragments/equilibrium.md` §3）。
- 记录平衡版本与时间片（stance §1）。

### 2.2 剖面 → 输运

```
# 拟合剖面（mtanh/polynomial）→ 传入输运模块
profiles = OMFIT['profiles']           # T_e/T_i/n_e/rotation 剖面
transport = OMFIT['TRANSP']            # 或 ONETWO / TGYRO
transport['profiles'] = profiles       # 数据传递：传对象，不传手抄数
transport['equilibrium'] = eq
```

- 传递规范：**传对象 + 显式单位 + 坐标口径**（ψ_N 或 ρ_tor），不传裸数组。

### 2.3 输运 → 稳定性 / 边缘

```
stability = OMFIT['DCON']              # 或 ELITE：no-wall/with-wall β_N
stability['equilibrium'] = eq
stability['profiles'] = profiles
edge = OMFIT['EPED']                   # pedestal 预测 / ELM 稳定性
edge['equilibrium'] = eq
```

## 3. 数据传递规范 (Data-passing conventions)

- **单位随数据走**：每个对象/数组带 units；缺失单位视为不可用（stance §2）。
- **坐标必须声明**：径向坐标是 ψ_N 还是 ρ_tor 还是 r/a，传递时显式声明（
  `../fusion-shared/core/data-formats.md` §5）。
- **shot+time 双主键**：每个对象标注 shot/time；跨时间片/跨平衡版本禁止拼接（stance §4）。
- **不发明字段名**：优先用 OMFIT/IMAS 标准字段名（`../fusion-shared/core/data-formats.md` §3）。
- **误差传递**：剖面拟合误差、平衡不确定性向下游传播（stance §3）。

## 4. 工作流模板骨架 (Template skeleton)

```python
# 伪代码：OMFIT 链式工作流骨架（模块名以实际安装为准）
import OMFIT

shot, time = 60000, 3.0                 # 双主键
eq = OMFIT['EFIT01']['AuxQuantities']   # 平衡根对象
profiles = fit_profiles(eq, diagnostics={...})   # 剖面映射 + 拟合（mtanh/poly）
power = power_balance(profiles, eq)     # 功率平衡（scripts/power_balance.py）
chi = derive_chi_eff(power, profiles)   # χ_eff（transport.md §4）
stability = run_dcon(eq, profiles)      # no-wall/with-wall β_N
report(shot, time, eq, profiles, power, chi, stability)
```

- 每个环节输出"数值 + 不确定度 + 来源 + 口径"（`static/core/workflow.md` Step 8）。
- 使用后核对 OMFIT 模块名/版本，勿硬编码；脚本层不依赖 OMFIT（`scripts/` 全部可独立运行）。

## 5. 常见陷阱

- 手抄数字在模块间传递 → 精度丢失、口径漂移；应传对象。
- 平衡版本不同步：下游模块用了另一 shot/time 的平衡。
- 单位/坐标未声明：χ 的 m²/s 与 χ_GB 混用、ψ_N 与 ρ_tor 混用。
- 硬编码 OMFIT 模块名而实际版本已改；使用前 `dir(OMFIT)` 核对。
