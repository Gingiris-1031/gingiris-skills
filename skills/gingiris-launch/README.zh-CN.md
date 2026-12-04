<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 产品发布策略

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

选择与买家匹配的发布路径，再安排准备、交付和激活跟进。

## 1. 适用场景

某虚构开发者工具可以生成样例报告。团队已有漂亮的宣传文案，却没做过从零安装测试，也没有明确的支持负责人。准备窗口为一周。

负责发布准备与分发安排，不承诺平台排名，也不自动授权对外发帖。

## 2. 输入与调用

**准备素材：** 产品、受众、就绪度、发布窗口、资源

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-launch
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 gingiris-launch. 给开发者工具制定发布计划，判断是否适合 Product Hunt，定义注册后的首次有效动作。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-launch
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 渠道决策、准备时间线、发布素材、激活跟进

> 一周发布计划：从零运行测试 → 任务型 README 与发布稿 → 一个相关社区 → 复盘首次完成与阻塞。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

发布讲的是产品当下能演示的任务。先看就绪度与受众匹配，再安排分发，不预设平台榜单结果。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

他人能完成样例；链接有效；承诺对应当前版本；对外发布另有授权；复盘区分触达与使用。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [podcast-evidence.md](references/podcast-evidence.md)

- [Product Hunt 执行清单](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ph-launch) — 把 Product Hunt 发布准备转成有负责人和验收条件的执行清单。
- [GTM 定位与渠道规划](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/go-to-market-playbook) — 明确买家、替代方案与产品差异，形成定位和渠道实验计划。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
