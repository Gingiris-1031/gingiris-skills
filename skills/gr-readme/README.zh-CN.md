<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# GitHub README 写作

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-readme
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-readme
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gr-readme”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gr-readme。按首次访问者视角检查 README，改写开头，把可运行的快速开始前置，区分已上线功能与计划。
```

**准备材料：** 仓库网址、目标用户、真实功能、安装方式、示例和已知限制。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 定位句。
- 完整 README。
- 快速开始与预期结果。
- 发布前检查表。

## 输出示例

*以下是示意内容，不是客户业绩。*

修改前：“强大的增长工具箱。”

修改后：“把用户访谈整理成有优先级的产品需求清单。”

随后展示一条安装命令、一次使用访谈片段的调用，以及一行带验收条件的需求示例。

## 这个工作流怎样推进任务

### 1. 确定读者收益

明确内容要帮助读者回答的问题、作出的决定或采取的动作，再根据素材选择形式。

### 2. 完成具体交付

把草稿或规格写到可以继续使用的颗粒度，用来源细节和稳定文风支撑表达；选题列表不等于完整正文。

### 3. 审阅实际结果

核对标题与正文、事实与来源、格式与渠道是否一致，分别记录内容交付、发布与测量。

**这次需要拿到：** 定位句；完整 README；快速开始与预期结果；发布前检查表。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 查看完整交付示例

[打开输入背景、选择依据和完整交付示例](examples/worked-example.zh-CN.md)。用它判断颗粒度，不必只根据交付物名称想象效果。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **GitHub README 写作** | 围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。 |
| [开源增长渠道归因](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution) | 用公开证据还原仓库增长阶段与代表内容，并明确渠道归因的限度。 |
| [外链研究与合作准备](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-backlinks) | 识别相关媒体、评测与社区机会，准备有证据的外链合作计划。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
