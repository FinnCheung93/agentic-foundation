<div align="center">

## Agentic Foundation

为长期人机协作建立轻量项目地基。
默认生成根 `AGENTS.md`、根 `README.md` 和 `docs/foundation/`。

<sub>Project Map · Principles · State · Log · Optional Modules</sub>

<br>

<p><kbd>Codex Skill</kbd> <kbd>Language 中文</kbd> <kbd>Mode Foundation</kbd></p>

</div>

```text
Agentic Foundation 用于初始化、检查、增量同步或扩展项目地基。
它不写 PRD、Specs、计划或架构；它负责入口、地图、路由、当前接手快照和详细历史时间线。
```

## 它能帮你做什么

- 首次接手先读项目原则，用项目地图了解目标、服务对象、核心成果和资料位置
- 复用有效成果，核对冲突信息，更新共享状态时保留并行工作
- 将有效的改进落实到后续工作，保留详细历史并检验改进效果
- 验证失败先查原因，禁止为了通过而降低标准
- 将 Decision Records、archive、hooks、subagent workflow 等作为按需追加能力
- 检查已有 `.foundation/`、`docs/foundation/` 或遗留治理文件，在授权范围内增量同步
- 保留用户内容、项目特有规则和历史记录，不整文件覆盖

## 默认结构

```text
AGENTS.md
README.md
docs/
  foundation/
    README.md
    PRINCIPLES.md
    STATE.md
    LOG.md
```

不默认创建 `docs/README.md`、`SUGGESTIONS.md`、`CHECKS.md`、Decision Records、归档、review、hooks、QA 或 TDD 目录。

## 使用方式

将本目录作为 Codex skill 安装或放入你的 skills 目录中，由 Codex 在项目初始化、同步或追加地基模块时触发。

初始化先预览，遇到已有入口时保留原文并商定增量接入方式。写入失败时先看脚本报告，核对保留的文件和恢复位置再重试。

建议从项目根目录开始会话。从多项目的上级目录工作时，可直接指定目标项目的 `AGENTS.md`。长期在上级目录工作，可经确认在该目录的入口补一句「处理子项目里的任务，先找到并遵守目标项目的 AGENTS.md；只加载与本轮有关的项目。」

<sub>未提供开源许可证，默认保留所有权利。</sub>
