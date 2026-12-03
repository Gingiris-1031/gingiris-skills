<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 开源增长策略

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

根据仓库就绪度、用户任务和团队产能，选择开源发布与使用增长策略。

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-opensource
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-opensource
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gingiris-opensource”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gingiris-opensource。检查开源发布方案，新用户安装困难。请明确推广前必须跑通什么。
```

**准备材料：** 仓库、目标开发者、可运行演示、阶段、产能。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 就绪度检查、渠道方案、开发者内容计划、使用指标。

## 这个工作流怎样推进任务

### 1. 找到首次有效任务

明确目标开发者与安装后应完成的结果，沿途检查示例、文档与前置条件。

### 2. 制作可验证内容

用可运行示例、教程或场景演示把任务讲清楚，分发文案与演示能力保持一致。

### 3. 支持持续使用

分别记录问题、成功使用和持续贡献，把观察到的障碍反馈到产品与文档。

**这次需要拿到：** 就绪度检查、渠道方案、开发者内容计划、使用指标。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [podcast-evidence.md](references/podcast-evidence.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **开源增长策略** | 根据仓库就绪度、用户任务和团队产能，选择开源发布与使用增长策略。 |
| [开源场景营销执行](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-oss-marketing) | 把一个可演示的用户场景组织成开源项目发布与渠道内容。 |
| [GitHub README 写作](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | 围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
