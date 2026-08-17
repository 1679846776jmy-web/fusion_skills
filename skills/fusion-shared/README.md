# `fusion-shared` 共享知识库

[English](README_EN.md)

`fusion-shared` 是聚变领域科研 skill 库的共享参考知识库，也是全库的**单一事实来源**。它不是独立工作流，其他 `fusion-*` skill 按需加载其中某个具体文件。

## 包含什么

- `core/terminology-ledger.md` — 353 条聚变术语双语对照 + 符号规范。
- `core/physics-constants.md` — 物理常数、聚变反应能量、单位约定与换算。
- `core/parameter-definitions.md` — 标准等离子体参数定义（β_N、q_95、τ_E、n_GW、λ_q 等）。
- `core/data-formats.md` — eqdsk/G-file、MDSplus、IMAS/IDS、HDF5/NetCDF 字段规范。
- `core/machine-database.md` — 主要装置参数库（EAST、DIII-D、NSTX-U、KSTAR、W7-X、JET、ITER、CFETR）。
- `core/consistency-sweep.md` — 论文一致性检查（术语/单位/数值/图表对账）。
- `journal-formats/` — 7 种聚变期刊投稿格式（NF/PPCF/PoP/FED/PST/NME/FST）。
- `scripts/check_consistency.py` — 术语变体扫描脚本（可独立运行）。

## 使用方式

- 只加载被请求的确切文件，不要预加载整个包。
- 把 `core/` 和 `journal-formats/` 当作共享定义，而非独立工作流。
- 术语、符号、单位、参数定义、装置参数，全部以本库为准。

## 引用规则

- 其他 skill 通过相对路径 `../fusion-shared/core/...` 或 `../fusion-shared/journal-formats/...` 加载本库文件。
- 不要在每个 skill 里复制本库内容，避免漂移。
