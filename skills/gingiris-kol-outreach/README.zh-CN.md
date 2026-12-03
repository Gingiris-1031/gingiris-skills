<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 红人合作规划

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

从受众适配出发，串起创作者筛选、邀约、内容交付与效果评估。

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-kol-outreach
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-kol-outreach
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gingiris-kol-outreach”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gingiris-kol-outreach。给开发者工具设计小规模红人合作，明确受众适配、演示简报和激活口径。
```

**准备材料：** 产品演示、受众、市场、预算、素材使用权。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 筛选条件、邀约草稿、内容简报、交付与效果台账。

## 这个工作流怎样推进任务

### 1. 匹配参与者与任务

先明确受众、成员或创作者，以及你能支持的有效动作，不仅因为某类活动热门就选择它。

### 2. 明确合作安排

写清简报、支持、适用报酬、使用权和审阅责任，让双方都理解交付要求。

### 3. 形成反馈闭环

记录交付和相关参与反馈，根据真实问题与持续参与来改进下一次简报或活动。

**这次需要拿到：** 筛选条件、邀约草稿、内容简报、交付与效果台账。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [full-sop.md](references/full-sop.md)
- [outreach-and-beta-handoff.md](references/outreach-and-beta-handoff.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **红人合作规划** | 从受众适配出发，串起创作者筛选、邀约、内容交付与效果评估。 |
| [创作者邀约草稿](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/kol-outreach) | 根据创作者受众和合作场景，撰写可个性化的邀约草稿。 |
| [UGC 创作者与素材实验](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-ugc-matrix) | 围绕可衡量目标设计创作者招募、Brief、授权与素材实验。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
