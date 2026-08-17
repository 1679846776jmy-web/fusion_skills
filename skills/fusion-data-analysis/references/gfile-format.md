# G-EQDSK 逐行字段 (G-EQDSK File Format)

G-EQDSK（gfile）平衡文件逐行布局，展开 `../fusion-shared/core/data-formats.md` 第 1 节。单位
约定：长度 m、磁通 Wb/rad、压强 Pa、磁场 T、电流 A。解析脚本见 `../scripts/read_eqdsk.py`
（纯标准库）。

## 1. 布局总览 (Layout)

Free 与 Fixed 两种：Fixed 用固定列宽（如 `5e16.9` 每行 5 个数、`4i4` 每行 4 整数）；Free 用
空格分隔。解析器按 token 顺序读取即可兼容两者。

```
行/块          内容                        数量
─────────────────────────────────────────────────
1              标识串 ID (48 字符)          1 行 (6a8)
2              nw, nh                    2 整数（另 2 整数旧版占位）
3              rdim, zdim, rcentr, rleft, zmid   5 浮点
4              rmaxis, zmaxis, psimag, psibry, bcentr  5 浮点
5              ip (等离子体电流)           1 浮点（可能带 4 个占位）
6              fpol(nw)                    nw 浮点
7              pres(nw)                    nw 浮点
8              ffprim(nw)                  nw 浮点
9              pprime(nw)                  nw 浮点
10             psirz(nw, nh)               nw·nh 浮点
11             qpsi(nw)                    nw 浮点
12             nbbbs, limitr              2 整数
13             边界 (R,Z) 点列             2·nbbbs 浮点
14             限制器 (R,Z) 点列           2·limitr 浮点
```

## 2. 逐字段说明 (Field-by-field)

- **ID 串 (line 1)**：48 字符标识，常含 shot/time/机器名/平衡版本（如
  `g060000.03000` → shot 60000, time 3.000 s）。
- **nw, nh (line 2)**：R 向与 Z 向网格数（psirz 维度 nw×nh）。
- **rdim, zdim (line 3)**：R/Z 网格域尺寸（m），rdim 为 R 向半宽，zdim 为 Z 向半高。
- **rcentr (line 3)**：参考大半径 R_centr（m），真空场 B0 定义处。
- **rleft (line 3)**：网格左边界 R（m）。
- **zmid (line 3)**：网格中心 Z（m）。
- **rmaxis, zmaxis (line 4)**：磁轴 R/Z（m）。
- **psimag (line 4)**：磁轴极向磁通 ψ_axis（Wb/rad）。
- **psibry (line 4)**：边界（LCFS）极向磁通 ψ_bry（Wb/rad）。
- **bcentr (line 4)**：rcentr 处真空环向场 B0（T）。
- **ip (line 5)**：等离子体电流（A；展示常换算 MA）。
- **fpol(nw)**：F(ψ)=R·B_φ，沿 ψ 网格（T·m）。
- **pres(nw)**：压强 p(ψ)（Pa）。
- **ffprim(nw)**：F·dF/dψ。
- **pprime(nw)**：dp/dψ（Pa/(Wb/rad)）。
- **psirz(nw, nh)**：极向磁通 ψ 二维网格，列主序（nw 变最快，即固定 Z 沿 R 变化）。
- **qpsi(nw)**：安全因子 q(ψ)，沿 ψ 网格（轴上→边界）。
- **nbbbs, limitr (line 12)**：边界点数、限制器点数。
- **边界 (R,Z)**：LCFS 轮廓，nbbbs 对 (R,Z)。
- **限制器 (R,Z)**：限制器轮廓，limitr 对 (R,Z)。

## 3. 读取顺序注意

- psirz 为列主序：先读 j=0..nh-1（Z 方向）外层，内层 i=0..nw-1（R 方向），共 nw·nh 个。
- 数组 fpol/pres/ffprim/pprime/qpsi 都是 nw 个，沿 ψ 从轴到边界（索引 0 = 轴，nw-1 = 边界）。
- ip 之后某些文件在第 5 行带 4 个占位浮点（旧版），解析时只取第一个作为 ip，忽略其余。

## 4. 派生量 (Derived quantities)

读取后需自行计算（`../fusion-shared/core/data-formats.md` §1.3）：

- ψ_N = (ψ − psimag)/(psibry − psimag)。
- ρ_tor = sqrt(Φ/Φ_edge)，Φ(ψ) = ∫ q dψ（梯形积分 qpsi）。
- 磁剪切 s = (r/q)(dq/dr)；q_95 = qpsi 在 ψ_N=0.95 插值；q_0 = qpsi[0]。
- 边界几何近似：R_out = max R、R_in = min R、Z_top/Z_bot = max/min Z →
  a ≈ (R_out − R_in)/2、R_geo ≈ (R_out + R_in)/2、κ ≈ (Z_top − Z_bot)/(2a)（近似，正式值需
  等值线追踪）。

## 5. Python 解析要点

- 纯标准库解析见 `../scripts/read_eqdsk.py`；也可用 `omfit_eqdsk` 的 `OMFITgeqdsk`（
  `../fusion-shared/core/data-formats.md` §1.4）。
- 逐行读取的固定列宽假设可能因装置而异，用 token 流读取更稳（
  `read_eqdsk.py` 内部按 token 读取，兼容 Free/Fixed）。
- 务必核对 ID 串与 shot/time，勿读错文件（stance §4 双主键）。
