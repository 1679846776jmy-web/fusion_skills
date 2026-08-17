# 装置参数引用说明 (Machine Parameters Reference)

本文件不重复装置参数表格——单一事实来源是 `../fusion-shared/core/machine-database.md`。
本文件说明"如何选择装置"与"如何核对参数"。

## 1. 引用规则

- 一切 R_0、a、A、κ、δ、B_t、I_p、脉冲长度、加热能力、壁材料，一律回查
  `../fusion-shared/core/machine-database.md`，并在放电计划中标注来源。
- 区分设计值 vs 当前运行值：ITER 的 15 MA / 500 MW / Q≥10 是设计目标；CFETR 为设计态。
- 装置升级会改变参数（NSTX→NSTX-U、DIII-D 换壁），引用前确认版本。

## 2. 如何选择装置 (selecting a machine)

按目标匹配装置能力（特点见 `machine-database.md`）：

| 目标 | 候选装置 |
|------|----------|
| 长脉冲稳态、ITER-like 位形 | EAST、KSTAR |
| 高 β_N、RWM/ELM 控制、诊断齐全 | DIII-D |
| 球形托卡马克、高 β | NSTX-U |
| 仿星器、稳态无破裂 | W7-X |
| D-T 运行、燃烧等离子体 | JET（D-T 能力）、ITER（设计） |
| 燃烧等离子体验证、Q≥10 | ITER |
| DEMO 前验证、氚增殖 | CFETR（设计） |

选择时核对：装置 I_p/B_t 上限、加热系统种类与额定功率、壁材料（全金属 vs 碳）、脉冲长度、
可用诊断（对破裂/约束/位形分析是否足够）。

## 3. 参数核对清单 (cross-check checklist)

- [ ] R_0、a、A 与 machine-database 一致？
- [ ] B_t、I_p 未超过装置上限？
- [ ] κ、δ 在装置位形能力范围内？
- [ ] 加热方案（NBI/ECRH/ICRH/LHCD）与装置实际具备的加热系统一致？
- [ ] 壁材料 / 位形（LSN/USN/DN）与装置实际一致？
- [ ] 脉冲长度目标不超过装置能力？
- [ ] 若用设计装置（ITER/CFETR），已标注为"设计值"而非实测值？
- [ ] 已标注参数来源（官方文档/文献版本）？
