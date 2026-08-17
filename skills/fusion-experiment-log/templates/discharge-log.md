# 放电日志模板 (Discharge Log Template)

复制本模板到 vault 的 `放电日志/{装置}/` 目录，按实际放电填写。符号与单位以 `../fusion-shared/core/parameter-definitions.md` 为准，术语以 `../fusion-shared/core/terminology-ledger.md` 为准。

## YAML frontmatter

```yaml
---
shot: 60001               # 装置分配的放电号（主键之一，勿自编）
date: 2026-05-29          # 放电日期 YYYY-MM-DD
machine: EAST             # 装置名（见 machine-database.md）
purpose: L-H 转换阈值扫描  # 实验目的
Ip: 0.8                   # 等离子体电流 (MA)
Bt: 2.5                   # 环向磁场 (T)
kappa: 1.7                # 拉长比 κ
delta: 0.5                # 三角变形 δ
heating:                  # 辅助加热功率 (MW)
  NBI: 2.0
  ECRH: 1.0
  ICRH: 0.0
  LHCD: 1.5
  P_total: 4.5            # P_aux 合计
density_target: 4.0       # 密度目标 n_e (10^19 m^-3)
n_GW_fraction: 0.6        # 相对 Greenwald 密度份额 n/n_GW（可选）
configuration: LSN        # 边缘位形：LSN / USN / DN / SN
q95: 4.2                  # q_95（可选，平衡给出后回填）
beta_N: 1.5               # β_N（可选，平衡给出后回填）
diagnostics:              # 本次放电启用的诊断（详见诊断配置记录）
  - name: TS
    calibration: 绝对标定
    sampling_rate: 50 Hz
  - name: ECE
    calibration: 相对标定
    sampling_rate: 20 kHz
anomaly: false            # 是否出现破裂/异常
anomaly_ref:              # 异常记录文件引用（有异常时填写）
tags: [EAST, L-H转换, LSN, 密度扫描]
---
```

## 正文结构

```markdown
# 实验目的

[本次放电要验证/扫描的物理目标，如：L-H 转换功率阈值随密度变化]

# 放电过程

1. 击穿与电流爬升：[击穿方式、爬升率、是否平稳]
2. 电流平顶：[平顶 I_p、B_t、密度、加热功率时序]
3. 位形与 X 点：[LSN/USN/DN、打击点位置]
4. 加热投入：[NBI/ECRH/ICRH/LHCD 投入时刻与功率]
5. 放电终止：[正常斜坡下降 / 破裂]

# 诊断记录

[本次放电启用的诊断、标定状态、采样率、数据质量；缺失/异常诊断单独列出]

# 异常

[无，或记录 VDE / runaway electron / MGI / SPI / 杂质事件 / 锁模等，并指向异常记录]

# 结果要点

- [关键观测量：是否进入 H-mode、ELM 频率、储能 W_MHD、β_N、q_95]
- [与目标/预期对比]
- [待后续分析项]

# 下一步

- [后续 shot 建议、平衡重建、剖面分析项]

# 原始材料

原始图片、语音记录归档于：
`raw/discharges/2026.05.29_EAST_60001/`

- `图片/IMG_6001.png` — 等离子体电流与密度波形
- `图片/IMG_6002.png` — Dα 信号（H-mode 判断）
```

## 使用说明

- `shot`、`date`、`machine` 为必填主键；缺 shot 号时向用户确认，不猜测。
- 机器参数为目标值/控制台设定值；实测值在平衡重建后回填并注明来源。
- `configuration` 只填 LSN / USN / DN / SN 之一（terminology-ledger.md 第 2 节）。
- 出现破裂或异常时，把 `anomaly` 置 true 并填写 `anomaly_ref` 指向 `异常记录.md`。
