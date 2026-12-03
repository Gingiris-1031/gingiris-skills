<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 开源增长渠道归因

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

用公开证据还原仓库增长阶段与代表内容，并明确渠道归因的限度。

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
npx -y skills use Gingiris-1031/gingiris-skills@oss-growth-attribution
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill oss-growth-attribution
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 oss-growth-attribution”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 oss-growth-attribution。还原这个仓库前三个月，把 Star 峰值与原始发布内容对齐，标明推断，并列出查过但没找到证据的渠道。
```

**准备材料：** 仓库与产品网址、分析窗口、关注渠道和可用的一方流量记录。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 阶段时间线。
- 原始内容链接。
- 证据等级。
- 估算区间。
- 下一阶段研究与测量计划。

## 这个工作流怎样推进任务

### 1. 明确决策

先确定用户任务、比较阶段和研究要支持的决定，把宽泛题目收敛为有边界的问题。

### 2. 整理证据

分开记录观察、来源日期与解释，用替代解释判断下一步真正需要补哪条证据。

### 3. 交接行动

把发现转为实验、需求或跟进任务，写出可观察的检查方法，并保留未解决的问题。

**这次需要拿到：** 阶段时间线；原始内容链接；证据等级；估算区间；下一阶段研究与测量计划。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [api-playbook.md](references/api-playbook.md)
- [attribution-model.md](references/attribution-model.md)
- [evidence-schema.md](references/evidence-schema.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **开源增长渠道归因** | 用公开证据还原仓库增长阶段与代表内容，并明确渠道归因的限度。 |
| [竞品研究与决策](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) | 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。 |
| [GitHub README 写作](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | 围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
