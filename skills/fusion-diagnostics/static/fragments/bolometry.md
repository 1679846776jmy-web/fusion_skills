# 辐射热测量 (Bolometry)

## 物理原理 (Physical principle)

箔测辐射热计 (foil bolometer) 吸收沿视线的辐射功率，输出与弦积分亮度 `B(p) = ∫ ε(ℓ) dℓ` 成正比的信号。在**轴对称假设**下，由多弦弦积分经 **Abel 反演**恢复局域辐射率 ε(r)；对 ε(r) 全体积积分得总辐射功率 `P_rad,tot`。轫致辐射功率 `∝ Z_eff n_e² √T_e`，可用于 Z_eff 估计。

## 测量量 (What it measures)

- 辐射功率剖面 ε(r) / `P_rad(r)`、总辐射功率 `P_rad,tot`。
- 辐射峰化（MARFE、脱靶偏滤器）、Z_eff（配合轫致辐射/光谱）。

## 关键分析步骤 (Key analysis steps)

1. **弦几何/LOS**：每条 bolometer 弦的 (R,Z) 路径与撞击参数 p 标定。
2. **通道标定**：电气（加热脉冲）或绝对（已知源/黑体，或与 SXR/光谱交叉标定）。
3. **弦积分 → 辐射率**：Abel 反演（解析/onion-peeling 矩阵/正则化）得到 ε(r)。
4. **全空间积分**：`P_rad,tot = ∫ ε(r) 2π r dr × 2π R`（环向对称）或 2-D 层析（非轴对称）。
5. **Z_eff 估计**：由轫致辐射分量 `∝ Z_eff n_e² √T_e` 或 `P_rad` 定标关系反推。

## 反演/拟合方法 (Inversion / fit method)

- **Abel 反演**：`ε(r) = −(1/π) ∫_r^a [dB/dp] dp / √(p² − r²)`（解析）或矩阵 onion-peeling。
- **正则化**：噪声放大问题用 Tikhonov/最大熵正则化（声明参数）。
- **层析 (tomography)**：非轴对称/2-D 重建（ELM、RMP、偏滤器）用 2-D 层析。
- 细节见 `references/inversion-methods.md`。

## 标定方法 (Calibration)

- **电气标定**：对每个 bolometer 加热脉冲标定响应（相对/绝对尺度）。
- **绝对标定**：已知辐射源/黑体，或与 SXR、可见/紫外光谱线辐射交叉标定。
- 箔响应时间（热时间常数）标定，校正慢响应。

## 不确定度来源 (Uncertainty sources)

- 标定常数误差、噪声（高辐射低信号时显著）。
- Abel 反演噪声放大（尤其近轴心）。
- LOS 几何误差、轴对称假设破坏（3-D 结构、RMP、ELM 丝状）。
- bolometer 与 SXR 能段差异（宽谱 vs 受限能段）混用。

## 常见陷阱 (Common pitfalls)

- 朴素 Abel 反演在轴心产生负 ε 或振荡（需正则化）。
- 非轴对称结构（ELM、RMP、偏滤器不对称）强行轴对称反演。
- 混淆 bolometer（总辐射宽谱）与 SXR（受限能段）。
- 忘记箔热时间常数校正，快变辐射（ELM）失真。
- Z_eff 估计时未扣除线辐射/未声明所用定标关系。

## 输出量 (Output quantities)

- ε(r) / `P_rad(r)` 剖面（带误差条）、`P_rad,tot`、`Z_eff`、峰化因子。
- 标定版本、反演方法/正则化、(shot, time)。
