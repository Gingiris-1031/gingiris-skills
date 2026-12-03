<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# B2B 增长策略

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

先诊断定价、买家紧迫性与产品采用，再选择产品驱动或销售驱动路径。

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-b2b-growth
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-b2b-growth
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gingiris-b2b-growth”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gingiris-b2b-growth。试用增长但付费没变化，请结合买家与使用证据比较自助转化和销售辅助路径。
```

**准备材料：** 买家、价格、销售周期、激活与留存证据。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 瓶颈诊断、PLG/SLG 取舍、定价问题、下一步实验。

## 这个工作流怎样推进任务

### 1. 定位商业卡点

识别谁付费、为什么现在决定、实际体验到了什么价值，分开看购买意愿、产品使用与交付产能。

### 2. 比较可行方案

根据证据比较获客、激活、定价和辅助交付，写清下一步的成本与假设。

### 3. 设计决策测试

选择有边界的报价、入门或渠道测试，定义有效信号，分开记录经常性收入、一次性服务和实际回款。

**这次需要拿到：** 瓶颈诊断、PLG/SLG 取舍、定价问题、下一步实验。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [deal-execution.md](references/deal-execution.md)
- [podcast-evidence.md](references/podcast-evidence.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **B2B 增长策略** | 先诊断定价、买家紧迫性与产品采用，再选择产品驱动或销售驱动路径。 |
| [B2B 增长与首单诊断](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth) | 找出首单受阻的买家、定价、交付或激活问题，选择下一步验证。 |
| [PLG 测量与激活](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) | 先验证 Web 或 CLI 使用数据，再判断自助激活与定价改动。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
