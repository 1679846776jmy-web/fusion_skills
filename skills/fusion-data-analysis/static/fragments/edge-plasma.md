# 边缘等离子体分析 (Edge Plasma)

覆盖：H-mode/L-mode 识别、L-H 转换、ELM 频率/能量统计、pedestal 参数提取、SOL 参数。术语与
定义以 `../../fusion-shared/core/terminology-ledger.md` 与
`../../fusion-shared/core/parameter-definitions.md` 为准。

## 1. H-mode / L-mode 识别

- 判据（组合使用，勿单点下结论）：
  - 储能 W_MHD 或 D_α 信号突变：L→H 时 D_α 骤降、储能上升（台基建立）。
  - 密度/温度台基：边缘 n_e、T_e 在 H-mode 出现 pedestal（台基）。
  - 约束增强：H98(y,2) 显著 > 1。
- L-H 转换功率阈值 P_LH：与 B_t、n_e、位形相关；记录转换时刻 t_LH 与 P_aux 相对 P_LH 位置。
- 识别 H-L 反向转换（back transition）与 ELM-free / QH-mode / EHO 等分支（安静 H 模 QH-mode、
  边缘谐波振荡 EHO）。

## 2. ELM 频率 / 能量统计

- ELM 检测：D_α / SXR / 偏滤器靶板信号尖峰识别，去噪 + 阈值 + 死时间，得到 ELM 时间序列。
- f_ELM：ELM 出现频率（Hz），由尖峰间隔统计（平均 + 分布）。
- 单次 ELM 能量损失：ΔW_ELM ≈ 储能台阶下降（W_MHD 的 pre/post ELM 差），常归一化
  ΔW_ELM / W_ped（%）。峰值损失、平均损失、分布（最大 ELM 关注材料损伤）。
- 分类 Type-I / Type-III 判据见 `mhd-stability.md` §5（频率-功率趋势 + 损失幅度）。
- 报告：f_ELM、ΔW_ELM（均值/峰值/占 W_ped 百分比）、ELM 类型、与 P_aux 的关系曲线。

## 3. Pedestal 参数提取

- 台基拟合：用 mtanh（`profile.md` §2）拟合边缘 n_e、T_e 剖面，得：
  - 台基顶部 ψ_ped / ρ_ped（台基位置）、T_ped（台基顶部温度，keV）、n_ped（台基顶部密度）、
    p_ped（台基压强，kPa）。
  - 台基宽度 Δ_ped（径向宽度，m 或 ψ_N）。
- 关键量：pedestal 压强 p_ped（决定 β_ped 与 ELM 稳定性）、台基梯度（与 peeling-ballooning
  稳定性、Type-I ELM 触发相关）。
- 误差：拟合参数协方差传播到 p_ped、Δ_ped；注意台基位置对 mtanh 初始值敏感，给残差与
  χ² 检查。

## 4. SOL 参数

- 刮削层（SOL）：LCFS 之外到壁/偏滤器靶板的开放磁力线区域。
- 关键量：
  - 功率衰减长度 λ_q：靶板热通量径向 e 折长度（mm），由红外热像/热电偶/朗缪尔探针沿靶板
    剖面拟合 q(s) = q_0 exp(−s/λ_q)。
  - 靶板峰值热通量 q_peak（MW/m²）、平行热通量 q_∥（MW/m²）。
  - SOL 的 n_e、T_e 剖面（朗缪尔探针/反射仪），衰减长度 λ_n、λ_T。
- 脱靶判定：靶板 T_e、q_peak 相对附着态下降程度（附着/部分脱靶/完全脱靶）。

## 5. 输出与 QA

- 报告：约束模式（H/L-mode + 转换时刻与 P_LH 位置）、ELM 统计（f_ELM、ΔW_ELM、类型）、
  pedestal 参数（ψ_ped、T_ped、n_ped、p_ped、Δ_ped）、SOL 参数（λ_q、q_peak、q_∥、脱靶度）。
- 术语规范：H-mode/L-mode 连字符、ELM 复数 ELMs、SOL 全大写、pedestal/台基一致。
- 与 `../../fusion-shared/core/consistency-sweep.md` 对账；单位一致（keV、MW/m²、mm、%）。
