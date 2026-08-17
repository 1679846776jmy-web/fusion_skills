# `fusion-experiment-log` 技能

[English](README_EN.md)

`fusion-experiment-log` 用于把放电实验的图片、语音、文字和零散观察整理成可追溯的结构化放电日志，并写入 Obsidian 或普通 Markdown 工作流。以 shot 号体系为主键，机器参数写入 YAML frontmatter，诊断配置单独记录。

## 使用方式

- 在当前会话直接上传图片、音频、语音转录或文字（波形截图、控制台截图、值班记录等）。
- 提供本地文件或文件夹路径，由 agent 读取并整理。
- 可选使用 `feishu-cli-integration` 从飞书群获取消息和附件。
- 输出可以保存到普通本地文件夹，也可以写入 Obsidian vault；未指定目录时，先返回可保存的 Markdown。

## 适合用它做什么

- 将一次放电整理成带 YAML frontmatter 的标准放电日志。
- 记录 shot 号体系（shot、日期、装置、实验目的）。
- 在 frontmatter 中登记机器参数：I_p、B_t、位形（κ、δ）、加热功率、密度目标、边缘位形（LSN/USN/DN）。
- 记录启用的诊断及其标定状态、采样率。
- 维护放电索引（shot 清单）和破裂/异常放电记录（VDE/runaway/MGI/杂质事件）。

## 典型请求

- “记录一次放电：EAST 60001，Ip 0.8 MA，Bt 2.5 T，LSN，NBI 2 MW，密度 4×10^19。”
- “把这几张波形截图整理成今天的放电日志。”
- “根据这段语音转写补一条标准放电记录，并列出缺失信息。”
- “给这个实验日的 shot 清单建一个放电索引。”

## 你需要提供

- shot 号、放电日期、装置、实验目的、机器参数、诊断状态、观察结果或原始附件。
- 目标 vault / 输出目录；如果没有指定，技能会先生成可保存的 Markdown。
- 需要固定的命名规则、装置或实验目的编号。

## 产出

- 一条带 YAML frontmatter 的放电日志。
- 对原始图片、音频、表格或聊天记录的附件索引。
- 缺失字段清单和后续放电建议。
- 放电索引、异常记录、诊断配置记录的模板。

## 边界

- 不会替作者编造 shot 号、Ip、Bt、密度、加热功率、位形或实验结果。
- 对无法从材料中确认的信息，会保留 `AUTHOR_INPUT_NEEDED` 或中文确认项。
- 机器参数与符号以 `../fusion-shared/core/parameter-definitions.md`、`../fusion-shared/core/terminology-ledger.md` 为准，不发明物理量。
- 核心流程不依赖飞书或 Obsidian；只有使用相应集成时，才需要本机 CLI、bot 权限或 vault 目录权限。

## 相关技能

- `fusion-data`：把放电数据整理成 Data Availability、FAIR 清单与 IMAS/MDSplus/eqdsk 访问。
- `fusion-data-analysis`：对放电日志记录的 shot 做平衡/剖面/输运/MHD 分析。
- `fusion-machine-ops`：放电场景设计与破裂分析。
