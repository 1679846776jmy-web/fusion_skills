# 放电索引 (Shot Index)

Dataview 查询入口，自动汇总一个实验日/实验季的所有放电日志。

## Dataview 查询

```dataview
TABLE date, machine, purpose, Ip, Bt, configuration, density_target, anomaly
FROM "放电日志"
WHERE shot
SORT shot ASC
```

## shot 清单表（手动维护版）

| shot | date | machine | purpose | Ip (MA) | Bt (T) | configuration | anomaly |
|------|------|---------|---------|---------|--------|---------------|---------|
| 60001 | 2026-05-29 | EAST | L-H 转换阈值扫描 | 0.8 | 2.5 | LSN | false |
| 60002 | 2026-05-29 | EAST | 密度扫描 | 0.8 | 2.5 | LSN | false |
| 60003 | 2026-05-29 | EAST | 破裂缓解 (MGI) | 0.8 | 2.5 | DN | true |

## 使用

1. 将此文件放在 vault 的 `放电日志/` 目录下。
2. 确保所有放电日志包含 YAML frontmatter（`shot`, `date`, `machine`, `purpose`, `Ip`, `Bt`, `configuration`, `anomaly` 等字段）。
3. Obsidian 打开此文件即可看到交互式放电列表。

## 自定义

按实验需要调整查询字段。常见扩展：

- 按装置筛选：`WHERE machine = "EAST"`
- 按异常筛选：`WHERE anomaly = true`
- 按日期范围：`WHERE date >= date(2026-05-01)`
- 按位形筛选：`WHERE configuration = "LSN"`
