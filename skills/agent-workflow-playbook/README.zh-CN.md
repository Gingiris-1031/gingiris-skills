# Agent 工作流设计

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

将反复交付的专家任务拆成可评估的 Agent 工作流，明确输入、复核与异常恢复。

## 开始使用

此安装方式需要 Node.js/npm，以及支持 Skills 的 Agent。安装时选择你实际使用的助手。

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill agent-workflow-playbook
```

然后向助手提出任务：

```text
请使用 agent-workflow-playbook。拆解每周研究交付流程，明确哪些步骤保留人工，以及如何比较质量、成本与返工。
```

**准备材料：** 任务样本；人工基线；验收；工具权限。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 流程图。
- 输入输出契约。
- 评测方案。
- 人工介入与回滚。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 相关技能

- [产研运协同](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-product-dev-ops/README.zh-CN.md)
- [增长任务路由](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr/README.zh-CN.md)

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
