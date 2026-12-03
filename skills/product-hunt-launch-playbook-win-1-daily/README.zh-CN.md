<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Product Hunt 发布活动复核

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

复核 Product Hunt 活动的就绪度、时间、素材与发布后转化。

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
npx -y skills use Gingiris-1031/gingiris-skills@product-hunt-launch-playbook-win-1-daily
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill product-hunt-launch-playbook-win-1-daily
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 product-hunt-launch-playbook-win-1-daily”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 product-hunt-launch-playbook-win-1-daily。复核计划中的 Product Hunt 活动，找出发布前最大的就绪缺口。
```

**准备材料：** 产品演示、目标用户、发布素材、团队、转化目标。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 就绪缺口、时间线、素材检查表、后续指标。

## 这个工作流怎样推进任务

### 1. 选择发布承诺

明确目标用户和产品现在能演示的任务，先判断渠道是否能触达这类人，再安排素材。

### 2. 准备用户路径

串起发布内容、演示、注册或购买路径与支持安排，为需要一起就绪的项目分配负责人和验收条件。

### 3. 执行与复盘

记录实际交付、用户停留的环节和注册后的行为，据此决定下一次发布或渠道实验。

**这次需要拿到：** 就绪缺口、时间线、素材检查表、后续指标。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **Product Hunt 发布活动复核** | 复核 Product Hunt 活动的就绪度、时间、素材与发布后转化。 |
| [产品发布策略](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-launch) | 选择与买家匹配的发布路径，再安排准备、交付和激活跟进。 |
| [Product Hunt 发布日运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/product-hunt-playbook) | 安排 Product Hunt 发布日的值守、响应、异常处理与转化复盘。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
