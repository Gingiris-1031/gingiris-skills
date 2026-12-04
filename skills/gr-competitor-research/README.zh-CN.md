<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 竞品研究与决策

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

按买方、阶段和商业模式选择对标，用带日期的证据支持一次有边界的实验。

## 1. 适用场景

某虚构开发者工具想借鉴成熟竞品的发布策略。手上有一篇早期入门教程、今天的客户 Logo 页和一张没有时间口径的流量图。要决定的是先做哪份内容，不是谁的声量最大。

先选定决策问题和时间窗口；公司简介不等于早期获客路径还原。

## 2. 输入与调用

**准备素材：** 我方产品、买方、市场、阶段、要做的决定、竞品网址和研究上限

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s competitor-research-playbook
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 competitor-research-playbook. 对照一个相关竞品最早可得的内容，研究我们发布阶段的 SaaS；区分事实与推断，提出本周能执行的测试。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@competitor-research-playbook
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 对标理由；历史时间线；证据表；反证；我方行动卡

> 早期入门教程 → 借鉴可运行任务的表达。当前客户 Logo → 不推断早期付费。下一步实验 → 请有相同任务的开发者运行教程。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

可以迁移的是用户任务和证明方式，不是竞品的规模。反证和缺失证据会改变最终内容选择。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

实际观察必须有原始 URL、日期和范围；区分 Logo、使用与付费；交付来源表、一条被否定的推断和一个团队能执行的实验。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [decision-review.md](references/decision-review.md)
- [early-customer-evidence.md](references/early-customer-evidence.md)
- [history.md](references/history.md)
- [podcast-evidence.md](references/podcast-evidence.md)

- [竞品分析执行入口](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) — 执行聚焦的竞品扫描，把发现交接为用户假设和下一步决策。
- [开源增长渠道归因](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution) — 用公开证据还原仓库增长阶段与代表内容，并明确渠道归因的限度。
- [AI 内容运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
