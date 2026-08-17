# 放电场景参数模板 (Scenario Templates)

4 种放电场景的详细参数模板。所有机器相关数值以 `../fusion-shared/core/machine-database.md`
为准——下面占位符 `{…}` 处须填入该装置的真实参数；标"示意"的数值仅说明量级，实际设计必须回查
装置官方文档/最新文献。公式与极限定义以 `../fusion-shared/core/parameter-definitions.md` 为准。

## 0. 通用 YAML 骨架

```yaml
machine: {MACHINE}          # EAST / DIII-D / NSTX-U / KSTAR / W7-X / JET / ITER / CFETR
shot: {SHOT_NUMBER}         # 放电号
scenario: {L-mode|H-mode|advanced|hybrid}
geometry:
  R_0: {m}                  # 大半径，取 machine-database
  a: {m}                    # 小半径，取 machine-database
  kappa: {κ}                # 拉长比，取装置能力范围
  delta: {δ}                # 三角变形，取装置能力范围
  configuration: {LSN|USN|DN|limiter}   # X-point 位形
plasma:
  I_p: {MA}                 # 等离子体电流，≤ 装置上限
  B_t: {T}                  # 环向磁场，≤ 装置上限
  q_95: {—}                 # 由 I_p/B_t/a/κ/δ 反推，≥ 2（目标 ≥ 3）
heating:                    # 加热方案与功率（未用的加热源省略）
  NBI: {MW}
  ECRH: {MW}
  ICRH: {MW}
  LHCD: {MW}
density:
  n_e: {10^19 m^-3}         # 密度目标
  n_GW: {10^20 m^-3}        # = I_p/πa²
  n_over_n_GW: {—}          # 目标 ≤ 0.85–0.9
targets:
  beta_N: {—}               # 目标 β_N，< Troyon 极限（无壁 2.8 / 有壁 3.5–4）
  H98y2: {—}                # 约束增强因子目标
  pulse_length: {s}         # 平顶时长
```

## 1. L-mode 模板

| 维度 | 目标 | 说明 |
|------|------|------|
| 位形 | 中低 I_p，q_95 ≥ 3 | 稳定优先 |
| 加热 | 低 P_aux 或纯欧姆 | 基准诊断/吸收研究 |
| 密度 | n_e/n_GW < ~0.5 | 远离密度极限 |
| 约束 | H98(y,2) ≈ 1（L-mode 定标） | 无台基 |

```yaml
scenario: L-mode
configuration: limiter        # 或 SN，视装置
I_p: {≤装置上限}
q_95: {≥ 3}
NBI: {0 或低功率}
n_over_n_GW: {0.3–0.5}
beta_N: {低}
```

## 2. H-mode 模板（ELMy，基线）

| 维度 | 目标 | 说明 |
|------|------|------|
| 位形 | LSN，κ ~1.7–1.9，δ ~0.3–0.5，q_95 ~3–5 | 台基 + 高约束 |
| 加热 | P_aux > P_LH | 进并维持 H-mode |
| 密度 | n_e/n_GW ~0.6–0.9 | 兼顾约束与 ELM |
| 约束 | H98(y,2) ~1，关注 p_ped 与 ΔW_ELM | ELM 控制关键 |

```yaml
scenario: H-mode
configuration: LSN
kappa: {κ 装置能力中高值}
delta: {δ 装置能力中高值}
q_95: {3–5}
NBI: {P_aux > P_LH}
n_over_n_GW: {0.6–0.9}
targets:
  H98y2: {~1}
```

## 3. Advanced scenario 模板（先进/稳态）

| 维度 | 目标 | 说明 |
|------|------|------|
| 位形 | q_0 > 1 或反剪切 q_min > 1，q_95 ~5–7 | 避免锯齿，稳态 |
| 加热 | NBI（旋转）+ LHCD/ECCD（电流剖面控制） | f_NI → 1 |
| 密度 | 适中，配合 ITB | |
| 约束 | τ_E 显著高于 IPB98(y,2) | 依赖 ITB |

```yaml
scenario: advanced
configuration: LSN
q_95: {5–7}
q_min: {>1}
NBI: {…}        # 提供旋转与加热
ECCD/LHCD: {…}  # 电流剖面控制
f_BS: {高}      # 自举电流份额高
beta_N: {高，需 RWM 控制}
```

## 4. Hybrid scenario 模板（混合）

| 维度 | 目标 | 说明 |
|------|------|------|
| 位形 | q_95 ~4.5–5，q_min ~1 | I_p 低于同 B_t 基线 |
| 加热 | 类 H-mode + ECCD 维持 q 剖面 | 长脉冲 |
| 密度 | n_e/n_GW ~0.6–0.8 | |
| 约束 | H98(y,2) ~1.2–1.5（经验增强） | 兼顾稳态与增益 |

```yaml
scenario: hybrid
configuration: LSN
q_95: {4.5–5}
q_min: {~1，略高于1}
I_p: {低于同 B_t 基线，如 ITER hybrid 12 vs baseline 15 MA}
ECCD: {…}
H98y2: {1.2–1.5}
```

> 使用模板时：先把 `{…}` 全部替换为 `machine-database.md` 中的真实参数，再按
> `../static/core/workflow.md` 顺序核对限制。不要保留任何占位符进入最终放电计划。
