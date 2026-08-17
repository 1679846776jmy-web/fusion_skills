# 聚变子领域分类规则 (Fusion Subfield Classification Rules)

用于 `fusion-literature-pipeline` 归档阶段的论文打标签与过滤。根据标题/摘要中的
术语信号把候选论文映射到子领域，术语以
`../../fusion-shared/core/terminology-ledger.md` 为准。

## 分类信号表（按优先级）

分类时按下表扫描标题+摘要；命中"强信号"即可判类，命中多个"弱信号"再综合判断。

| 子领域 | 强信号（命中即判类） | 弱信号（需组合） |
|--------|----------------------|------------------|
| 托卡马克 | tokamak, q_95, pedestal, H-mode, L-H transition, sawtooth, internal transport barrier | confinement, β_N, bootstrap current |
| 仿星器 | stellarator, W7-X, LHD, island divertor, optimized stellarator | neoclassical transport, steady state |
| 惯性约束 | inertial confinement fusion, implosion, hohlraum, hot spot, NIF, ignition | areal density, Rayleigh-Taylor instability |
| 等离子体材料相互作用 | plasma-facing component/material, sputtering, erosion, redeposition, tungsten divertor, retention | first wall, heat flux, beryllium |
| 加热与电流驱动 | ECRH, ECCD, ICRH, LHCD, neutral beam injection, current drive efficiency, fast ion | gyrotron, bootstrap fraction |
| MHD 稳定性 | tearing mode, neoclassical tearing mode, resistive wall mode, magnetic island, disruption, runaway electron, ELM | kink mode, beta limit, mode locking |
| 偏滤器物理 | divertor, scrape-off layer, detachment, radiative divertor, heat flux width, power decay length | separatrix, strike point, impurity seeding |
| 诊断开发 | Thomson scattering, ECE, CXRS, motional Stark effect, bolometry, neutron diagnostics, reflectometry, calibration | line-of-sight, signal-to-noise ratio, Abel inversion |
| 聚变材料 | RAFM, Eurofer, ODS, neutron irradiation, dpa, swelling, helium embrittlement | displacement per atom, ferritic martensitic |
| 氚增殖 | breeding blanket, tritium breeding ratio, tritium retention, tritium permeation | neutron multiplication, tritium cycle |

## 判定流程

1. **提取文本**：取标题 + 摘要（+ 关键词字段，若有）。
2. **强信号命中**：命中任一子领域的强信号 → 判为该子领域（单标签）。
3. **多强信号命中**：论文可能跨子领域（如"偏滤器钨靶板溅射"同时命中偏滤器物理与材料相互作用）→ 给多标签，主标签取摘要中反复出现/核心结论所在子领域。
4. **仅弱信号命中**：收集全部弱信号，命中 ≥2 个同子领域弱信号才判类；否则标 `unclassified`（待人工）。
5. **均未命中**：标 `unclassified`，不强行归类。

## 组合与消歧

- **装置名消歧**：EAST/DIII-D/KSTAR/JET 多为托卡马克；W7-X/LHD 为仿星器；NSTX-U/MAST-U 为球形托卡马克（属托卡马克大类，可加 `ST` 次级标签）；NIF/LMJ 为惯性约束。
- **跨子领域常见组合**：
  - 偏滤器 + 材料相互作用（钨偏滤器、溅射、热通量）→ 双标签 `divertor` + `pmi`。
  - MHD + 加热（ECCD/NTM 控制、ELM 控制）→ 双标签 `mhd` + `heating`。
  - 诊断 + 托卡马克（装置上的诊断开发）→ 主标签按论文重心（是"测什么"还是"怎么测"）取诊断或装置物理。
- **不强行分类**：综述覆盖多子领域时，标签取 `review` + 主要覆盖子领域，而非全部。

## 归档标签约定

归档时写入 note 的 YAML frontmatter（见 `references/note-template.md`）：

```yaml
subfield: [tokamak]          # 主标签，取上表子领域英文键
subfield_secondary: [divertor]  # 可选，次级标签
confidence: high|medium|low  # 分类置信度
```

子领域英文键：`tokamak` / `stellarator` / `icf` / `pmi` / `heating` / `mhd` /
`divertor` / `diagnostics` / `materials` / `tritium-breeding`。

## 使用红线

- 分类只依据论文自身的标题/摘要文本，不凭期刊名或作者机构推断子领域。
- `unclassified` 是合法状态，不要为了"每篇都有标签"而硬分。
- 术语信号必须用规范写法匹配（H-mode、ELM、SOL、q_95 等），避免 `H mode`、`q95` 等变体漏检。
