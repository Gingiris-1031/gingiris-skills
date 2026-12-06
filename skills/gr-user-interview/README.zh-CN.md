<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# 用户访谈与需求验收

[English](README.md) · [技能目录](https://tools.gingiris.com/skills/zh/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gr-user-interview)

**把访谈观察转成可复测的需求交接。** 输入：原始笔记、任务、参与者范围、主持人干预与待决策问题。 交付：下方完整案例中的成稿、表格或行动卡，并附判断依据和验收方式。

## 适用场景

当你需要“把访谈观察转成可复测的需求交接”时使用。它交付具体任务成果，所需账号、数据与工具仍由运行环境提供。先看案例中的输入是否与你相近；不要把示例数字当行业基准。



## 输入与调用

准备：原始笔记、任务、参与者范围、主持人干预与待决策问题。

在终端安装，需要 Node.js/npm、网络及支持 Skills 的助手：

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-user-interview
```

按提示选择助手。默认当前项目，`-g`为用户级；`-y`接受npm下载提示，不代替技能选择。安装后在对话中调用：

```text
使用 gr-user-interview。根据案例的三条观察，区分问题和方案，给一张需求卡、复测任务及回访草稿。不要联系参与者。
实际使用时，把教学素材替换成你有权限提供的真实材料。
```

已有上下文直接复用，缺关键证据时只追问影响决定的字段。安装成功不等于完成任务；未发现技能时检查助手、目录和会话加载状态。

<details><summary>浏览与临时试用</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-user-interview
```

浏览不安装；临时试用输出prompt，可能下载参考文件到临时目录。还需把prompt和素材交给助手，远端助手不能读本机路径时需另提供文件。

</details>

## 完整交付预览

以下是案例的一部分，用于快速判断交付粒度；完整内容见链接。


问题：首次看到结果页的人可能无法识别导出入口。证据 O1/O3；反例 O2 表明并非所有人都受阻。当前只观察三人，不报告总体发生率。

受阻价值：无法拿走已生成的报告。类别：核心任务的可发现性。优先级：先于增加新的导出格式，因为现有功能尚有找不到的证据；仍需产品负责人确认资源。

候选方案 A：把导出动作显式展示；B：保留菜单但修改标签。没有证据证明哪个更好。拟由设计负责人给两版原型，研究负责人安排复测；角色待团队指派，不冒充实际承诺。


[查看完整输入、交付与判断依据](examples/worked-example.zh-CN.md) · [网站案例](https://tools.gingiris.com/zh/skills/examples/gr-user-interview/)

## 案例与判断依据

本例所有人物、产品、输入和数字均为教学重构，非客户业绩。用于展示交付与判断，不是已执行的真实运营。 案例逐步展示：输入能支持什么、哪些结论仍未知、为什么选择当前动作。可复用结构与判断方法，不复制成自己的历史成果。

## 验收标准

- 原始观察与解法分开；保留反例与帮助状态；任务不提示按钮；回访未冒充已发送。
- 所有新增事实能回到来源；未知不填零，拟议动作不写成已完成。
- 真正交付可读草稿或可操作表格；局部预览、规划与真实执行明确区分。
- 如果需要外部工具，报告实际访问状态；没有凭证仍可完成不依赖账号的部分。
- 公开发布、联系他人和账户写入按实际授权执行，结果另行回读。

## 常见问题

**装好就会自动执行吗？** 不会。安装提供指令和参考，仍需向助手提出任务并提供材料。

**案例可以直接用吗？** 可用来练习，不能把教学人物、数据或经历写成自己的真实成果。

**能保证排名、引用或增长吗？** 不能。文档完整和工具可用只是前提；结果需要独立测量。

## 包内说明与相关入口

[SKILL.md](SKILL.md) · [cold-start-decision-card](references/cold-start-decision-card.md) · [templates](references/templates.md) · [research-to-acceptance](references/research-to-acceptance.md) · [interview-recovery](references/interview-recovery.md)

[案例与完成进度](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [引用与GEO口径](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

觉得有帮助，欢迎 [Star](https://github.com/Gingiris-1031/gingiris-skills) 或提交具体使用反馈。[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
