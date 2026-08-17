# MHD 稳定性分析 (MHD Stability)

覆盖：理想/电阻 MHD 模式识别（m/n 模数）、no-wall/with-wall β_N 极限、RWM、ELM 分类。术语与
定义以 `../../fusion-shared/core/terminology-ledger.md` 与
`../../fusion-shared/core/parameter-definitions.md` 为准。

## 1. m/n 模式识别 (Mode identification)

- 极向模数 m（扰动沿极向角周期数）、环向模数 n（沿环向角周期数）；共振条件 q = m/n（有理面）。
- 识别流程：Mirnov 磁探针阵列信号做空间/时间 Fourier 分解 → 提取 m/n；软 X 射线（SXR）/ECE
  看模式径向位置与旋转。
- 常见模式与特征：
  - 锯齿 sawtooth：m/n = 1/1 内扭曲模，芯部 q_0 < 1，周期崩溃。
  - 撕裂模 tearing mode：电阻 MHD，共振有理面 q = m/n，形成磁岛（宽度 w）。
  - 新经典撕裂模 NTM：m/n = 2/1、3/2 常见，自举电流缺失驱动，锁模风险。
  - 内扭曲/外扭曲 kink：理想 MHD，与电流剖面、q 剖面边缘有关。
  - 气球模 ballooning：高 n、高 β 边缘，理想 MHD。
- 输出：m/n、有理面位置（由 `equilibrium.md` 的 q-profile 定 q=m/n 位置）、旋转频率、磁岛宽度、
  锁模判定。

## 2. 理想 / 电阻 MHD

- 理想 MHD：无电阻，守恒磁通，主导快不稳定性（kink、ballooning、外部扭曲）；判据用
  稳定性代码（DCON/ELITE/GATO 等）或 Troyon 定标 β_N 极限。
- 电阻 MHD：有限电阻，磁重联允许磁岛生长（tearing、NTM），生长率与电阻、Δ′ 相关。
- 分辨：模式频率、有理面共振、是否随 β 增长、锁模行为；实验上 NTM 见磁岛、频率锁定。

## 3. no-wall / with-wall β_N 极限

- 归一化比压 β_N = β_t[%] · a[m] · B_t[T] / I_p[MA]（口径见 stance §7）。
- β_N^no-wall：无导电壁时的理想 MHD β_N 上限（Troyon 无壁 ~2.8）。
- β_N^with-wall：有理想导电壁时上限（Troyon 有壁 ~3.5–4）；实际介于二者之间，取决于壁电阻
  与模式旋转。
- 分析：把实验 β_N 与极限画在一张运行空间图（β_N vs n/n_GW 或 β_N vs q_95），标注 no-wall/
  with-wall 线（引用具体装置的稳定性计算结果，勿套通用数当定论）。

## 4. RWM（电阻壁模）

- RWM：由电阻壁稳定不足产生的 kink 分支，n=1 为主；与 β_N 超 no-wall 极限、等离子体旋转、
  误差场相关。
- 判定：β_N 是否进入 no-wall 与 with-wall 之间；RWM 与误差场放大、旋转下降、锁模/破裂前兆
  关联。
- 分析要点：旋转、误差场（B_pen/B_t）、主动反馈（如 DIII-D 的 RWM 线圈）状态。

## 5. ELM 分类 (Type-I / Type-III)

- Type-I ELM（大 ELM）：中高 β、中等密度以上，频率低、单次能量损失大 ΔW_ELM/W_ped 高，
  H98 高；与理想气球/剥离模（peeling-ballooning）相关。
- Type-III ELM（小 ELM）：低密度、接近 L-H 功率阈值，频率高、单次损失小，随功率升高频率
  下降（与 Type-I 相反趋势）。
- 分类依据：ELM 频率-功率关系（Type-I 随 P 升 f 升；Type-III 随 P 升 f 降）、ΔW_ELM、
  pedestal 参数、H 因子。
- 与 `edge-plasma.md` 的 ELM 统计、pedestal 提取联动；QH-mode/EHO 作为无 ELM 分支单列。

## 6. 输出与 QA

- 报告：识别出的模式（m/n、类型、有理面、频率、岛宽）、β_N 相对 no-wall/with-wall 位置、
  RWM 判定、ELM 分类及判据。
- 术语规范：NTM、RWM、ELM、QH-mode、EHO 首现全称 + 中文；m/n 写 2/1、3/2 形式。
- 与 `../../fusion-shared/core/consistency-sweep.md` 对账；β_N 口径一致（stance §7）。
