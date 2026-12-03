# Gingiris Skills

**给创始人与增长团队使用的 AI Agent 工作流。**

覆盖买家研究、产品发布、内容写作与搜索表现复盘。每个 skill 提供聚焦的方法、所需参考材料和明确交付物。

[English](README.md) · [完整目录](docs/CATALOG.zh-CN.md) · [网站](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gingiris-skills)

## 快速开始

需要 Node.js/npm 和支持 Skills 的助手。先安装一个工作流，在安装器中选择实际使用的 Agent。

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops
```

然后提出一个具体任务：

```text
请使用 gr-ai-content-ops。我们做 B2B 语音 Agent，每周有六小时做内容。
买家经常问：电话需要人工接管时怎么办？
用产品演示与支持记录规划一篇有用的博客和一篇 LinkedIn 草稿，
标出仍需测试的产品说法。
```

输出应明确读者要做的决定、文章角度、来源证据、完整草稿与渠道改写。可以先看[输出示例](skills/gr-ai-content-ops/README.zh-CN.md#输出示例)。

还不知道用哪个技能？先安装 `gr`，描述现在遇到的增长卡点。

## 按任务选择

| 工作流 | 用来解决什么 |
|---|---|
| [增长任务路由](skills/gr/README.zh-CN.md) | 把模糊的增长问题收敛为一个任务，再调用对应专长 Skill。 |
| [竞品研究与决策](skills/competitor-research-playbook/README.zh-CN.md) | 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。 |
| [用户访谈与需求验收](skills/gr-user-interview/README.zh-CN.md) | 将访谈中的原始观察转为可验证需求、优先级与回访验收。 |
| [AI 内容运营](skills/gr-ai-content-ops/README.zh-CN.md) | 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。 |
| [小红书创始人 IP 图文](skills/xiaohongshu-founder-ip/README.zh-CN.md) | 把亲历素材写成有用的小红书正文与卡片规格，按实际产能安排内容。 |
| [文章转社媒草稿](skills/gr-social-distill/README.zh-CN.md) | 把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。 |
| [SEO 与 AI 搜索策略](skills/gingiris-seo-geo/README.zh-CN.md) | 把买家的搜索问题映射到有用页面，制定可衡量的 SEO/GEO 改进计划。 |
| [产品发布策略](skills/gingiris-launch/README.zh-CN.md) | 选择与买家匹配的发布路径，再安排准备、交付和激活跟进。 |
| [开源增长策略](skills/gingiris-opensource/README.zh-CN.md) | 根据仓库就绪度、用户任务和团队产能，选择开源发布与使用增长策略。 |
| [B2B 增长与首单诊断](skills/gr-b2b-growth/README.zh-CN.md) | 找出首单受阻的买家、定价、交付或激活问题，选择下一步验证。 |
| [社区大使计划](skills/community-ambassador-playbook/README.zh-CN.md) | 区分志愿大使、付费创作者和代码贡献者，设计招募、支持、激励与治理。 |
| [GitHub README 写作](skills/gr-readme/README.zh-CN.md) | 围绕明确用途、可执行的第一步和可核验结果，改写仓库介绍。 |

[查看全部 66 个包，按任务分组 →](docs/CATALOG.zh-CN.md)

其中包含兼容名称和专门版本，包的数量不代表独立方法的数量。

## 怎样组合使用

买家或竞品研究 → 定位与决策 → 有用的原始内容 → 渠道改写 → 证据与效果复盘。

例如，先用 `competitor-research-playbook` 调研竞品早期内容，再用 `gr-ai-content-ops` 面向自己的读者写作，最后用 `gr-social-distill` 改写已审定的文章。按任务选步骤，不必一次安装全部技能。

## 包内结构

```text
skills/<name>/
├── SKILL.md           助手执行的工作流
├── README.md          English usage guide
├── README.zh-CN.md    中文使用说明
└── references/        部分技能附带的参考材料
```

有些包另有模板或辅助脚本。安装器将选定技能复制到助手的技能目录，不会因此连接账号或启动活动。无法发现技能时，检查安装目标和作用范围，再开启新会话。

执行说明使用中文、英文或双语。部分历史包带日语、韩语参考，以实际文件为准；全部 66 个包都有中英文 README。

## 反馈与维护

提交 [Issue](https://github.com/Gingiris-1031/gingiris-skills/issues) 时，写明技能名、你的任务、实际输出和预期结果，去掉私人客户信息。修改文档时，请保持命令、链接与实际文件一致。

由 **Iris Wei / Gingiris** 维护。社群与独立付费资料包可联系微信 **staywildgrow**；它们是可选服务，不影响开源技能使用。

[增长工具与咨询](https://tools.gingiris.com/) · [MIT 许可](LICENSE)
