# 聚变领域科研 Skill 库构建 — 详细处理报告

> 任务：基于 `.claude\skills` 中的通用 `nature-*` 科研 skill 体系，按照《聚变领域科研Skill实施计划.md》，在 `E:\桌面\聚变数据分析skill\fusion_skills\` 构建聚变领域专属 skill 库。

---

## 一、任务理解

把成熟的通用 `nature-*` 科研 skill 体系改造成**聚变领域专属** skill 库。核心依据《聚变领域科研Skill实施计划.md》的顶层设计：

1. **不重写架构**，复用 nature-* 的「静态层（static）+ 动态层（manifest 路由）+ 按需加载」两层架构；
2. **聚变知识集中在 `fusion-shared`**，一处更新处处生效；
3. **新增「轴值」而非新增 skill**（在现有 skill 内加 paper_type/journal 轴值）；
4. **只有 3 个真正无对应物的 skill 才从零新建**；
5. 分 4 个阶段：共享层 → 改造 12 个 → 新建 3 个 → 集成校验。

最终确定 16 个 skill 的总盘子：`fusion-shared`（1）+ 改造（12）+ 新建（3）。

---

## 二、执行策略

1. 先摸清原架构：读 `nature-shared`、`nature-writing`、`nature-data` 的 SKILL.md / manifest.yaml / agents/openai.yaml / static/core 等，确认统一模式。
2. **亲手构建 `fusion-shared`**（地基，所有 skill 依赖它，聚变物理知识是核心价值，由主笔保证质量）。
3. 写集成校验脚本 `validate_fusion_skills.py` 备用。
4. **并行委托 7 个子代理**完成 12 个改造 + 3 个新建，每个子代理收到完整自包含指令（计划路径、fusion-shared 位置、源 skill 路径、架构规范、逐 skill 新增文件清单、质量红线）。
5. 统一收口：跑校验、修复校验脚本误报、功能实测、核对计划清单逐项落地。

---

## 三、第 1 层：`fusion-shared`（主笔编写，18 个文件）

全库单一事实来源，所有 fusion skill 通过相对路径 `../fusion-shared/...` 引用：

| 文件 | 内容要点 |
|------|----------|
| `SKILL.md` / `manifest.yaml` / `agents/openai.yaml` / `README.md` | 声明为「非独立工作流，仅供其他 skill 按需加载」的依赖包 |
| `core/terminology-ledger.md` | **353 条**双语术语 + 符号规范，分 11 类（约束模式/平衡磁面/剖面输运/MHD/加热电流驱动/诊断/边缘偏滤器/材料工程/装置几何/惯性约束/符号约定），末尾含「拼写红线」 |
| `core/physics-constants.md` | 基本常数、6 种聚变反应（D-T 17.58 MeV 等）、单位约定（eV/keV、m⁻³、MW/m²）、换算（β_N、n_GW）、红线 |
| `core/parameter-definitions.md` | β/β_N/β_p、q_95、τ_E、H98(y,2)、χ/D、R/L_T、n_GW、λ_q、f_ELM、ΔW_ELM 等标准参数定义式 + 单位 + 典型范围 |
| `core/data-formats.md` | G-EQDSK 逐字段、MDSplus tree/node、IMAS/IDS、HDF5/NetCDF、元数据管理红线（shot+time 双主键） |
| `core/machine-database.md` | EAST/DIII-D/NSTX-U/KSTAR/W7-X/JET/ITER/CFETR 参数表 + 10 个常用装置简表 + 引用红线 |
| `core/consistency-sweep.md` | 术语/单位/数值/图表对账、声明-证据矛盾、能量守恒闭合检查 |
| `journal-formats/`（7 个） | nuclear-fusion、ppcf、pop、fed、pst、nme、fst 各刊投稿格式规范 |
| `scripts/check_consistency.py` | 术语变体扫描脚本（实测可检出 H mode、ELM's、Te、q95、beta N 等变体） |

> 注：计划原列 6 种期刊，但 fusion-writing 的 journal 轴值多出 `fst`（Fusion Science and Technology），因此补了 `journal-formats/fst.md` 并在 manifest 登记，避免悬空引用。

---

## 四、第 2 层：12 个改造 skill（子代理，分 4 组并行）

每个改造 skill 流程统一：**复制源目录 → rebrand 身份（name/描述/交叉引用 nature-* → fusion-*）→ 改接 `../fusion-shared/`（清除 `../nature-shared/`）→ 注入计划指定的聚变 fragment/reference → 更新 manifest 轴值 → 自查无悬空路径**。

### Phase 2a（写作链）
- `fusion-writing`：paper_type 轴新增 `experimental`/`simulation`/`diagnostic`/`material`，section 轴新增 `method-experimental`，journal 轴新增 7 个聚变期刊；新增 5 个 fragment（实验/模拟/诊断/材料论文规范 + 实验方法段模板）。
- `fusion-polishing`：新增 `fusion-terminology-style.md`、`physics-notation.md`、`fusion-journal-style.md` 3 个 reference。
- `fusion-figure`：新增 `fusion-figure-types.md`、`fusion-python-tools.md` 2 个 reference + `fusion-python.md` 后端 fragment；脚本 `nature_figure_backend.py` → `fusion_figure_backend.py` 并同步配置标识。

### Phase 2b（文献链）
- `fusion-academic-search`：新增 `fusion-sources.md`（IAEA INIS/ITER/PPPL/NF 在线版/PRL）、`fusion-keyword-routing.md`（10 个子领域关键词路由）、`fusion-journal-tiers.md`（Tier1/2/3 分级）；MCP 服务器按设计原样保留通用检索后端。
- `fusion-literature-pipeline`：新增 `fusion-keyword-set.md`、`fusion-journal-weights.md`、`fusion-subfield-rules.md`。
- `fusion-reader`：新增 `fusion-paper-anatomy.md`、`fusion-parameter-extraction.md`，注入术语高亮 + 参数提取（I_p/B_t/n_e/T_e/q_95/β_N/τ_E）+ 装置关联。

### Phase 2c（审稿链）
- `fusion-reviewer`：新增 `fusion-domain-review-gates.md`（四类门控：等离子体物理/诊断/模拟/工程）、`fusion-journal-criteria.md`（7 刊审稿标准差异）。
- `fusion-response`：新增 `fusion-rebuttal-patterns.md`（四类门控的 before/after 回复模板 + 中文作者对齐）。
- `fusion-statistics`：新增 `shot-to-shot-variability.md`、`ensemble-averaging.md`、`diagnostic-uncertainty.md`、`profile-fit-errors.md` 4 个 reference。

### Phase 2d（数据链）
- `fusion-data`：新增 `imas-access.md`、`mdsplus-tree.md`、`eqdsk-metadata.md`、`fusion-fair.md`。
- `fusion-experiment-log`：完全改写为放电日志（shot 体系 + 机器参数 YAML frontmatter + 诊断配置），新增 `discharge-log.md`、`shot-index.md` 模板，改写 `anomaly-log.md`（VDE/逃逸电子/MGI/SPI）。
- `fusion-proposal`：新增 `doe-ofes-proposal.md`、`eurofusion-proposal.md`、`most-fusion-proposal.md`（科技部重点研发计划，中文）。

---

## 五、第 3 层：3 个全新 skill（子代理从零构建）

- `fusion-data-analysis`（19 文件）：平衡重建（EFIT/LIUQE、G-file）、剖面分析（多项式/tanh/Gaussian 拟合 + R/L_T 梯度）、输运分析（功率平衡 χ_eff/D_eff、TGLF/NEO）、MHD 稳定性（m/n、β_N 极限、ELM 分类）、边缘等离子体（pedestal/SOL）+ OMFIT；含 3 个纯标准库 Python 脚本（`read_eqdsk.py`/`fit_profile.py`/`power_balance.py`），子代理做了 smoke-test。
- `fusion-diagnostics`（17 文件）：Thomson 散射、ECE、CXRS、Bolometry、中子诊断、MSE、反射仪、朗缪尔探针 8 个 fragment + 标定/反演/不确定度 3 个共享 reference；物理公式与 `physics-constants.md` 对齐（DD 2.45 vs DT 14.06 MeV、反射仪截止密度等）。
- `fusion-machine-ops`（15 文件）：放电场景设计（L/H/advanced/hybrid）、运行空间映射（β_N vs n/n_GW、q_95 vs I_p）、破裂分析（VDE/逃逸电子/MGI/SPI）、限制边界（Greenwald/Troyon/Hugill）+ 2 个模板；指向 `machine-database.md` 而不重复其表格。

---

## 六、第 4 层：集成校验（收口）

编写 `E:\桌面\聚变数据分析skill\validate_fusion_skills.py`，对每个 skill 检查：SKILL.md/manifest 存在且 `name` 与目录名一致、无 `../nature-shared/` 残留、所有 `../fusion-shared/...` 引用可解析、manifest 中 always_load/axes/on_demand 路径全部存在。

**首轮跑出 5 个「错误」，逐条核查判定均为校验脚本正则误报**（manifest 注释里的通配符 `*.md`、合法 Markdown 链接 `[path](path)`、路由说明里的占位符 `<name>.md`），修正脚本正则（跳过注释/通配符/占位符、只提取 Markdown 链接 URL 部分）后重跑：

```
ERRORS: 0   WARNINGS: 0   VALIDATION PASSED
```

**最终确认数据**：
- 16 个 skill 目录、543 个文件
- 计划指定的 34 个新聚变 fragment/reference 逐一核对存在（missing=0）
- `name: nature-*` 残留 = 0
- 4 个 Python 脚本字节编译通过；`check_consistency.py` 功能实测正常（正确检出 5 处术语变体）

---

## 七、遗留事项（需知情，非缺陷）

1. **3 处样板句**（`fusion-data`/`fusion-figure`/`fusion-response` 的 SKILL.md）仍写着「This structure mirrors `fusion-citation`/`fusion-paper2ppt`」——这两个 skill **不在计划的 12 个改造清单里**，属继承自源 skill 的散文描述，非路径引用，不影响功能。
2. **期刊格式规范**是通用指导（文中已注明「以官网最新 Author Guidelines 为准」），实际投稿前需核对各刊当期要求。
3. **`fusion-academic-search` 的 MCP 服务器**按设计原样保留了 arxiv/pubmed/scopus 通用检索代码，聚变文献源以 reference 文档叠加，未改服务器逻辑。

---

## 八、需要确认 / 后续可做

- 是否要清理第 1 点那 3 处样板句里的 `fusion-citation`/`fusion-paper2ppt`，让全库 100% 无「指向不存在 skill」的文字；
- 是否要对某个 skill（如 `fusion-data-analysis` 的脚本或 `fusion-diagnostics` 的物理公式）做深度审校或补充真实装置数据；
- 是否需要同步一份 README 索引（16 个 skill 的目录导航 + 依赖关系图）。
