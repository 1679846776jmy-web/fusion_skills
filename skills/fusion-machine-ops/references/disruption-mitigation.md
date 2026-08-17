# 破裂缓解策略 (Disruption Mitigation)

破裂缓解的目标：在探测到前兆后，于热猝灭(TQ)前/电流猝灭(CQ)期间耗散等离子体能量、抑制
逃逸电子(RE)、减轻电磁与热负荷。策略分"主动避免"与"破裂时缓解"两类。术语见
`../fusion-shared/core/terminology-ledger.md`。

## 1. 主动避免 (avoidance)

### 误差场修正 (error field correction, EFC)
- 用误差场校正线圈补偿固有误差场 B_pen/B_t，抑制 locked mode 触发。
- 关键参数：误差场锁定阈值，由 m/n=2/1 撕裂模锁模实验标定。

### locked mode 探测与解锁 (detection & unlocking)
- Mirnov 线圈实时探测模锁定（旋转降至零）；一旦锁定，通过 ECCD/ECRH 局部加热或旋转
  恢复模转动，避免其成长为破裂。

### 位形与剖面控制
- 控制 I_p、B_t、κ 使 q_95 留裕度；维持垂直位置稳定；避免密度逼近 n_GW。
- 实时剖面控制（ECCD/NBI）抑制 NTM 增长。

## 2. 破裂时缓解 (mitigation)

### MGI（大量气体注入, massive gas injection）
- 原理：快速注入大量惰性气体（Ar/Ne/He 或混合），提升辐射功率 P_rad，在 TQ/CQ 期间
  均匀辐射耗散能量，抑制 RE 形成。
- 关键：注入量、注入速率、触发时刻（前兆后越早越好）；阀门响应时间与位置。
- 局限：注入位置与混合均匀性影响效果；对大装置穿透有限。

### SPI（破碎弹丸注入, shattered pellet injection）
- 原理：大弹丸（氘/氖/氩等）在进入前被破碎成碎片，穿透更深、沉积更均匀，辐射耗散更强。
- ITER 首选缓解手段；碎片尺寸/速度/材料决定耗散效率与 RE 抑制。

### 垂直控制 (vertical control)
- 拉长位形依赖主动垂直控制线圈；破裂时维持控制可减缓 VDE、降低 halo current。
- 位形降 κ、及时触发缓解注入可缩短 CQ、减少 VDE 冲击。

## 3. 逃逸电子抑制 (runaway electron suppression)

- 提高 CQ 期间密度（MGI/SPI 注入）增加碰撞阻尼，使电场 E < E_c（临界场）。
- 避免低密度 CQ（低密度更易形成 RE 束）。
- 探测：HXR 诊断监测 RE 束能量与电流；必要时用位形控制避免 RE 束集中脱靶。

## 4. 缓解评估清单

- [ ] 前兆探测是否实时可靠（locked mode / VDE / P_rad / HXR）？
- [ ] MGI/SPI 触发时刻是否在前兆后足够早？
- [ ] 注入材料与量是否匹配装置规模（ITER/CFETR 用 SPI 优先）？
- [ ] 垂直控制是否在位形降 κ 后仍有效？
- [ ] RE 束能量/电流是否被抑制到可接受水平？
- [ ] halo current 与热负荷是否在部件承受范围内？
