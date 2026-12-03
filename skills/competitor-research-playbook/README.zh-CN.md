<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 竞品研究与决策

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。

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
npx -y skills use Gingiris-1031/gingiris-skills@competitor-research-playbook
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill competitor-research-playbook
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 competitor-research-playbook”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 competitor-research-playbook。对照一个相关竞品最早可得的内容，研究我们发布阶段的 SaaS；区分事实与推断，提出本周能执行的测试。
```

**准备材料：** 我方产品、买方、市场、阶段、要做的决定、竞品网址和研究上限。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 对标理由。
- 历史时间线。
- 证据表。
- 反证。
- 我方行动卡。

## 输出示例

*以下是示意内容，不是客户业绩。*

| 发现 | 证据 | 决定 |
|---|---|---|
| 早期内容回答买家的部署问题 | 选定发布窗口内的原始文章与日期 | 测试一篇面向我方买家的部署指南 |
| 今天官网出现一个客户 Logo | 只有当前首页 | 不把它判定为早期付费客户 |

## 这个工作流怎样推进任务

### 1. 明确决策

先确定用户任务、比较阶段和研究要支持的决定，把宽泛题目收敛为有边界的问题。

### 2. 整理证据

分开记录观察、来源日期与解释，用替代解释判断下一步真正需要补哪条证据。

### 3. 交接行动

把发现转为实验、需求或跟进任务，写出可观察的检查方法，并保留未解决的问题。

**这次需要拿到：** 对标理由；历史时间线；证据表；反证；我方行动卡。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 查看完整交付示例

[打开输入背景、选择依据和完整交付示例](examples/worked-example.zh-CN.md)。用它判断颗粒度，不必只根据交付物名称想象效果。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [decision-review.md](references/decision-review.md)
- [early-customer-evidence.md](references/early-customer-evidence.md)
- [history.md](references/history.md)
- [podcast-evidence.md](references/podcast-evidence.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **竞品研究与决策** | 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。 |
| [竞品分析执行入口](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) | 执行聚焦的竞品扫描，把发现交接为用户假设和下一步决策。 |
| [开源增长渠道归因](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution) | 用公开证据还原仓库增长阶段与代表内容，并明确渠道归因的限度。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
