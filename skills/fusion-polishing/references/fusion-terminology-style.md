# 聚变术语风格指南 (Fusion Terminology Style Guide)

润色聚变手稿时的术语拼写/写法收敛规则。权威定义见 `../../fusion-shared/core/terminology-ledger.md`；本文件聚焦"润色时最容易写错"的拼写选择与全文一致性。

## 1. 连字符与空格 (Hyphenation & spacing)

| 错误写法 ❌ | 规范写法 ✅ | 说明 |
|---|---|---|
| H mode / Hmode / H-Mode | **H-mode** | 约束模一律连字符：`H-mode`、`L-mode`、`I-mode`、`QH-mode` |
| L H transition | **L-H transition** | 转换用连字符 |
| ELM's / ELM s | **ELMs** | 复数直接加 s，不加撇号 |
| sol / Sol | **SOL** | 全大写（Scrape-Off Layer） |

## 2. 下标与符号 (Subscripts & symbols)

| 错误写法 ❌ | 规范写法 ✅ |
|---|---|
| Te / Ti / ne / ni | **T_e**、**T_i**、**n_e**、**n_i**（下标 e/i 斜体） |
| q95 / q 95 | **q_95**（下标） |
| beta N / βn / betaN | **β_N**（β 希腊字母 + 下标 N） |
| tau_E / τe | **τ_E** |
| Zeff / Z eff | **Z_eff** |
| lambda q / λq | **λ_q** |
| Bt / BT | **B_t**（或 **B_φ**，全文统一） |
| Ip | **I_p** |

## 3. q-profile 与常见连写 (q-profile vs q profile)

- 作形容词/复合名词时用连字符：**q-profile**、**T_e-profile**、**n_e-profile**、**q_95-window**。
- 作"剖面"单独使用时：**the q profile**（无连字符）。规则：**复合修饰语加连字符，独立名词短语不加**。
- 同理：`H-mode pedestal`（独立）vs `H-mode-pedestal top`（复合修饰）。

## 4. 希腊字母与字体 (Greek letters & fonts)

- 用规范希腊字母名（见 terminology-ledger 第 11 节红线）：κ (kappa)、δ (delta)、β (beta)、χ (chi)、τ (tau)、ψ (psi)、φ (phi)、θ (theta)、λ (lambda)、ω (omega)、Ω (Omega)。
- 变量斜体、下标中代表物理量的字母斜体（`T_e` 的 e）、代表名词/数字的下标正体（`q_95` 的 95、`β_N` 的 N 按期刊惯例）。**全文只选一种下标字体约定，并贯彻到底**（见 consistency-sweep）。

## 5. 缩写首次定义 (First-use expansion)

首次出现给出全称，后续用缩写。润色时勿把首次定义删掉：

- `NBI`（neutral beam injection，中性束注入）、`ECRH`/`ECCD`、`ICRH`/`ICRF`、`LHCD`。
- `ELM`、`NTM`、`RWM`、`MSE`、`CXRS`、`TS`、`ECE`、`SOL`、`LCFS`、`ITB`、`ETB`、`VDE`、`MGI`、`SPI`、`PFM`、`TBR`、`dpa`。
- 中文论文：英文全称 + 中文 + 缩写；英文论文：英文全称 + 缩写。

## 6. 数量与单位 (Quantities & units)

- 温度：全文统一 `eV` 或 `keV`（1 keV ≈ 1.16×10^7 K，勿换算成 K）。
- 密度：统一 `m^-3` 或 `10^19/10^20 m^-3`。
- 功率 `MW`、储能 `MJ`、磁场 `T`、电流 `MA`、热通量 `MW/m²`、中子产额 `s^-1`、`λ_q` 用 `mm`。
- 见 `../../fusion-shared/core/physics-constants.md` 单位约定与红线。

## 7. 润色时的执行方式

1. 通读，建立术语清单（Terminology Ledger）。
2. 对每个术语锁定规范写法，替换全文变体。
3. 用 `../../fusion-shared/core/consistency-sweep.md` 做一次变体扫描，报告同一概念的多写法（如 H-mode 与 H mode 混用、Te 与 T_e 混用）。
4. 输出时标注替换为规范写法的位置，供作者确认（尤其期刊有特殊偏好时以期刊为准）。
