<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 小红书创始人 IP 图文

[English](README.md) · [技能目录](https://tools.gingiris.com/skills/zh/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/xiaohongshu-founder-ip)

**把一次亲历的判断，写成读者愿意看、也能用的小红书图文。**

适合创始人、独立顾问和专业服务者：已有经历与观点，但写出来总像业务介绍。这个 Skill 帮你选读者问题、保留自己的声音，并交付完整正文、三个标题、卡片规格与核验清单。

![六张创始人内容卡片示例](assets/founder-case/preview.zh-CN.png)

[看完整素材、正文与判断依据 →](examples/worked-example.zh-CN.md) · [看网站案例 →](https://tools.gingiris.com/zh/skills/examples/xiaohongshu-founder-ip/)

*上图是虚构教学素材制作的排版示例，不是客户成果。默认交付卡片规格；实际图片需另用渲染工具制作和验收。*

## 什么时候用

| 手上的情况 | 可以让它完成什么 |
|---|---|
| 有一段经历，却不知道读者为什么要看 | 找到读者卡点，写出具体的取舍和可借用的方法 |
| 写出来像“我的服务很全面” | 把能力清单改成有场景、有判断过程的正文 |
| 正文已经有了，卡片却像重复摘要 | 拆出封面、转折、判断、自查动作与边界 |
| 有历史笔记数据，准备复盘 | 按格式和发布时长比较，区分观察、假设与归因 |

没有亲历素材时，先补一个相关片段，或明确改为有来源的说明文。工具不会替你编客户故事，也不承诺涨粉或成交。

## 输入与调用

需要 Node.js/npm、网络和支持 Skills 的 AI 助手。在终端安装：

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s xiaohongshu-founder-ip
```

按提示选择助手；默认当前项目，`-g` 为用户级范围。`-y` 接受 npm 下载提示，不会替你选择所有技能。安装后在助手对话中直接贴：

```text
使用 xiaohongshu-founder-ip。
读者：能交付服务、但不擅长写内容的独立创始人。
素材：[贴入一段允许使用的亲历记录，说明哪些内容必须脱敏]。
目标：让读者看懂我如何判断问题，并拿走一个可以尝试的小动作。
交付：一篇中文正文、3个标题、6张卡片规格和证据核验清单。
语气参考：[我自己写过的一段文字，可选]。
只起草，不发布；没有证据的效果不要写。
```

助手先复用已知信息，只追问影响方案的缺口，例如读者、可用素材、篇数与投入时间。不要为了填表重复提供上下文。

<details><summary>先浏览或临时试用</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

第一条列出仓库技能；数量随版本变化。第二条输出 prompt，可能下载参考文件到临时目录；还需把 prompt 与素材交给助手，它不会自行完成任务。远端助手无法访问本机文件时，需另行提供参考文件。命令形式曾使用 CLI 1.10.0 验证；安装失败时检查 Node/npm、网络、助手选择及项目范围。

</details>

## 完整交付长什么样

| 交付 | 本例中的具体内容 | 怎么检查 |
|---|---|---|
| 完整正文 | 从“列服务清单”到“先问卡点”的转变 | 有开头、过程、取舍、读者动作和未知 |
| 三个标题 | 采用“先别急着列服务清单”，另附两个角度 | 承诺与正文相符，编辑器长度另核 |
| 六张卡片规格 | 封面 → 卡点 → 判断 → 自查 → 边界 → 收尾 | 顺序完整、一页一意 |
| 证据账本 | A–C 素材分别支持哪些表达 | 不把作者自述变成已验证效果 |
| 发布前清单 | 文案、隐私、图片、权限与回读 | 起草通过不等于发布成功 |

[完整中文交付](examples/worked-example.zh-CN.md) · [可读卡片 JSON](examples/founder-cards.zh-CN.json) · [英文独立配图](assets/founder-case/preview.en.png)

## 案例与判断依据

示例作者原来习惯列出自己的服务能力，后来决定先问对方的具体卡点。我们选择写“判断过程”，因为素材能支撑这个变化；不写“新方法带来更多成交”，因为没有结果数据。

读者获得的动作是：删掉自己业务介绍里的服务名称，检查是否仍能看懂帮谁、处理什么问题、凭什么做决定。这个动作让正文具有使用价值，也让作者的专业判断自然显现。

真实账号复盘可参考[数据复盘示例](examples/data-review.zh-CN.md)，其中数据有各自来源和时间范围，不能套用成新账号的效果预测。[产品反馈例子](examples/product-feedback.zh-CN.md)保留作为另一类素材参考。

## 验收标准

- [ ] 第一屏说清读者能获得什么，正文确实兑现。
- [ ] 第一人称经历、引语和数字都有允许使用的来源；脱敏后仍不可识别客户。
- [ ] 不把做法改变、相关性或单篇表现写成因果结论。
- [ ] 正文是完整草稿；卡片 JSON、实际图片和发布状态分开标明。
- [ ] 导出图片逐张检查可读性、溢出和中英文对应；平台限制在实际编辑器核验。
- [ ] 需要发布时另有授权，提交后以笔记 ID、时间和可见状态回读；未知状态不重复提交。

## 包内工具与下一步

[工作流](SKILL.md) · [选题与内容支柱](references/01-pillars-and-topics.md) · [卡片规格](references/02-card-specs.md) · [标题与封面](references/03-titles-and-covers.md) · [复盘口径](references/04-metrics-and-review.md) · [发布前检查](references/pre-publish-gates.md) · [故障恢复](references/05-publishing-and-verification.md) · [版本记录](CHANGELOG.md)

需要月度跨平台方案 → [AI 内容运营](../gr-ai-content-ops/README.zh-CN.md)；需要更像自己的语气 → [文风校准](../gr-brand-voice-calibration/README.zh-CN.md)。

如果这个工作流帮到了你，欢迎 [Star](https://github.com/Gingiris-1031/gingiris-skills)、提交具体反馈，或分享经过授权的使用案例。[Gingiris](https://gingiris.com) · [MIT](../../LICENSE)
