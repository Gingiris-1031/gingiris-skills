<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 开发者与用户社区运营

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

围绕成员价值、入群引导、活动与可观察参与，设计社区运营。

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
npx -y skills use Gingiris-1031/gingiris-skills@community-building-playbook
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill community-building-playbook
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 community-building-playbook”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 community-building-playbook。开发者群里大多数人沉默。按每周四小时设计一场有用的活动和入群引导改动，定义参与指标。
```

**准备材料：** 产品阶段、成员任务、已有社区、负责人时间、活动资源和当前指标。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 准备度检查。
- 平台与入群方案。
- 活动 Brief。
- 内容节奏。
- 健康度指标。

## 这个工作流怎样推进任务

### 1. 匹配参与者与任务

先明确受众、成员或创作者，以及你能支持的有效动作，不仅因为某类活动热门就选择它。

### 2. 明确合作安排

写清简报、支持、适用报酬、使用权和审阅责任，让双方都理解交付要求。

### 3. 形成反馈闭环

记录交付和相关参与反馈，根据真实问题与持续参与来改进下一次简报或活动。

**这次需要拿到：** 准备度检查；平台与入群方案；活动 Brief；内容节奏；健康度指标。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [benchmarks.md](references/benchmarks.md)
- [templates.md](references/templates.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **开发者与用户社区运营** | 围绕成员价值、入群引导、活动与可观察参与，设计社区运营。 |
| [UGC 创作者与素材实验](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-ugc-matrix) | 围绕可衡量目标设计创作者招募、Brief、授权与素材实验。 |
| [用户访谈与需求验收](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | 将访谈中的原始观察转为可验证需求、优先级与回访验收。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
