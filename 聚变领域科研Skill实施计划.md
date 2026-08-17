# 聚变领域科研 Skill 体系 — 实施计划

> 基于通用 nature-* skill 架构，构建聚变领域专业化科研工作工具链

---

## 1. 整体思路

现有 nature-* 体系的架构非常成熟——**两层架构（静态/动态）+ manifest 路由 + 按需加载**。我们要做的不是重写架构，而是：

1. **注入聚变领域知识**到每个 skill 的 fragments 和 references 中
2. **新增聚变特有的轴值**（paper_type、journal 等）
3. **从零构建 3 个聚变专属 skill**（通用 skill 没有对应的）
4. **建立 fusion-shared 共享层**统一管理聚变领域知识

---

## 2. 第 1 层：fusion-shared（共享知识库）

所有其他 skill 的依赖基础，类似 nature-shared 但内容全部聚变化：

| 文件 | 内容 |
|------|------|
| `core/terminology-ledger.md` | 聚变术语双语对照表（H-mode/高约束模、ELM/边缘局域模、SOL/刮削层、pedestal/台基等 200+ 条目） |
| `core/physics-constants.md` | 聚变物理常数（电子质量、质子质量、玻尔兹曼常数、真空磁导率等）和单位约定（eV、Tesla、m^-3、MW/m^2） |
| `core/parameter-definitions.md` | 标准等离子体参数定义（β_N、q_95、τ_E、nτ、T_i、Q_DD、Q_DT、Greenwald 密度极限等） |
| `journal-formats/nuclear-fusion.md` | Nuclear Fusion (IAEA) 投稿格式、引用风格、图表要求 |
| `journal-formats/ppcf.md` | Plasma Physics and Controlled Fusion (IOP) 格式规范 |
| `journal-formats/pop.md` | Physics of Plasmas (AIP) 格式规范 |
| `journal-formats/fed.md` | Fusion Engineering and Design (Elsevier) 格式规范 |
| `journal-formats/pst.md` | Plasma Science and Technology 格式规范 |
| `journal-formats/nme.md` | Nuclear Materials and Energy 格式规范 |
| `core/data-formats.md` | 聚变数据格式规范：eqdsk/G-file、MDSplus、IDS/IMAS、HDF5/NetCDF 约定 |
| `core/machine-database.md` | 主要聚变装置参数库（EAST、DIII-D、NSTX、KSTAR、W7-X、JET、ITER、CFETR） |
| `core/consistency-sweep.md` | 聚变论文一致性检查（参数单位统一、符号约定一致、术语缩写首次定义等） |

---

## 3. 第 2 层：改造的 12 个通用 skill

每个 skill 保持原有架构不变，核心改动是**注入聚变领域的 fragments 和 references**。

### 3.1 fusion-writing（← nature-writing）

**新增轴值：**

- `paper_type`：增加 `experimental`（实验研究）、`simulation`（模拟研究）、`diagnostic`（诊断开发）、`material`（聚变材料研究）
- `journal`：增加 `nuclear-fusion`、`ppcf`、`pop`、`fed`、`pst`、`nme`、`fst`

**新增 fragments：**

| 文件 | 内容 |
|------|------|
| `static/fragments/paper_type/experimental.md` | 实验论文写作规范：装置描述段（机器参数、位形、加热方案）、放电选取逻辑、可重复性论述 |
| `static/fragments/paper_type/simulation.md` | 模拟论文写作规范：模型方程、数值方法、网格/收敛性、基准验证 |
| `static/fragments/paper_type/diagnostic.md` | 诊断论文写作规范：系统设计、标定方法、分辨率/视场、典型结果 |
| `static/fragments/section/method-experimental.md` | 聚变实验方法段写作模板（装置→诊断→放电选取→分析方法） |

### 3.2 fusion-polishing（← nature-polishing）

**新增 references：**

| 文件 | 内容 |
|------|------|
| `references/fusion-terminology-style.md` | 聚变术语风格指南（H-mode vs H mode、ELM vs ELMs、q-profile vs q profile、β_N 写法、T_e vs Te 等） |
| `references/physics-notation.md` | 物理符号规范（矢量、张量、上下标约定、希腊字母用法） |
| `references/fusion-journal-style.md` | 各聚变期刊语言风格差异 |

### 3.3 fusion-figure（← nature-figure）

**新增 fragments/references：**

| 文件 | 内容 |
|------|------|
| `references/fusion-figure-types.md` | 聚变特有图表类型指南：磁面图、径向剖面图、时间演化图、稳定性图、H-mode 转换图、偏滤器排热图、中子产额图 |
| `references/fusion-python-tools.md` | 聚变 Python 绘图工具：eqdsk 读取、omfit_eqdsk、freegs、matplotlib 等离子体物理专用绘图函数 |
| `static/fragments/backend/fusion-python.md` | 聚变专用 Python 绘图快速入门 |

### 3.4 fusion-academic-search（← nature-academic-search）

**新增内容：**

- 聚变特有文献源：IAEA INIS 数据库、ITER Publications 数据库、PPPL Publications、NF 网站提前在线版、Nuclear Fusion期刊，Plasma Physics and Controlled Fusion期刊，Plasma Science and Technology期刊，Physical Review Letters期刊
- 聚变关键词路由表：按子领域（托卡马克、仿星器、惯性约束、等离子体材料相互作用、加热与电流驱动、MHD 稳定性、偏滤器物理、诊断开发、聚变材料、氚增殖）分配检索关键词
- 聚变期刊分级：Tier 1（NF、PPCF、PoP）、Tier 2（FED、PST、NME、FST）、Tier 3（其他）

### 3.5 fusion-reviewer（← nature-reviewer）

**新增 references：**

| 文件 | 内容 |
|------|------|
| `references/fusion-domain-review-gates.md` | 聚变领域审稿门控：等离子体物理门控（平衡一致性、能量守恒、边界条件）、诊断门控（标定溯源性、分辨率、系统误差）、模拟门控（网格收敛性、模型适用性、基准验证）、工程门控（设计余量、安全裕度、可制造性） |
| `references/fusion-journal-criteria.md` | 各聚变期刊的审稿标准和偏好 |

### 3.6 fusion-response（← nature-response）

注入聚变领域审稿回复模板和术语，与 fusion-reviewer 的门控体系呼应。

### 3.7 fusion-statistics（← nature-statistics）

**新增内容：**

- 放电间重复性（shot-to-shot variability）分析方法
- 系综平均方法
- 诊断测量不确定度传播
- 剖面拟合误差估计

### 3.8 fusion-data（← nature-data）

**新增内容：**

- IMAS 数据访问规范
- MDSplus tree 结构说明
- eqdsk 元数据管理
- 聚变数据 FAIR 原则

### 3.9 fusion-experiment-log（← nature-experiment-log）

改造为放电日志：

- shot number 体系
- 机器参数 YAML frontmatter（Ip/Bt/配置/加热功率/密度目标）
- 诊断配置记录

### 3.10 fusion-lit-pipeline（← nature-literature-pipeline）

**新增内容：**

- 聚变关键词集
- 聚变期刊评分权重
- 按子领域分类规则

### 3.11 fusion-reader（← nature-reader）

注入聚变论文阅读辅助：术语高亮、参数提取、装置关联。

### 3.12 fusion-proposal（← nature-proposal-writer）

**新增内容：**

- DOE OFES 申报书结构和评审要点
- EUROfusion 申报书结构
- MOST 聚变专项申报书结构

---

## 4. 第 3 层：3 个全新聚变专属 skill

这些在 nature-* 体系中没有对应物，需要从零构建。

### 4.1 fusion-data-analysis（聚变数据分析）

**覆盖范围：**

| 模块 | 内容 |
|------|------|
| 平衡重建 | EFIT/LIUQE 输出解析、G-file 读取、磁面几何计算（r/a、q-profile、磁剪切 s、通量坐标） |
| 剖面分析 | Te/Ti/ne/rotation/v_T 剖面拟合（多项式/tanh/Gaussian）、梯度计算（R/L_T）、剖面对齐与插值 |
| 输运分析 | 功率平衡（P_loss = P_ohm + P_aux - dW/dt - P_rad）、粒子平衡、有效输运系数（χ_eff、D_eff）、TGLF/NEO 对比 |
| MHD 稳定性 | 理想/电阻 MHD 模式识别（m/n 模式数）、no-wall/with-wall β_N 极限、RWM 分析、ELM 分类 |
| 边缘等离子体 | H-mode/L-mode 识别、ELM 频率/能量统计、pedestal 参数提取、SOL 参数 |
| OMFIT 集成 | OMFAT 工作流模板、模块链式调用、数据传递规范 |

**目录结构：**

```
fusion-data-analysis/
├── SKILL.md
├── manifest.yaml (axis: analysis_type)
├── static/core/
│   ├── stance.md (数据分析立场和红线)
│   └── workflow.md (通用分析工作流)
├── static/fragments/
│   ├── equilibrium.md
│   ├── profile.md
│   ├── transport.md
│   ├── mhd-stability.md
│   └── edge-plasma.md
├── references/
│   ├── efit-output-spec.md
│   ├── gfile-format.md
│   ├── power-balance-formula.md
│   ├── tglf-neo-comparison.md
│   └── omfit-workflow-templates.md
└── scripts/
    ├── read_eqdsk.py
    ├── fit_profile.py
    └── power_balance.py
```

### 4.2 fusion-diagnostics（聚变诊断分析）

**覆盖范围：**

| 诊断 | 分析内容 |
|------|---------|
| Thomson 散射 | 波长校准、温度/密度反演、误差传播、空间对齐 |
| ECE 辐射测量 | 辐射温度校准、光厚/光学薄判定、Te 剖面提取、modes 分析 |
| CXRS | 电荷交换光谱拟合、离子温度/旋转速度/杂质密度提取、被动分量扣除 |
| Bolometry | 辐射功率反演（Abel inversion）、辐射剖面重建、Z_eff 估计 |
| 中子诊断 | 中子产额校准、DD/DT 中子甄别、快离子损失分析 |
| MSE | Motional Stark Effect 偏振分析、电场剖面重建、约束态修正 |
| 反射仪 | 密度剖面反演、等离子体位置追踪、湍流谱分析 |
| 朗缪尔探针 | I-V 特性拟合、Te/ne 提取、SOL/偏滤器参数 |

**结构：** 每种诊断一个 fragment，共享标定/反演/不确定度通用模块。

### 4.3 fusion-machine-ops（装置运营与放电设计）

**覆盖范围：**

- 装置参数数据库（EAST/DIII-D/NSTX/KSTAR/W7-X/JET/ITER/CFETR）
- 放电场景设计模板（L-mode、H-mode、advanced scenario、hybrid scenario）
- 运行空间映射（β_N vs n/n_GW、q_95 vs Ip、P_aux vs n_e）
- 破裂分析与缓解（VDE、runaway electrons、massive gas injection）
- 装置限制与安全边界（Greenwald 极限、Troyon 极限、Hugill 图）

---

## 5. 体系架构总览

```
fusion-shared (共享知识库)
├── core/ (术语、常数、参数定义、数据格式、装置库)
└── journal-formats/ (6+ 聚变期刊格式规范)
     │
     ├── 改造的 12 个通用 skill
     │   ├── fusion-writing ← nature-writing
     │   ├── fusion-polishing ← nature-polishing
     │   ├── fusion-figure ← nature-figure
     │   ├── fusion-academic-search ← nature-academic-search
     │   ├── fusion-reviewer ← nature-reviewer
     │   ├── fusion-response ← nature-response
     │   ├── fusion-statistics ← nature-statistics
     │   ├── fusion-data ← nature-data
     │   ├── fusion-experiment-log ← nature-experiment-log
     │   ├── fusion-lit-pipeline ← nature-literature-pipeline
     │   ├── fusion-reader ← nature-reader
     │   └── fusion-proposal ← nature-proposal-writer
     │
     └── 3 个全新聚变专属 skill
         ├── fusion-data-analysis (平衡/剖面/输运/MHD/边缘分析)
         ├── fusion-diagnostics (8种主要诊断分析模板)
         └── fusion-machine-ops (装置参数/放电设计/破裂分析)
```

---

## 6. 实施路线

| 阶段 | 内容 | 产出 |
|------|------|------|
| **Phase 1** | 构建 fusion-shared 共享层 | 术语表、期刊格式、物理常数、数据格式规范、装置参数库 |
| **Phase 2a** | 改造核心写作链：writing → polishing → figure | 3 个 skill 的聚变 fragments 和 references |
| **Phase 2b** | 改造文献链：academic-search → lit-pipeline → reader | 3 个 skill 的聚变知识注入 |
| **Phase 2c** | 改造审稿链：reviewer → response → statistics | 3 个 skill 的聚变审稿门控 |
| **Phase 2d** | 改造数据链：data → experiment-log → proposal | 3 个 skill 的聚变数据规范 |
| **Phase 3a** | 构建 fusion-data-analysis | 平衡/剖面/输运/MHD 分析全链路 |
| **Phase 3b** | 构建 fusion-diagnostics | 8 种主要诊断的分析模板 |
| **Phase 3c** | 构建 fusion-machine-ops | 装置参数库 + 放电设计 + 破裂分析 |
| **Phase 4** | 集成测试与优化 | 跨 skill 联动测试（检索→阅读→分析→写作→绘图→审稿全流程） |

---

## 7. 关键设计决策

1. **保留 nature-* 架构模式**：不发明新架构，降低维护成本，便于后续与上游同步
2. **聚变知识集中在 fusion-shared**：避免重复，一处更新处处生效
3. **新增"轴"而非新增 skill**：在现有 skill 内增加 paper_type/journal 轴值，比新建 skill 更轻量
4. **3 个全新 skill 才新建**：数据分析、诊断分析、装置运营在通用体系中完全没有对应物，必须从零构建
5. **scripts 可复用**：eqdsk 读取、剖面拟合等 Python 脚本在多个 skill 间共享
