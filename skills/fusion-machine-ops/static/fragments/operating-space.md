# 运行空间映射 (Operating-Space Mapping)

运行空间用三组关系图刻画：β_N vs n/n_GW、q_95 vs I_p、P_aux vs n_e。目标是把一次放电的运行点
"画"进可运行域，并识别它与各极限的裕度。定义以 `../../fusion-shared/core/parameter-definitions.md`
为准。

## 三张图

### 1. β_N vs n/n_GW（比压–密度空间）

- 横轴 n_e/n_GW（Greenwald 份额，0–1+），纵轴 β_N。
- 上界 = Troyon β 极限（无壁 ~2.8 / 有壁 ~3.5–4）。
- 右界 = Greenwald 密度极限 n/n_GW → 1。
- H-mode/advanced 常在高 β_N、中高 n/n_GW 区域；接近右上角即"高 β 高密度"挑战区
  （RWM / NTM / 破裂风险）。
- 目标运行点应留裕度：β_N < 适用的 β_N 极限，n/n_GW < ~0.9。

### 2. q_95 vs I_p（安全因子–电流空间）

- 横轴 I_p（或 I_p/B_t 归一化），纵轴 q_95。
- q_95 由 I_p、B_t、a、κ、δ 决定；I_p 升高（或 B_t 降低）→ q_95 下降。
- 下限 q_95 > 2（kink 稳定性硬边界）；多数运行取 q_95 ≥ 3 留裕度。
- 低 q_95 高 I_p 是高性能区，但更接近 MHD 不稳定与破裂域。

### 3. P_aux vs n_e（加热–密度空间）

- 横轴 n_e，纵轴 P_aux（或 P_aux/P_LH）。
- 标出 L-H 转换功率阈值 P_LH（随 n_e、B_t、R 变化）；P_aux > P_LH 区域可进 H-mode。
- 给定 P_aux 可估计可达 n_e 与 β_N，并与密度极限、加热额定功率交叉核对。

## 定位目标运行点 (locate a target point)

1. 由 I_p、B_t、a、κ、δ 计算 q_95 与 n_GW = I_p/πa²（公式见 `parameter-definitions.md`）。
2. 由 P_aux、几何、约束定标律估计 β_N 与 n_e。
3. 在 β_N vs n/n_GW 图上标注 (n/n_GW, β_N)；检查是否在 Troyon 与 Greenwald 围成的可运行域内。
4. 检查 q_95 vs I_p 是否 q_95 > 2（目标 ≥ 3）且留裕度；检查 P_aux 是否足以进入目标约束模式。
5. 记录裕度（margin）：β_N/β_N,max、n/n_GW、q_95 − 2、P_aux/P_LH。

> 凡越过边界的点必须标注为"不可运行/需缓解"，不得当作可行运行点（见
> `../../static/core/stance.md`）。
