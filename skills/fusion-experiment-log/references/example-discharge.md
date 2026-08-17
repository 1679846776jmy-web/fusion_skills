# 放电日志示例 (Discharge Log Example)

以下是一个虚构托卡马克放电的完整日志示例。所有 shot/参数均为演示用虚构值，仅展示格式与填写规范；真实参数以装置官方数据与 `../fusion-shared/core/machine-database.md` 为准。

---

```yaml
---
shot: 60001
date: 2026-05-29
machine: EAST
purpose: L-H 转换功率阈值随密度扫描
Ip: 0.8
Bt: 2.5
kappa: 1.7
delta: 0.5
heating:
  NBI: 2.0
  ECRH: 1.0
  ICRH: 0.0
  LHCD: 1.5
  P_total: 4.5
density_target: 4.0
n_GW_fraction: 0.6
configuration: LSN
q95: 4.2
beta_N: 1.5
diagnostics:
  - name: TS
    calibration: 绝对标定
    sampling_rate: 50 Hz
  - name: ECE
    calibration: 相对标定
    sampling_rate: 20 kHz
  - name: bolometry
    calibration: 绝对标定
    sampling_rate: 1 kHz
anomaly: false
anomaly_ref:
tags: [EAST, L-H转换, LSN, 密度扫描]
---

# 实验目的

在 n_e = 4.0×10^19 m^-3（约 0.6 n_GW）下扫描 P_aux，确定 L-H 转换功率阈值 P_LH，用于与密度定标律对比。

# 放电过程

1. 击穿与电流爬升：欧姆击穿，I_p 以 0.5 MA/s 爬升至 0.8 MA 平顶，过程平稳。
2. 电流平顶：I_p = 0.8 MA，B_t = 2.5 T，n_e = 4.0×10^19 m^-3，平顶 4 s。
3. 位形与 X 点：LSN 下单零，打击点位于外靶板。
4. 加热投入：t = 2.0 s 投入 NBI 2.0 MW + ECRH 1.0 MW + LHCD 1.5 MW，合计 P_aux = 4.5 MW。
5. 放电终止：t = 6.0 s 正常斜坡下降，无破裂。

# 诊断记录

- TS（绝对标定，50 Hz）：芯部与边缘 T_e、n_e 正常。
- ECE（相对标定，20 kHz）：径向 32 通道 T_e 剖面正常。
- bolometry（绝对标定，1 kHz）：P_rad 总辐射正常。
- Dα 信号用于 H-mode 判定（t = 2.3 s 出现 H-mode 特征）。

# 异常

无。

# 结果要点

- t = 2.3 s 进入 H-mode（Dα 下降），P_LH ≈ 3.5 MW（本次密度下）。
- ELM 频率 f_ELM ≈ 80 Hz（I 类 ELM）。
- 平顶储能 W_MHD ≈ 0.18 MJ，β_N ≈ 1.5，q_95 ≈ 4.2。
- 待平衡重建（EFIT）与剖面分析确认阈值定标。

# 下一步

- EFIT 平衡重建，回填 q_95、β_N 实测值。
- 剖面拟合（T_e/n_e），计算 pedestal 参数。
- 下一 shot 提高密度至 0.7 n_GW，继续阈值扫描。

---

# 原始材料

原始图片和语音记录归档于：
`raw/discharges/2026.05.29_EAST_60001/`

- `图片/IMG_6001.png` — I_p、n_e、P_aux 波形
- `图片/IMG_6002.png` — Dα 信号（H-mode 判定）
- `图片/IMG_6003.png` — 平衡位形图（LSN）
