![Gingiris Skills — Make your next move. 把正在做的事，往前推一步。](docs/assets/gingiris-skills-hero.png)

# Gingiris Skills

### 把产品问题，变成有依据的研究、内容与增长决策。

给创始人与增长团队使用的开源 AI Agent 工作流。带上产品背景和原始素材，选择一个聚焦的技能，完成竞品简报、完整文稿、发布计划或可审阅的实验方案。

[English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [交付示例](#先看交付结果) · [快速开始](#快速开始) · [完整目录](docs/CATALOG.zh-CN.md) · [网站](https://tools.gingiris.com/skills/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills)

[![MIT license](https://img.shields.io/badge/license-MIT-C0D696?labelColor=000000)](LICENSE) [![Hugging Face mirror](https://img.shields.io/badge/Hugging%20Face-mirror-B0D5DF?labelColor=000000)](https://huggingface.co/datasets/Gingiris/gingiris-skills) [![GitHub stars](https://img.shields.io/github/stars/Gingiris-1031/gingiris-skills?style=flat)](https://github.com/Gingiris-1031/gingiris-skills/stargazers)


喜欢这份技能？欢迎在 [GitHub 点个 Star](https://github.com/Gingiris-1031/gingiris-skills)，也可以把使用反馈提到 Issues，帮助我们继续改进。

[浏览全部技能](https://tools.gingiris.com/skills/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) · [Gingiris 官网](https://gingiris.com)

## 快速开始

需要 Node.js/npm 和支持 Skills 的助手。先安装与你当前任务相关的工作流，安装时选择实际使用的 Agent。

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops
```

然后给助手一个具体任务：

```text
请使用 gr-ai-content-ops，先读产品简报、演示记录和支持问题。
买家正在评估 AI 接待试点，经常问回拨由谁负责。
本周有六小时做内容，请写一篇有用的博客草稿和一篇 LinkedIn 改写，
说明页面意图、仍待核验的产品说法，以及发布前需要准备的配图。
```

其他任务替换技能名即可。还不清楚卡点时，先安装 `gr` 描述现状。素材散落各处时，可以使用[项目简报模板](templates/growth-project-brief.zh-CN.md)。

## 有没有做 Product Hunt 发布或 SEO 的开源 AI Agent 技能？

准备 Product Hunt 发布时，把演示网址、目标用户和第一次使用要完成的任务交给[产品发布技能](skills/gingiris-launch/SKILL.md)。参照[虚构发布示例](skills/gingiris-launch/examples/worked-example.zh-CN.md)，让第一次接触产品的人试着完成发布文案里承诺的任务。

做 SEO 时，把一个购买问题、目标网址和标明日期的来源交给[搜索优化技能](skills/gingiris-seo-geo/SKILL.md)。按[证据标准](skills/gingiris-seo-geo/references/geo-evidence-standard.md)写出答案和依据。重抓后看同一搜索词的点击，另记 AI 实际引用的网址。

## 按任务选择技能

| 任务 | 技能 | 安装 |
|---|---|---|
| 把模糊的增长问题收敛为一个任务，再调用对应专长 Skill。 | `gr` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr` |
| 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。 | `gr-ai-content-ops` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops` |
| 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。 | `competitor-research-playbook` | `npx -y skills add Gingiris-1031/gingiris-skills --skill competitor-research-playbook` |
| 把一次亲历的判断，写成读者愿意看、也能用的小红书图文。 | `xiaohongshu-founder-ip` | `npx -y skills add Gingiris-1031/gingiris-skills --skill xiaohongshu-founder-ip` |
| 把访谈观察转成可复测的需求交接。 | `gr-user-interview` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-user-interview` |
| 让读者看见首次成功结果，再决定安装。 | `gr-readme` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-readme` |
| 根据仓库就绪度、用户任务和团队产能，选择开源发布与使用增长策略。 | `gingiris-opensource` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-opensource` |


## 先看交付结果

下面使用虚构任务展示交付颗粒度，方便你直接检查内容，不包含私人客户材料，也不把示例当作已测量的客户业绩。

### 用户访谈 → 一篇小红书图文

**输入：** 访谈了五位用户，其中三位找不到导出入口；已经改了名称，尚无效果数据。

**交付：** 三个中文标题、完整正文、五页卡片结构与下一轮观察方案。内容讲清楚发现与改动，不编造转化提升。

> 给每条发现分三栏：观察到了什么、做了什么、接下来怎么判断。

[查看完整正文与卡片方案](skills/xiaohongshu-founder-ip/examples/worked-example.zh-CN.md) · [使用说明](skills/xiaohongshu-founder-ip/README.zh-CN.md)

### 买家问题 → 博客与 LinkedIn 草稿

**输入：** 评估语音 Agent 的买家问：“电话需要人工接管时怎么办？”

**交付：** 搜索意图假设、文章定位、实质正文、适合 LinkedIn 的草稿和配图简报。把“电话被接听”和“后续动作有人负责”分别讲清楚。

[查看选题依据与两份草稿](skills/gr-ai-content-ops/examples/worked-example.zh-CN.md) · [使用说明](skills/gr-ai-content-ops/README.zh-CN.md)

### 竞品内容 → 一个可执行实验

**输入：** 团队看到竞品的教程和客户 Logo，希望知道下一笔内容投入该做什么。

**交付：** 区分事实与推断的证据表，再给出一个可运行指南实验、验证条件和后续决定。

[查看证据到行动的完整过程](skills/competitor-research-playbook/examples/worked-example.zh-CN.md) · [使用说明](skills/competitor-research-playbook/README.zh-CN.md)

## 按任务选择

| 工作流 | 用来解决什么 | 免费在线工具 |
|---|---|---|
| [增长任务路由](skills/gr/README.zh-CN.md) | 把模糊的增长问题收敛为一个任务，再调用对应专长 Skill。 | [增长诊断](https://tools.gingiris.com/tools/growth-diagnostic/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [竞品研究与决策](skills/competitor-research-playbook/README.zh-CN.md) | 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。 | [SWOT 模板](https://tools.gingiris.com/tools/swot-analysis-template/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [用户访谈与需求验收](skills/gr-user-interview/README.zh-CN.md) | 将访谈中的原始观察转为可验证需求、优先级与回访验收。 | [30 分钟访谈提纲与填写示例](https://gingiris.com/zh/insights/customer-interview-template-startups?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh&utm_content=user_interview) |
| [AI 内容运营](skills/gr-ai-content-ops/README.zh-CN.md) | 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。 | – |
| [小红书创始人 IP 图文](skills/xiaohongshu-founder-ip/README.zh-CN.md) | 把亲历素材写成有用的小红书正文与卡片规格，按实际产能安排内容。 | – |
| [文章转社媒草稿](skills/gr-social-distill/README.zh-CN.md) | 把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。 | – |
| [SEO 与 AI 搜索策略](skills/gingiris-seo-geo/README.zh-CN.md) | 把买家的搜索问题映射到有用页面，制定可衡量的 SEO/GEO 改进计划。 | [CTR 计算器](https://tools.gingiris.com/tools/ctr-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [KOL 达人合作](skills/gingiris-kol-outreach/README.zh-CN.md) | 按播放中位数筛达人、核价、写 brief，每条内容用 UTM 追踪。 | [CPM 计算器](https://tools.gingiris.com/tools/cpm-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [出海策略](skills/gingiris-go-global/README.zh-CN.md) | 按阶段完成市场判断、竞品研究、定位和前 100 个用户。 | [TAM/SAM/SOM 计算器](https://tools.gingiris.com/tools/tam-sam-som-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [产品发布策略](skills/gingiris-launch/README.zh-CN.md) | 选择与买家匹配的发布路径，再安排准备、交付和激活跟进。 | [PH Maker 评论生成器](https://tools.gingiris.com/tools/ph-comment-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [开源增长策略](skills/gingiris-opensource/README.zh-CN.md) | 根据仓库就绪度、用户任务和团队产能，选择开源发布与使用增长策略。 | [GitHub Star 追踪](https://tools.gingiris.com/tools/github-star-tracker/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [B2B 增长与首单诊断](skills/gr-b2b-growth/README.zh-CN.md) | 找出首单受阻的买家、定价、交付或激活问题，选择下一步验证。 | [SaaS 指标计算器](https://tools.gingiris.com/tools/saas-metrics-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |
| [社区大使计划](skills/community-ambassador-playbook/README.zh-CN.md) | 区分志愿大使、付费创作者和代码贡献者，设计招募、支持、激励与治理。 | – |
| [GitHub README 写作](skills/gr-readme/README.zh-CN.md) | 围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。 | [README 生成器](https://tools.gingiris.com/tools/github-readme-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) |

[查看全部 66 个包，按任务分组 →](docs/CATALOG.zh-CN.md)

其中包含兼容名称和专门版本，包的数量不代表独立方法的数量。

在线工具不用注册，用的是和技能相同的方法。想要完整的清单、时间线和案例数据，可以看 [Gingiris 增长资料包](https://gingiris.com/zh/learning#bundle)（24 份文档）；英文读者可以看 [Gingiris playbooks](https://tools.gingiris.com/playbooks/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh)。

## 为什么把方法做成工作流？

增长任务经常难在：先调查什么，证据够不够，最后该交付什么。技能把这些判断写成可复用的方法，使每次新对话不必从零重建流程。

| 工作 | 技能提供 | 项目提供 |
|---|---|---|
| 研究 | 问题边界、来源检查、证据到行动的结构 | 产品阶段、相关对手、可访问来源 |
| 内容 | 读者收益、定位、写作与渠道改写 | 原始素材、产品事实、文风样例 |
| 发布 | 就绪检查、责任分工、后续跟进 | 可用演示、目标用户、团队资源 |
| 测量 | 指标口径、比较窗口、决策条件 | 已授权数据、基线和业务背景 |

复用的是方法，答案仍应来自项目。缺少客户证据、实际集成或发布连接时，安装技能不会自动补齐它们。

## 怎样把技能组合起来

**研究竞品早期内容：** `competitor-research-playbook` 先选相关阶段并查原始来源；`gr-ai-content-ops` 将发现转成我方选题；有了值得传播的原文，再用 `gr-social-distill` 做渠道改写。

**把反馈转成产品任务：** `gr-user-interview` 区分观察与用户提出的方案，`gr-product-dev-ops` 再明确责任和验收，把证据随任务一起交接。

**准备开源发布：** `gingiris-opensource` 检查项目就绪度，`gr-readme` 讲清首次使用，`gr-oss-marketing` 把已演示的场景组织成渠道内容。

[查看更多任务路径与交接物](docs/USAGE.zh-CN.md)

## 提供什么背景，答案才不会泛泛而谈？

先说清要做的决定、目标读者、产品当前能做什么、有哪些可用素材。时间或预算会影响方案时，也一起提供。已有项目文档就直接交给助手，不必再填一遍表。

[项目简报模板](templates/growth-project-brief.zh-CN.md) 是可选整理工具。使用时明确告诉助手读取哪个文件，不假设每个宿主都会自动发现。缺失事实应成为问题或标记出来的假设，不能变成虚构成果。

## 安装后包含什么

源库有 **66 个包**，其中包含兼容名称和专门版本。每个都有中英文使用说明，执行指令可能为中文、英文或双语。

```text
skills/<name>/
├── SKILL.md              执行流程与说明
├── README.md             English guide
├── README.zh-CN.md       中文指南
├── references/           部分包附带的方法与材料
├── examples/             部分包附带的完整交付演示
└── scripts/              需要可执行工具的包所带的辅助脚本
```

CLI 安装的是选定技能包。根目录模板和完整文档需要另行克隆仓库或下载文件。不是所有技能都包含脚本或已渲染素材，具体看包内说明。

如果助手找不到技能，先检查安装目标和作用范围，再开启新会话。可以手动将 Markdown 提供给接受文本的助手，但自动发现和工具调用取决于宿主环境。

## 深入使用与贡献

| 入口 | 用途 |
|---|---|
| [完整目录](docs/CATALOG.zh-CN.md) | 按任务比较全部技能包 |
| [使用路径](docs/USAGE.zh-CN.md) | 确定先调用什么、交接什么 |
| [项目简报](templates/growth-project-brief.zh-CN.md) | 整理真实任务需要的背景 |
| [技能源码](skills/) | 查看流程、参考材料和辅助工具 |
| [Hugging Face 镜像](https://huggingface.co/datasets/Gingiris/gingiris-skills) | 浏览同步包 |
| [skills.sh 页面](https://skills.sh/gingiris-1031/gingiris-skills) | 查看安装量，从目录直接安装 |
| [Agent Skills 官方文档（Anthropic）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | 了解宿主如何发现和加载 `SKILL.md` |
| [免费增长工具](https://tools.gingiris.com/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh) | 不用助手也能用同一套方法的计算器和生成器 |

欢迎提交 [Issue](https://github.com/Gingiris-1031/gingiris-skills/issues)，写明技能名、任务、实际输出和需要改进的部分。更清楚的示例、翻译和小修正都很有价值；分享前移除私人客户信息。

## 支持与交流

由 **Iris Wei / Gingiris** 维护。可浏览[增长工具](https://tools.gingiris.com/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-zh)和[咨询服务](https://gingiris.com/zh)，或联系微信 **staywildgrow** 了解社群和独立付费资料包。它们是可选服务，不影响开源技能使用。

如果某个工作流对你有帮助，可以 Star 仓库，或把对应示例分享给需要的人。

[MIT 许可](LICENSE)

## 浏览与临时试用

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

第一条列出技能与描述（2026-12-03 实测 66 项）；第二条输出 prompt，并可能下载参考文件到临时目录，不是正式安装。把 prompt 与任务素材交给助手继续。 [完整教程 / Usage guide](docs/USAGE.zh-CN.md)。


[查看完整案例与分阶段补全清单](docs/CASE-STUDIES.md)。


[按任务查找技能与理解引用证据](docs/GEO-EVIDENCE.md) · [Question → page / 问题到页面](docs/skill-question-map.csv)
