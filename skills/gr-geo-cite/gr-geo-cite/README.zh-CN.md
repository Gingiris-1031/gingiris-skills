<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# AI 搜索引用追踪

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

记录 AI 搜索中实际出现的引用，保留问题、引擎、时间与来源页。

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-geo-cite
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-geo-cite
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gr-geo-cite”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。


## 调用示例

向助手提出任务：

```text
请使用 gr-geo-cite。用固定买方问题检查域名引用，记录答案链接与日期，再提出有证据支持的页面改进。
```

**准备材料：** 域名；固定问题；引擎地区；来源页。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 引用台账。
- 查询证据。
- 页面改进。
- 流量复盘。

## 这个工作流怎样推进任务

### 1. 确定观察范围

记录网站、市场、问题集与采集日期，先区分可用数据和无法访问的来源。

### 2. 把证据对应到页面

说明具体意图或技术问题影响哪个网址；关键词、引用与外链都要放在页面和读者背景里理解。

### 3. 排序并验收

选择最小且有用的内容或技术改动，明确观察信号并在交付后复核，分开记录可抓取、已索引和排名。

**这次需要拿到：** 引用台账；查询证据；页面改进；流量复盘。结合上面的调用示例，检查交付是否回答了你的具体问题。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [scripts/](scripts/)：运行辅助脚本前先检查依赖。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 什么时候换用相关技能

| 工作流 | 更适合的下一步 |
|---|---|
| **AI 搜索引用追踪** | 记录 AI 搜索中实际出现的引用，保留问题、引擎、时间与来源页。 |
| [技术 SEO 巡检](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-seo-patrol) | 检查技术 SEO 与搜索数据，将异常定位到网址、证据和后续验收。 |
| [SEO 与 AI 搜索策略](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-seo-geo) | 把买家的搜索问题映射到有用页面，制定可衡量的 SEO/GEO 改进计划。 |

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
