# 聚变专用 Python 绘图快速入门 (Fusion Python Quick Start)

本片段是 `python.md` 的聚变补充，不替代通用快速入门。通用 rcParams/导出 helper 见 `python.md`；深度参考见 `references/fusion-python-tools.md`。

## 1. 环境准备

```python
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# 聚变论文通用：Arial/无衬线，矢量导出，文本可编辑
mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.default": "regular",       # 希腊字母/下标用 Unicode，避免 mathtext 小字
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
})
```

## 2. 读取平衡并画磁面 (eqdsk → flux surfaces)

```python
from omfit_classes.omfit_eqdsk import OMFITgeqdsk
eq = OMFITgeqdsk("g123456.01000")
R, Z = np.meshgrid(eq["R"], eq["Z"], indexing="ij")  # 按 eqdsk 网格
psi = eq["PSIRZ"]
psi_n = (psi - psi.min()) / (psi.max() - psi.min())   # 简化归一化示意；严格用 ψ_N 定义

fig, ax = plt.subplots()
cs = ax.contour(R, Z, psi_n, levels=np.linspace(0.1, 0.9, 9), colors="0.35", linewidths=0.7)
ax.contour(R, Z, psi_n, levels=[1.0], colors="k", linewidths=1.2)  # LCFS
ax.set_aspect("equal")
ax.set_xlabel(r"$R$ (m)"); ax.set_ylabel(r"$Z$ (m)")
```

> 归一化用 `ψ_N = (ψ−ψ_axis)/(ψ_LCFS−ψ_axis)`；`ρ_tor = sqrt(ψ_N)`。画图前核对 axis/LCFS 的取值，勿直接用 `min/max` 替代磁轴/分界面值。

## 3. 径向剖面图 (Radial profiles)

```python
rho, Te, Te_err, ne = np.loadtxt("profile.dat", unpack=True)  # 列: rho | T_e | err | n_e
fig, (a0, a1) = plt.subplots(2, 1, sharex=True)
a0.errorbar(rho, Te, yerr=Te_err, fmt="o", ms=3, color="tab:red", label=r"$T_e$")
a0.set_ylabel(r"$T_e$ (keV)")
a1.plot(rho, ne, "o", ms=3, color="tab:blue", label=r"$n_e$")
a1.set_ylabel(r"$n_e$ ($10^{19}$ m$^{-3}$)")
a1.set_xlabel(r"$\rho_{\mathrm{tor}}$")
```

- 剖面单位全文统一（keV / `10^19 m^-3` 或 `m^-3`）；误差棒标注不确定度来源。

## 4. 时间演化图 (Time traces)

```python
fig, axs = plt.subplots(5, 1, sharex=True, figsize=(6.5, 7))
for ax, (t, y, ylab) in zip(axs, traces):
    ax.plot(t, y, lw=0.8)
    ax.set_ylabel(ylab)
axs[0].axvline(t_lh, color="0.5", ls="--", lw=0.8)  # 标 L-H 转换
axs[-1].set_xlabel("Time (s)")
```

- 标关键事件（L-H 转换、ELM、破裂、充气）；ELM 尖峰高频时加 inset 放大窗口。

## 5. 运行空间图 (Operational space)

```python
ax.scatter(beta_N, l_i, c="tab:blue", s=18)
ax.axhline(beta_N_limit, ls="--", color="tab:red", label=r"Troyon $\beta_{N,\mathrm{max}}$")
ax.set_xlabel(r"$l_i$"); ax.set_ylabel(r"$\beta_N$")
```

- 极限线给来源（代码 + 版本）；不同装置数据不可混画（`β_N` 口径须一致）。

## 6. 交付前

- `fig.savefig("fig.svg")` / `fig.savefig("fig.pdf")` 保留矢量；导出前设 `mpl.rcParams["svg.fonttype"] = "none"`。
- 跑 `scripts/validate_figure.py`（源码静态 QA）与 `scripts/audit_pdf_text.py`（PDF 字号 ≥5 pt）。
- 逐面板目检：单位、下标、误差棒、标签碰撞、面板标签（a/b/c）。
- 元数据（shot、time、`I_p`、`B_t`、`n_e`、诊断、代码版本）随图注自包含。
