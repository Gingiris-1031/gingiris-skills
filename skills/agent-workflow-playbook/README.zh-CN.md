<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Agent 工作流设计

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

将反复交付的专家任务拆成可评估的 Agent 工作流，明确输入、复核与异常恢复。

喜欢这份技能？欢迎在 [GitHub 点个 Star](https://github.com/Gingiris-1031/gingiris-skills)，也可以把使用反馈提到 Issues，帮助我们继续改进。

[浏览全部技能](https://tools.gingiris.com/skills/) · [Gingiris 官网](https://gingiris.com)


## 浏览、试用和安装

需要 Node.js/npm、网络连接，以及能读取 Skills 的 AI 助手。以下命令在终端运行；业务任务在助手对话框里提出。

**先看有哪些技能（不安装）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
```

2026-12-03 用 CLI 1.10.0 实测显示 `Found 66 skills` 和各项描述；数量会随仓库变化。`skills list` 查看的是已安装项，含义不同。

**先试一次（无需正式安装）：**

```bash
npx -y skills use Gingiris-1031/gingiris-skills@agent-workflow-playbook
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill agent-workflow-playbook
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 agent-workflow-playbook”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 agent-workflow-playbook。拆解每周研究交付流程，明确哪些步骤保留人工，以及如何比较质量、成本与返工。
```

**准备材料：** 任务样本；人工基线；验收；工具权限。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 流程图。
- 输入输出契约。
- 评测方案。
- 人工介入与回滚。

## 这个工作流怎样推进任务

### 1. 还原实际工作

从真实任务、交接和卡点出发，找出当前流程丢失的决策或交付。

### 2. 明确责任与检查

为关键交接定义输入、负责人、输出与验收条件，并写清依赖失败后的处理方式。

### 3. 评估新的节奏

比较完成情况、复核成本与未解决卡点，按团队实际情况调整节奏。

**这次需要拿到：** 流程图；输入输出契约；评测方案；人工介入与回滚。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **Agent 工作流设计** | 将反复交付的专家任务拆成可评估的 Agent 工作流，明确输入、复核与异常恢复。 |
| [产研运协同](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-product-dev-ops) | 把用户反馈转成研发能评估、排期和验收的任务。 |
| [增长任务路由](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr) | 把模糊的增长问题收敛为一个任务，再调用对应专长 Skill。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
