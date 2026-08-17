# 聚变术语双语对照表 (Fusion Terminology Ledger)

单一事实来源 (single source of truth)。所有 fusion-* skill 在需要术语规范、符号拼写、缩写首次定义时加载本文件。
约定：首次出现给出完整英文 + 中文 + 缩写；后续使用缩写。符号一律使用规范下标形式。

## 1. 约束模式与运行 (Confinement regimes & operation)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| High confinement mode | 高约束模 | H-mode | H-mode（连字符，勿写 H mode / Hmode） |
| Low confinement mode | 低约束模 | L-mode | L-mode |
| Improved confinement mode | 增强约束模 | I-mode | I-mode |
| Edge Localized Mode | 边缘局域模 | ELM | ELM；复数 ELMs（勿写 ELM's） |
| L-H transition | L-H 转换 | L-H transition | 连字符 |
| H-L back transition | H-L 反向转换 | H-L transition | |
| Power threshold | 功率阈值 | P_LH | |
| Confinement time | 能量约束时间 | τ_E | 下标 E 斜体 |
| Energy confinement enhancement factor | 能量约束增强因子 | H98(y,2) | 使用 y,2 下标 |
| Global energy confinement time | 全局能量约束时间 | τ_E,th | |
| Lawson criterion | 劳森判据 | nτ_E T | |
| Fusion triple product | 聚变三重积 | nTτ_E | |
| Ignition | 点火 | — | |
| Burning plasma | 燃烧等离子体 | — | |
| Alpha heating | α 粒子加热 | P_α | |
| Q value (fusion gain) | 聚变增益因子 | Q | Q = P_fus / P_aux |
| Scientific breakeven | 科学盈亏平衡 | Q = 1 | |
| Divertor | 偏滤器 | — | |
| Limiter | 限制器 | — | |
| X-point | X 点 | — | |
| O-point | O 点 | — | |
| Separatrix | 分界面/分界线 | — | |
| Scrape-off layer | 刮削层 | SOL | SOL（大写，勿写 Sol / sol） |
| Last closed flux surface | 最外闭合磁面 | LCFS | |
| Pedestal | 台基 | — | |
| Pedestal top | 台基顶部 | ψ_ped | |
| Pedestal width | 台基宽度 | Δ_ped | |
| Disruption | 破裂 | — | |
| Vertical displacement event | 垂直位移事件 | VDE | |
| Runaway electron | 逃逸电子 | RE | |
| Massive gas injection | 大量气体注入 | MGI | |
| Shattered pellet injection | 破碎弹丸注入 | SPI | |
| Greenwald density limit | 格林沃尔德密度极限 | n_GW | n_GW = I_p / πa² |
| Density limit | 密度极限 | n_limit | |
| Gas puffing | 充气 | — | |
| Pellet injection | 弹丸注入 | PI | |
| Plasma current | 等离子体电流 | I_p | |
| Toroidal magnetic field | 环向磁场 | B_t / B_φ | |
| Poloidal magnetic field | 极向磁场 | B_p / B_θ | |
| Plasma current ramp-up | 电流爬升 | — | |
| Current flat-top | 电流平顶 | — | |
| Current ramp-down | 电流下降 | — | |
| Plasma breakdown | 等离子体击穿 | — | |
| Wall conditioning | 壁处理 | — | |
| Boronization | 硼化 | — | |
| Lithium coating | 锂涂覆 | — | |

## 2. 平衡与磁面 (Equilibrium & flux surfaces)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Magnetic axis | 磁轴 | R_axis | |
| Major radius | 大半径 | R / R_0 | |
| Minor radius | 小半径 | a / r | |
| Aspect ratio | 环径比 | A = R/a | |
| Elongation | 拉长比 | κ | 希腊字母 kappa |
| Triangularity | 三角变形 | δ | 希腊字母 delta |
| Safety factor | 安全因子 | q | |
| Safety factor at 95% flux | 95% 磁面安全因子 | q_95 | 下标 |
| Safety factor on axis | 轴上安全因子 | q_0 | |
| Edge safety factor | 边缘安全因子 | q_a / q_95 | |
| Magnetic shear | 磁剪切 | s = (r/q)(dq/dr) | |
| Poloidal flux | 极向磁通 | ψ_p | |
| Toroidal flux | 环向磁通 | Φ / ψ_t | |
| Normalized poloidal flux | 归一化极向磁通 | ρ / ψ_N | ρ = sqrt((Φ−Φ_axis)/(Φ_L−Φ_axis)) |
| Normalized minor radius | 归一化小半径 | r/a / ρ_tor | |
| Flux surface | 磁面 | — | |
| Grad-Shafranov equation | Grad-Shafranov 方程 | G-S equation | |
| Equilibrium reconstruction | 平衡重建 | — | |
| EFIT | EFIT 平衡反演代码 | EFIT | |
| LIUQE | LIUQE 平衡反演代码 | LIUQE | |
| Toroidal beta | 环向比压 | β_t | |
| Poloidal beta | 极向比压 | β_p | |
| Normalized beta | 归一化比压 | β_N | β_N = β_t a B_t / I_p |
| Troyon limit | 特鲁瓦永极限 | β_N,max | |
| Plasma inductance | 等离子体电感 | l_i | |
| Internal inductance | 内电感 | l_i | |
| Vacuum vessel | 真空室 | — | |
| Plasma shaping | 等离子体位形 | — | |
| Double null | 双零位形 | DN | |
| Single null | 单零位形 | SN | |
| Lower single null | 下单零 | LSN | |
| Upper single null | 上单零 | USN | |

## 3. 剖面与输运 (Profiles & transport)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Electron temperature | 电子温度 | T_e | 下标 e 斜体 |
| Ion temperature | 离子温度 | T_i | |
| Electron density | 电子密度 | n_e | |
| Ion density | 离子密度 | n_i | |
| Effective charge | 有效电荷数 | Z_eff | |
| Toroidal rotation | 环向旋转 | v_φ / v_t | |
| Poloidal rotation | 极向旋转 | v_θ | |
| Normalized temperature gradient | 归一化温度梯度 | R/L_T | R/L_T = −R ∇T/T |
| Normalized density gradient | 归一化密度梯度 | R/L_n | |
| Temperature gradient scale length | 温度梯度标长 | L_T | |
| Thermal diffusivity (electron) | 电子热扩散系数 | χ_e | 希腊字母 chi |
| Thermal diffusivity (ion) | 离子热扩散系数 | χ_i | |
| Particle diffusivity | 粒子扩散系数 | D | |
| Convection velocity | 对流速度 | V / v_pinch | |
| Neoclassical transport | 新经典输运 | — | |
| Anomalous transport | 反常输运 | — | |
| Turbulent transport | 湍流输运 | — | |
| Gyrokinetic | 回旋动理学 | — | |
| Gyro-Bohm scaling | 回旋玻姆定标 | — | |
| Power balance | 功率平衡 | — | |
| Stored energy | 储能 | W / W_MHD | |
| Ohmic heating | 欧姆加热 | P_ohm | |
| Auxiliary heating power | 辅助加热功率 | P_aux | |
| Radiated power | 辐射功率 | P_rad | |
| Energy confinement | 能量约束 | — | |
| Internal transport barrier | 内部输运垒 | ITB | |
| External transport barrier | 外部输运垒 | ETB | |
| Profile stiffness | 剖面刚度 | — | |
| Critical gradient | 临界梯度 | (R/L_T)_crit | |

## 4. MHD 稳定性 (MHD stability)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Magnetohydrodynamics | 磁流体力学 | MHD | |
| Ideal MHD | 理想 MHD | — | |
| Resistive MHD | 电阻 MHD | — | |
| Kink mode | 扭曲模 | — | |
| Tearing mode | 撕裂模 | — | |
| Neoclassical tearing mode | 新经典撕裂模 | NTM | |
| Sawtooth | 锯齿 | — | |
| Internal kink | 内扭曲模 | m/n=1/1 | |
| Ballooning mode | 气球模 | — | |
| Resistive wall mode | 电阻壁模 | RWM | |
| Toroidal Alfvén eigenmode | 环向阿尔芬本征模 | TAE | |
| Beta-induced Alfvén eigenmode | 比压诱发阿尔芬本征模 | BAE | |
| Energetic particle mode | 高能粒子模 | EPM | |
| Fishbone | 鱼骨模 | — | |
| Poloidal mode number | 极向模数 | m | |
| Toroidal mode number | 环向模数 | n | |
| No-wall beta limit | 无壁比压极限 | β_N^no-wall | |
| With-wall beta limit | 有壁比压极限 | β_N^with-wall | |
| Stability index | 稳定性指数 | n_c / α | |
| Magnetic island | 磁岛 | w | 磁岛宽度 |
| Island width | 磁岛宽度 | W_island | |
| Locked mode | 锁模 | — | |
| Mode locking | 模锁定 | — | |
| Error field | 误差场 | B_pen / B_t | |
| Field penetration | 场穿透 | — | |
| Disruption precursor | 破裂前兆 | — | |
| Edge harmonic oscillation | 边缘谐波振荡 | EHO | |
| Quiescent H-mode | 安静 H 模 | QH-mode | |

## 5. 加热与电流驱动 (Heating & current drive)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Neutral beam injection | 中性束注入 | NBI | |
| Neutral beam power | 中性束功率 | P_NBI | |
| Beam energy | 束能量 | E_beam | |
| Beam species | 束粒子种类 | D / H / He | |
| Ion cyclotron resonance heating | 离子回旋共振加热 | ICRH / ICRF | |
| Electron cyclotron resonance heating | 电子回旋共振加热 | ECRH | |
| Electron cyclotron current drive | 电子回旋电流驱动 | ECCD | |
| Lower hybrid current drive | 低杂波电流驱动 | LHCD | |
| Lower hybrid wave | 低杂波 | LH / LHW | |
| Radio frequency | 射频 | RF | |
| Wave frequency | 波频率 | f / ω | |
| Cyclotron frequency | 回旋频率 | ω_ce / Ω | |
| Ion cyclotron frequency | 离子回旋频率 | ω_ci | |
| Plasma frequency | 等离子体频率 | ω_pe | |
| Cutoff | 截止 | — | |
| Resonance | 共振 | — | |
| Current drive efficiency | 电流驱动效率 | η_CD | |
| Non-inductive current | 非感应电流 | I_non-ind | |
| Bootstrap current | 自举电流 | I_BS | |
| Bootstrap fraction | 自举电流份额 | f_BS | |
| Fast ion | 快离子 | — | |
| Fast ion loss | 快离子损失 | — | |
| Slowing-down time | 慢化时间 | τ_s | |
| Pitch angle | 螺距角 | — | |
| Wave heating | 波加热 | — | |

## 6. 诊断 (Diagnostics)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Thomson scattering | 汤姆逊散射 | TS | |
| Electron cyclotron emission | 电子回旋辐射 | ECE | |
| Charge exchange recombination spectroscopy | 电荷交换复合光谱 | CXRS | |
| Motional Stark Effect | 运动斯塔克效应 | MSE | |
| Bolometry | 辐射热测量/测辐射热 | — | |
| Foil bolometer | 箔测辐射热计 | — | |
| Total radiated power | 总辐射功率 | P_rad,tot | |
| Neutron diagnostics | 中子诊断 | — | |
| Neutron yield | 中子产额 | Y_n / S_n | |
| Neutron flux | 中子通量 | Γ_n | |
| Reflectometry | 反射仪 | — | |
| Langmuir probe | 朗缪尔探针 | — | |
| Magnetic probe | 磁探针 | Mirnov coil | |
| Mirnov coil | 米尔诺夫线圈 | — | |
| Rogowski coil | 罗戈夫斯基线圈 | — | |
| Interferometer | 干涉仪 | — | |
| Polarimeter | 偏振仪 | — | |
| Faraday rotation | 法拉第旋转 | — | |
| Spectrometer | 光谱仪 | — | |
| Visible spectroscopy | 可见光谱 | — | |
| Vacuum ultraviolet spectroscopy | 真空紫外光谱 | VUV | |
| Soft X-ray | 软 X 射线 | SXR | |
| Hard X-ray | 硬 X 射线 | HXR | |
| Electron cyclotron radiometer | 电子回旋辐射计 | ECE radiometer | |
| Charge exchange | 电荷交换 | CX | |
| Photon flux | 光子通量 | — | |
| Line-of-sight | 视线 | LOS | |
| Abel inversion | 阿贝尔反演 | — | |
| Calibration | 标定/校准 | — | |
| Absolute calibration | 绝对标定 | — | |
| Relative calibration | 相对标定 | — | |
| Spatial resolution | 空间分辨率 | ΔR | |
| Temporal resolution | 时间分辨率 | Δt | |
| Signal-to-noise ratio | 信噪比 | SNR | |

## 7. 边缘等离子体与偏滤器 (Edge & divertor)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Divertor target | 偏滤器靶板 | — | |
| Inner divertor | 内偏滤器 | — | |
| Outer divertor | 外偏滤器 | — | |
| Strike point | 打击点 | — | |
| Detachment | 脱靶/脱离 | — | |
| Attached regime | 附着态 | — | |
| Detached regime | 脱靶态 | — | |
| Partial detachment | 部分脱靶 | — | |
| Full detachment | 完全脱靶 | — | |
| Recycling | 再循环 | — | |
| Sputtering | 溅射 | — | |
| Erosion | 侵蚀 | — | |
| Redeposition | 再沉积 | — | |
| Heat flux | 热通量 | q | q_peak / q_∥ |
| Parallel heat flux | 平行热通量 | q_∥ | |
| Heat flux width | 热通量宽度 | λ_q | |
| Power decay length | 功率衰减长度 | λ_q | |
| Sheath | 鞘层 | — | |
| Plasma sheath | 等离子体鞘层 | — | |
| Bohm criterion | 玻姆判据 | — | |
| Mach number | 马赫数 | M | |
| Flow reversal | 流动反转 | — | |
| Impurity | 杂质 | — | |
| Intrinsic impurity | 固有杂质 | — | |
| Seeded impurity | 注入杂质 | — | |
| Radiative divertor | 辐射偏滤器 | — | |
| Gas puff impurity seeding | 杂质充气注入 | — | |
| Tungsten divertor | 钨偏滤器 | W divertor | |
| Carbon divertor | 碳偏滤器 | C divertor | |
| Plasma-facing component | 面向等离子体部件 | PFC | |
| First wall | 第一壁 | FW | |
| Divertor cassette | 偏滤器盒 | — | |
| Snowflake divertor | 雪花偏滤器 | SFD | |
| Super-X divertor | 超级 X 偏滤器 | SXD | |
| X-divertor | X 偏滤器 | XD | |
| Flux expansion | 磁通扩展 | f_x | |
| Impurity screening | 杂质屏蔽 | — | |
| Pumping | 抽气 | — | |
| Cryopump | 低温泵 | — | |

## 8. 材料与工程 (Materials & engineering)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Plasma-facing material | 面向等离子体材料 | PFM | |
| Tungsten | 钨 | W | |
| Beryllium | 铍 | Be | |
| Molybdenum | 钼 | Mo | |
| Lithium | 锂 | Li | |
| Boron | 硼 | B | |
| Carbon fiber composite | 碳纤维复合材料 | CFC | |
| Blanket | 包层 | — | |
| Breeding blanket | 增殖包层 | — | |
| Tritium breeding ratio | 氚增殖比 | TBR | |
| Tritium | 氚 | T | |
| Deuterium | 氘 | D | |
| Protium (hydrogen) | 氕（氢） | H | |
| Tritium retention | 氚滞留 | — | |
| Tritium permeation | 氚渗透 | — | |
| Neutron irradiation | 中子辐照 | — | |
| Displacement per atom | 每原子位移数 | dpa | |
| Helium embrittlement | 氦脆 | — | |
| Swelling | 肿胀 | — | |
| Reduced activation ferritic martensitic steel | 低活化铁素体/马氏体钢 | RAFM | |
| Eurofer | Eurofer 钢 | — | |
| Oxide dispersion strengthened steel | 氧化物弥散强化钢 | ODS | |
| Superconducting magnet | 超导磁体 | — | |
| Toroidal field coil | 环向场线圈 | TF coil | |
| Poloidal field coil | 极向场线圈 | PF coil | |
| Central solenoid | 中心螺管 | CS | |
| Vacuum vessel | 真空室 | VV | |
| Cryostat | 杜瓦/低温恒温器 | — | |
| Heating neutral beam | 加热中性束 | HNB | |
| Diagnostic neutral beam | 诊断中性束 | DNB | |
| Electron cyclotron launcher | 电子回旋发射器 | EC launcher | |
| Gyrotron | 回旋管 | — | |
| Klystron | 速调管 | — | |
| Radio frequency power supply | 射频电源 | RF PS | |

## 9. 装置与几何 (Devices & geometry)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Tokamak | 托卡马克 | — | |
| Stellarator | 仿星器 | — | |
| Spherical tokamak | 球形托卡马克 | ST | |
| Reversed field pinch | 反场箍缩 | RFP | |
| Spheromak | 球形马克 | — | |
| Magnetic confinement fusion | 磁约束聚变 | MCF | |
| Inertial confinement fusion | 惯性约束聚变 | ICF | |
| Toroidal direction | 环向 | φ | |
| Poloidal direction | 极向 | θ | |
| Radial direction | 径向 | r / ρ | |
| Inboard side | 内侧（高场侧） | HFS | |
| Outboard side | 外侧（低场侧） | LFS | |
| High field side | 高场侧 | HFS | |
| Low field side | 低场侧 | LFS | |
| Midplane | 中平面 | — | |
| Vertical position | 垂直位置 | Z | |
| Horizontal position | 水平位置 | R | |
| Plasma volume | 等离子体体积 | V_p | |
| Plasma surface area | 等离子体表面积 | S_p | |
| Triangularity (upper) | 上三角变形 | δ_u | |
| Triangularity (lower) | 下三角变形 | δ_l | |
| Squareness | 方形度 | ζ | |
| Gaps | 间隙 | — | |
| Wall radius | 壁半径 | R_wall | |

## 10. 惯性约束聚变 (Inertial confinement fusion)

| 英文 | 中文 | 符号/缩写 | 规范写法 |
|------|------|-----------|----------|
| Implosion | 内爆 | — | |
| Ablation | 烧蚀 | — | |
| Hot spot | 热点 | — | |
| Cold fuel | 冷燃料 | — | |
| Ignition | 点火 | — | |
| Gain | 增益 | G | |
| Areal density | 面密度 | ρR | |
| Convergence ratio | 汇聚比 | CR | |
| Laser energy | 激光能量 | E_laser | |
| Hohlraum | 黑腔 | — | |
| Direct drive | 直接驱动 | — | |
| Indirect drive | 间接驱动 | — | |
| Radiation temperature | 辐射温度 | T_r | |
| National Ignition Facility | 国家点火装置 | NIF | |
| Capsule | 靶丸 | — | |
| Symmetry | 对称性 | — | |
| Mix | 混合 | — | |
| Rayleigh-Taylor instability | 瑞利-泰勒不稳定性 | RTI | |

## 11. 常用物理量与符号约定 (Symbols)

| 符号 | 含义 | 单位 |
|------|------|------|
| I_p | 等离子体电流 | MA |
| B_t | 环向磁场 | T |
| n_e | 电子密度 | m^-3 |
| T_e | 电子温度 | eV / keV |
| T_i | 离子温度 | eV / keV |
| q_95 | 95% 磁面安全因子 | — |
| β_N | 归一化比压 | — |
| β_p | 极向比压 | — |
| β_t | 环向比压 | % |
| τ_E | 能量约束时间 | s |
| P_fus | 聚变功率 | MW |
| P_aux | 辅助加热功率 | MW |
| P_rad | 辐射功率 | MW |
| W_MHD | 磁流体储能 | MJ |
| Z_eff | 有效电荷数 | — |
| l_i | 内电感 | — |
| κ | 拉长比 | — |
| δ | 三角变形 | — |
| n_GW | Greenwald 密度 | 10^20 m^-3 |
| λ_q | 热通量衰减长度 | mm |
| Y_n | 中子产额 | s^-1 |
| TBR | 氚增殖比 | — |

## 术语拼写红线 (spelling red lines)

- H-mode / L-mode / I-mode：一律连字符。
- ELM：复数 ELMs，不加撇号。
- SOL：全大写。
- 下标：T_e、T_i、n_e、n_i、q_95、β_N、τ_E、Z_eff、λ_q（下标斜体或正体按目标期刊，但全文一致）。
- 勿写 "H mode"、"H-Mode"、"ELM's"、"sol"、"q95"、"beta N"、"Te"（除非目标期刊明确要求）。
- 希腊字母用规范名：κ (kappa)、δ (delta)、β (beta)、χ (chi)、τ (tau)、ψ (psi)、φ (phi)、θ (theta)、λ (lambda)、ω (omega)、Ω (Omega)。
