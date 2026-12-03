# 微信公众号内容工作流

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

将真实素材整理为经过审稿的中文文章、排版 HTML 和可回读的草稿交付。

## 开始使用

此安装方式需要 Node.js/npm，以及支持 Skills 的 Agent。安装时选择你实际使用的助手。

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-wechat-editorial
```

然后向助手提出任务：

```text
请使用 gr-wechat-editorial。用这些笔记写公众号文章，保留观点来源，交付本地审阅包，不正式发布。
```

**准备材料：** 素材、说话人、目标读者、文风参考、可公开范围和交付阶段。已有上下文可直接使用，影响交付的缺口再补充。

## 交付内容

- 文章 Markdown/HTML。
- 来源表。
- 审稿记录。
- 素材清单。
- 具备权限时的草稿回执。

## 包内材料

- [SKILL.md](SKILL.md)：工作流与执行说明。
- [provenance.md](references/provenance.md)
- [review-and-delivery.md](references/review-and-delivery.md)
- [templates.md](references/templates.md)
- [scripts/](scripts/)：运行辅助脚本前先检查依赖。

联网调研、私人数据读取与账号操作取决于助手的工具和已有授权。具体范围以本次任务为准。

## 相关技能

- [个人与品牌文风校准](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration/README.zh-CN.md)
- [AI 内容运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops/README.zh-CN.md)
- [文章转社媒草稿](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill/README.zh-CN.md)

[支持与反馈](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT 许可](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
