# 用户访谈与需求验收

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

将访谈中的原始观察转为可验证需求、优先级与回访验收。

## 开始使用

此安装方式需要 Node.js/npm，以及支持 Skills 的 Agent。安装时选择你实际使用的助手。

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-user-interview
```

然后向助手提出任务：

```text
请使用 gr-user-interview。复盘这五次访谈，把实际替代流程与功能建议分开，定义一个可在回访中验收的改动。
```

**准备材料：** 当前决策、目标样本、原始记录、真实任务和后续验证条件。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 样本筛选与提纲。
- 证据合成。
- 需求与验收卡。
- 回访计划。

## 输出示例

*以下是示意内容，不是客户业绩。*

| 观察到的任务 | 候选需求 | 验收条件 |
|---|---|---|
| 用户导出表格来比较两个分群 | 在产品内保留双分群比较能力 | 用户无需导出即可完成这次比较 |

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [cold-start-decision-card.md](references/cold-start-decision-card.md)
- [interview-recovery.md](references/interview-recovery.md)
- [research-to-acceptance.md](references/research-to-acceptance.md)
- [templates.md](references/templates.md)

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 相关技能

- [用户研究与冷启动运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-user-interview/README.zh-CN.md)
- [竞品分析执行入口](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor/README.zh-CN.md)
- [OPC 服务与试单验证](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-opc-service-validation/README.zh-CN.md)

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
