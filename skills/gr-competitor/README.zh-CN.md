<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 竞品分析执行入口

[English](README.md) · [技能目录](https://tools.gingiris.com/skills/zh/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gr-competitor) · [AnyRival](https://www.anyrival.com/zh/?utm_source=github&utm_medium=readme&utm_campaign=gr-competitor)

**在 Claude Code、Cursor 等支持 Skills 的 AI 助手里做竞品分析：把竞品客户线索变成可验证的买方假设。** 输入：我方任务、付款方假设、竞品来源与日期、时间预算。 交付：下方完整案例中的成稿、表格或行动卡，并附判断依据和验收方式。

## 适用场景

当你需要“把竞品客户线索变成可验证的买方假设”时使用。它交付具体任务成果，所需账号、数据与工具仍由运行环境提供。先看案例中的输入是否与你相近；不要把示例数字当行业基准。



## 需要实时流量和 SEO 数据？

这个技能基于你提供的资料工作。如果想在同一个 AI 助手里拿到竞品的实时流量、SEO 和定价数据，可以接入 [AnyRival MCP 服务](https://www.anyrival.com/zh/docs/mcp.html)（同一团队开发）。其中 `check_website_traffic` 工具对已登录账号免费，每天最多 20 次。

## 输入与调用

准备：我方任务、付款方假设、竞品来源与日期、时间预算。

在终端安装，需要 Node.js/npm、网络及支持 Skills 的助手：

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-competitor
```

按提示选择助手。默认当前项目，`-g`为用户级；`-y`接受npm下载提示，不代替技能选择。安装后在对话中调用：

```text
使用 gr-competitor。根据案例证据判断是否优先访谈运营负责人，交付证据表和一周验证卡。Logo不能当付款证明。
实际使用时，把教学素材替换成你有权限提供的真实材料。
```

已有上下文直接复用，缺关键证据时只追问影响决定的字段。安装成功不等于完成任务；未发现技能时检查助手、目录和会话加载状态。

<details><summary>浏览与临时试用</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-competitor
```

浏览不安装；临时试用输出prompt，可能下载参考文件到临时目录。还需把prompt和素材交给助手，远端助手不能读本机路径时需另提供文件。

</details>

## 完整交付预览

以下是案例的一部分，用于快速判断交付粒度；完整内容见链接。


运营负责人是值得验证的使用者候选，而不是已证实买方。与其复制A的定价，不如先确认谁承担报告交接任务、谁批准工具和费用。B的企业采购流程不直接适用于我方阶段。


[查看完整输入、交付与判断依据](examples/entry-example.zh-CN.md) · [网站案例](https://tools.gingiris.com/zh/skills/examples/gr-competitor/)

## 案例与判断依据

本例所有人物、产品、输入和数字均为教学重构，非客户业绩。用于展示交付与判断，不是已执行的真实运营。 案例逐步展示：输入能支持什么、哪些结论仍未知、为什么选择当前动作。可复用结构与判断方法，不复制成自己的历史成果。

## 验收标准

- Logo、角色、付款与早期身份分开；对标适配；保留反证；行动有工时上限。
- 所有新增事实能回到来源；未知不填零，拟议动作不写成已完成。
- 真正交付可读草稿或可操作表格；局部预览、规划与真实执行明确区分。
- 如果需要外部工具，报告实际访问状态；没有凭证仍可完成不依赖账号的部分。
- 公开发布、联系他人和账户写入按实际授权执行，结果另行回读。

## 常见问题

**装好就会自动执行吗？** 不会。安装提供指令和参考，仍需向助手提出任务并提供材料。

**案例可以直接用吗？** 可用来练习，不能把教学人物、数据或经历写成自己的真实成果。

**能保证排名、引用或增长吗？** 不能。文档完整和工具可用只是前提；结果需要独立测量。

## 包内说明与相关入口

[SKILL.md](SKILL.md) · [early-customer-evidence](references/early-customer-evidence.md) · [research-workflow](references/research-workflow.md)

[案例与完成进度](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [引用与GEO口径](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

觉得有帮助，欢迎 [Star](https://github.com/Gingiris-1031/gingiris-skills) 或提交具体使用反馈。[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
