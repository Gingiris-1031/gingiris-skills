<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 文章转社媒草稿

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-social-distill
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-social-distill
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gr-social-distill”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gr-social-distill。将这篇文章改成一条英文 LinkedIn 长帖，先讲清读者能带走什么，再引用博客；保留他人经历的原始归属。
```

**准备材料：** 原文或网址、目标平台、语言、读者和认可的文风样本。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 指定平台完整草稿。
- 来源链接。
- 改写说明。
- 可选轮播或配图说明。

## 输出示例

*以下是示意内容，不是客户业绩。*

原文：带已测试导出示例的产品指南。

LinkedIn：讲清买家的导出问题与已验证的解决办法。

X：提炼一个实用细节，保留原文入口。

配图：展示实际导出步骤，不编造产品截图。

## 这个工作流怎样推进任务

### 1. 确定读者收益

明确内容要帮助读者回答的问题、作出的决定或采取的动作，再根据素材选择形式。

### 2. 完成具体交付

把草稿或规格写到可以继续使用的颗粒度，用来源细节和稳定文风支撑表达；选题列表不等于完整正文。

### 3. 审阅实际结果

核对标题与正文、事实与来源、格式与渠道是否一致，分别记录内容交付、发布与测量。

**这次需要拿到：** 指定平台完整草稿；来源链接；改写说明；可选轮播或配图说明。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 查看完整交付示例

[打开输入背景、选择依据和完整交付示例](examples/worked-example.zh-CN.md)。用它判断颗粒度，不必只根据交付物名称想象效果。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **文章转社媒草稿** | 把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。 |
| [AI 内容运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。 |
| [个人与品牌文风校准](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) | 以本人原文、原话和亲手修改为依据，提炼能复用、可试写验证的文风指南。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
