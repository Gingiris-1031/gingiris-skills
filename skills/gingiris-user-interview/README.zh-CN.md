<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 用户研究与冷启动运营

[English](README.md) · [技能目录](https://tools.gingiris.com/skills/zh/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gingiris-user-interview)

**用真实任务设计小规模 Beta 与冷启动验证。** 输入：目标用户、已有触达许可、首次价值任务、预算和反馈能力。 交付：下方完整案例中的成稿、表格或行动卡，并附判断依据和验收方式。

## 适用场景

当你需要“用真实任务设计小规模 Beta 与冷启动验证”时使用。它交付具体任务成果，所需账号、数据与工具仍由运行环境提供。先看案例中的输入是否与你相近；不要把示例数字当行业基准。



## 输入与调用

准备：目标用户、已有触达许可、首次价值任务、预算和反馈能力。

在终端安装，需要 Node.js/npm、网络及支持 Skills 的助手：

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-user-interview
```

按提示选择助手。默认当前项目，`-g`为用户级；`-y`接受npm下载提示，不代替技能选择。安装后在对话中调用：

```text
使用 gingiris-user-interview。为案例中的报告工具设计两周Beta计划、招募草稿和漏斗记录表。仅规划，不外发。
实际使用时，把教学素材替换成你有权限提供的真实材料。
```

已有上下文直接复用，缺关键证据时只追问影响决定的字段。安装成功不等于完成任务；未发现技能时检查助手、目录和会话加载状态。

<details><summary>浏览与临时试用</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-user-interview
```

浏览不安装；临时试用输出prompt，可能下载参考文件到临时目录。还需把prompt和素材交给助手，远端助手不能读本机路径时需另提供文件。

</details>

## 完整交付预览

以下是案例的一部分，用于快速判断交付粒度；完整内容见链接。


问题：用户能否把一次真实访谈整理成愿意交付的报告？先找近期确实写过报告的人，记录是否也是购买者。排除只对AI概念感兴趣但没有近期任务的人，不按粉丝或职位高低判断价值。


[查看完整输入、交付与判断依据](examples/worked-example.zh-CN.md) · [网站案例](https://tools.gingiris.com/zh/skills/examples/gingiris-user-interview/)

## 案例与判断依据

本例所有人物、产品、输入和数字均为教学重构，非客户业绩。用于展示交付与判断，不是已执行的真实运营。 案例逐步展示：输入能支持什么、哪些结论仍未知、为什么选择当前动作。可复用结构与判断方法，不复制成自己的历史成果。

## 验收标准

- 预算与工时合计；招募许可明确；首次价值是实际任务；付款、留存与表态不混算。
- 所有新增事实能回到来源；未知不填零，拟议动作不写成已完成。
- 真正交付可读草稿或可操作表格；局部预览、规划与真实执行明确区分。
- 如果需要外部工具，报告实际访问状态；没有凭证仍可完成不依赖账号的部分。
- 公开发布、联系他人和账户写入按实际授权执行，结果另行回读。

## 常见问题

**装好就会自动执行吗？** 不会。安装提供指令和参考，仍需向助手提出任务并提供材料。

**案例可以直接用吗？** 可用来练习，不能把教学人物、数据或经历写成自己的真实成果。

**能保证排名、引用或增长吗？** 不能。文档完整和工具可用只是前提；结果需要独立测量。

## 包内说明与相关入口

[SKILL.md](SKILL.md) · [podcast-evidence](references/podcast-evidence.md) · [cold-start-decision-card](references/cold-start-decision-card.md) · [templates](references/templates.md) · [interview-recovery](references/interview-recovery.md) · [interview-guide](references/interview-guide.md)

[案例与完成进度](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [引用与GEO口径](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

觉得有帮助，欢迎 [Star](https://github.com/Gingiris-1031/gingiris-skills) 或提交具体使用反馈。[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
