<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# X 与社媒账号运营

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

连接有来源的草稿、获授权发布检查与账号数据复盘。

## 1. 适用场景

某虚构创始人提供产品笔记：一次小型可用性测试中，有参与者找不到导出入口。按钮名称已经修改，但尚未复测。任务是准备一条草稿，不是发布。

适用于账号运营流程；单次起草不需要发布凭据，也不会自动创建定时任务。

## 2. 输入与调用

**准备素材：** 目标账号、素材、语言、格式、授权范围和需要分析的时间窗

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-twitter-agent-ops
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 gingiris-twitter-agent-ops. 把给定观察写成一条简短 X 草稿，核对事实，给出保护隐私的配图说明，并准备一条回答“改完有效吗”的回复。仅起草。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-twitter-agent-ops
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 审阅草稿；媒体就绪检查；获授权时的发布回执；复盘与异常恢复记录

> “五位测试者里，有三位需要提示才能找到导出。我们把‘更多’改成了‘导出 CSV’，但还没复测。”数字明确标为教学数据，不包装成转化胜利。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

一条有用观察本身就足够成文。具体表达不需要捏造成功指标，也不需要暴露参与者身份。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

正文独立可读；每个数字有可披露来源；复测前不暗示效果；发送前核对当前加权长度；不伪造发布回执。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [three-platform-visual-publishing.md](references/three-platform-visual-publishing.md)
- [voice-and-format.md](references/voice-and-format.md)

- [文章转社媒草稿](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) — 把已有文章改为适合目标平台的社媒草稿，保留事实归属、来源和作者声音。
- [个人与品牌文风校准](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) — 以本人原文、原话和亲手修改为依据，提炼能复用、可试写验证的文风指南。
- [AI 内容运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
