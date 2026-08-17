# `fusion-data-analysis` 技能

[English](README_EN.md)

`fusion-data-analysis` 对聚变等离子体数据做物理分析：平衡重建、剖面拟合、输运分析、MHD 稳定性与边缘等离子体，并含 OMFIT 集成层。术语、参数、常数、数据格式与装置参数一律引用共享 `fusion-shared` 知识库（按相对路径加载，不复制）。

## 适合用它做什么

- 解析 EFIT/LIUQE 平衡输出与 G-EQDSK 文件，计算 ψ_N、ρ_tor、q 剖面、磁剪切 s、通量坐标。
- 拟合 Te/Ti/ne/rotation 剖面（多项式 / tanh / Gaussian），计算梯度 R/L_T，做剖面对齐与插值。
- 做功率平衡（P_loss = P_ohm + P_aux − dW/dt − P_rad）与粒子平衡，推导有效输运系数 χ_eff / D_eff，与 TGLF/NEO 对比。
- 识别理想/电阻 MHD 模式（m/n），分析 no-wall / with-wall β_N 极限、RWM，做 ELM 分类。
- 识别 H-mode/L-mode，统计 ELM 频率/能量，提取 pedestal 参数与 SOL 参数。
- 用 OMFIT 工作流模板做模块链式调用与数据传递。

## 典型请求

- “读取这个 G-file，计算 q 剖面和磁剪切。”
- “对 Te/ne 剖面做 tanh 拟合并给出 R/L_T 梯度误差。”
- “做功率平衡，检查能量守恒是否闭合。”
- “识别这个放电的 ELM 类型并统计频率/能量损失。”

## 你需要提供

- 平衡文件（G-EQDSK）、带误差的剖面数据、shot/time、装置与位形。
- 待分析目标（平衡 / 剖面 / 输运 / MHD / 边缘）。
- 诊断与平衡版本、坐标声明（ρ_tor 还是 ρ_pol）。

## 产出

- 归一化磁通坐标、q 剖面、磁剪切、几何参数。
- 拟合剖面 + 梯度 R/L_T + 误差条。
- 功率平衡表、χ_eff / D_eff、闭合残差。
- m/n 模式识别、β_N 极限、ELM / pedestal 统计。

## 边界

- 不虚构物理量、诊断数据或平衡结果；单位与误差随数据走。
- 只做分析，不替代 `fusion-diagnostics`（原始信号→物理量）和 `fusion-machine-ops`（放电设计）。

## 运行和依赖

- Python 脚本为纯标准库，无需 numpy/MDSplus/OMFIT：`scripts/read_eqdsk.py`（G-EQDSK 解析）、`scripts/fit_profile.py`（拟合 + 梯度）、`scripts/power_balance.py`（功率平衡）。

## 相关技能

- `fusion-diagnostics`：把原始信号反演为物理量。
- `fusion-machine-ops`：装置参数与放电设计。
- `fusion-figure`：把分析结果画成投稿级图。
- `fusion-writing`：把分析结论写成手稿章节。
