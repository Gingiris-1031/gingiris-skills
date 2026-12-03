<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 移动应用增长

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

把应用商店定位、创作者获客和安装后激活放进同一份增长计划。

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-aso-growth
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-aso-growth
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gingiris-aso-growth”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gingiris-aso-growth。应用有下载但用户很少完成设置。检查商店承诺，设计一个以激活为目标的创作者测试。
```

**准备材料：** 商店链接、市场与语言、激活路径、创作者预算。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 商店诊断、创作者简报、获客到激活的测量方案。

## 这个工作流怎样推进任务

### 1. 统一发现与产品体验

明确语言市场、搜索意图和商店或创作者内容承诺的任务，检查应用是否能兑现。

### 2. 设计聚焦版本

选择一个有明确假设的商店信息、截图或获客测试，控制比较范围以便解释结果。

### 3. 测量完整路径

分开记录曝光、商店访问、安装和激活，用各自的分母判断测试。

**这次需要拿到：** 商店诊断、创作者简报、获客到激活的测量方案。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [apple-notes-field-evidence.md](references/apple-notes-field-evidence.md)
- [aso-tools.md](references/aso-tools.md)
- [full-guide-zh.md](references/full-guide-zh.md)
- [platform-algorithms.md](references/platform-algorithms.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **移动应用增长** | 把应用商店定位、创作者获客和安装后激活放进同一份增长计划。 |
| [App 发现与冷启执行](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-aso) | 把应用商店优化、本地化和创作者分发连接到激活测试。 |
| [UGC 创作者与素材实验](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-ugc-matrix) | 围绕可衡量目标设计创作者招募、Brief、授权与素材实验。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
