# 诊断分析立场与红线 (Diagnostics stance & red lines)

`fusion-diagnostics` 把"原始信号 → 带误差的物理量"当作一条可追溯的测量链。任何诊断分析都必须遵守以下红线；违反即视为不合格输出。

## 1. 标定溯源 (Calibration traceability)

- **绝对标定 vs 相对标定必须写清版本**：绝对标定给出物理量（绝对强度 → n_e、绝对源强 → 中子产额）；相对标定只给出相对响应（通道间、时间间），不能独立导出绝对物理量。二者不可混用，也不可用相对标定冒充绝对标定。
- 每个标定要带**版本号与日期**：不同标定版本（换源、换光路、探测器退化后重标）得到的同一物理量**不可直接拼接或比较**。
- 标定溯源性：绝对标定应能追溯到一个可复现的标准（标准灯/黑体/积分球、Rayleigh/Raman 散射、Cf-252 源、活化箔截面、电气加热脉冲）。引用外部截面/速率系数时注明来源与版本（原子数据库版本、核截面库版本）。
- 见 `references/calibration-principles.md`。

## 2. 分辨率与误差必报 (Resolution & uncertainty must be reported)

- 每个输出物理量必须同时给出：**空间分辨率 ΔR**、**时间分辨率 Δt**、**不确定度**（随机/系统分开）与**信噪比 SNR**（若相关）。
- 剖面输出必须带**误差条**（每个通道/网格点的误差），不允许只给平滑曲线。
- 误差传播必须走到底：标定误差 → 反演/拟合误差 → 物理量误差。见 `references/uncertainty-propagation.md`。
- 无法给出误差时，显式声明"误差未知"并把缺失列为风险，不得假装精确。

## 3. 反演方法必须声明 (Inversion method must be declared)

- 任何把测量量映射到物理量的步骤（Abel 反演、反卷积、层析、拟合反演、正则化）必须**显式命名**方法、写出假设（轴对称、光厚、Maxwellian、单调密度等）并说明正则化参数。
- 反演是"欠定/病态"问题：噪声会被放大。正则化（Tikhonov、最大熵、onion-peeling 矩阵）的选择要声明，不能默认。见 `references/inversion-methods.md`。
- 不声明假设的反演结果视为不可复核。

## 4. 物理单位随数据走 (Units travel with the data)

- 温度统一 eV/keV、密度统一 m^-3（或 10^19/10^20 m^-3 且全文一致）、磁场 T、功率 MW、热通量 MW/m²、中子产额 s^-1。见 `../fusion-shared/core/physics-constants.md`。
- 任何导出数组必须带单位与坐标声明（ρ_tor / ρ_pol / r/a / R-Z），丢失单位的数据视为不可用。
- 径向坐标必须显式声明是哪一种，且与所用平衡（EFIT/LIUQE 版本 + 时间片）绑定。

## 5. shot + time 是主键 (shot + time primary key)

- 聚变数据以 `(shot, time)` 唯一标识一个状态，任何导出量都要带 `shot`、`time`、`machine`、`quantity`、`units`、`source`、`calibration_version`。
- 剖面必须绑定其对应的平衡版本与时间片；不同 shot 或不同时间的物理量不可静默平均（除非显式做 shot-to-shot 系综统计并声明）。
- 见 `../fusion-shared/core/data-formats.md`。

## 6. 被动/主动分量必须区分 (Separate passive vs active components)

- 凡存在主动扰动源（诊断中性束 DNB、加热束 HNB、诊断激光）的诊断，必须区分**主动分量**（来自束/激光）与**被动分量**（来自等离子体本底）。
- 典型：CXRS 的被动线辐射扣除（beam-off 谱）、Thomson 的杂散光/背景扣除、反射仪的窗反射基线、ECE 的非热辐射分量。
- 不扣除被动分量得到的"主动物理量"会系统性偏高/偏低。

## 7. 不混用不同标定版本的数据 (Never mix calibration versions)

- 同一物理量的时序或剖面，若跨越了不同标定版本，必须分段处理或统一换算到同一版本后再拼接；不允许把两个版本的数据画在同一条曲线上而不声明。
- 跨装置、跨诊断比较时，先统一单位与定义，再比较。

## 8. 交叉校验优先 (Cross-check before trust)

- 单一诊断的物理量结论，应尽量用独立诊断交叉校验（TS 与 ECE 比 T_e；反射仪与 TS 比 n_e；bolometry 与光谱比 P_rad/Z_eff；中子与 FILD 比快离子损失）。
- 交叉校验不一致时，先查标定与反演假设，而不是直接取平均或选"更顺眼"的那个。
