<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# AI 内容运营

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。

## 1. 适用场景

某虚构语音助手团队每周可投入六小时做内容。目标读者是准备前台接待试点的运营负责人。产品团队能演示需求记录，但尚未逐一验证人工接管集成。内容需要帮助买家定义试点，不能编造产品能力。

如果已有完整文章，只需转成不同平台文案，可以选择文章转社媒工作流。

## 2. 输入与调用

**准备素材：** 产品网址、竞品网址、目标读者、期望行动、素材和每周工时

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-ai-content-ops
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 gr-ai-content-ops. 依据给定买家问题，并将任务演示作为格式参考，写一篇完整博客、一条 LinkedIn 原生草稿，以及每周六小时以内的四周计划，标出尚缺的产品和搜索证据。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-ai-content-ops
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 受众与角度简报；SEO/GEO 页面意图；完整草稿；配图说明；排期与复盘台账

> 一个买家问题 → 完整接管指南、LinkedIn 原生草稿、配图说明与四周计划。案例包含完整正文，不只是选题标题。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

博客给读者一个可以使用的决策工具；社媒先讲清具体矛盾，再引导阅读。月度计划围绕同一个问题复用素材，同时为真实读者反馈留出空间。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

完整正文回答标题承诺的问题；不宣称虚构集成能力；关键词需求仍标为假设；CTA对应买家任务；每周安排符合投入约束并有可观察的复核信号。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [audience-first.md](references/audience-first.md)
- [channels.md](references/channels.md)
- [competitor-content.md](references/competitor-content.md)
- [delivery.md](references/delivery.md)

- [竞品研究与决策](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) — 按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。
- [文章转社媒草稿](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) — 把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。
- [个人与品牌文风校准](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) — 以本人原文、原话和亲手修改为依据，提炼能复用、可试写验证的文风指南。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
