<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# B2B 增长策略

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

先诊断定价、买家紧迫性与产品采用，再选择产品驱动或销售驱动路径。

## 1. 适用场景

某虚构团队自述试用增加、付费账号数不变，准备打折。目前只有一组分群导出，无法核实这个趋势。支持记录提示首次导入数据可能是卡点。

这是增长路径诊断；预测或定价建议不能证明客户愿意付费。

## 2. 输入与调用

**准备素材：** 买家、价格、销售周期、激活与留存证据

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-b2b-growth
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 gingiris-b2b-growth. 团队自述试用增加、付费账号数不变。请用给定分群诊断首次激活卡点，比较自助路径与可选的首次导入辅导实验；不要从单组分群推断收入或趋势。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-b2b-growth
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 瓶颈诊断、PLG/SLG 取舍、定价问题、下一步实验

> 教学分群：40 次试用 → 12 次导入 → 8 份首报 → 4 个付费账号。先诊断导入缺口，测试自选激活辅导，并记录支持成本。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

还没看清激活就降价，可能掩盖产品任务未完成的问题。一次可选择的辅导能测试具体卡点，同时保持定价和用户自主选择。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

复算各项分母；定义试用年龄；标出渠道缺口；区分付费账号与收入；实际执行证据出现前将方案标为未运行。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [deal-execution.md](references/deal-execution.md)
- [podcast-evidence.md](references/podcast-evidence.md)

- [B2B 增长与首单诊断](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth) — 找出首单受阻的买家、定价、交付或激活问题，选择下一步验证。
- [PLG 测量与激活](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) — 先验证 Web 或 CLI 使用数据，再判断自助激活与定价改动。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
