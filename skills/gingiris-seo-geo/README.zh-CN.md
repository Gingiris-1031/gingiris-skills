<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# SEO 与 AI 搜索策略

[English](README.md) · [完整案例](examples/worked-example.zh-CN.md) · [全部技能](https://tools.gingiris.com/skills/zh/)

把买家的搜索问题映射到有用页面，制定可衡量的 SEO/GEO 改进计划。

## 1. 适用场景

某虚构报表产品反复收到“筛选后的报告能否导出”的问题。首页只提到支持导出，帮助页只说明按钮位置，新博客选题又准备重复同一答案。本周团队只能改一页。

具体抓取故障应交给技术巡检；这个 Skill 负责页面意图、证据与优先级。

## 2. 输入与调用

**准备素材：** 网站、产品证据、买家问题、目标市场、搜索数据

先带已有材料开始；让助手指出哪些证据缺失，再决定补充或明确标记假设。

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-seo-geo
```

在装有 Node.js/npm 的终端运行，按提示选择助手。然后在助手对话中发送任务：

```text
使用 gingiris-seo-geo. 导出问题已有帮助页，本周只能改一页。请将买家问题映射到已有页面，写出 CSV 部分正文，并列出未验证能力。
区分证据、假设与待核实项。交付可审阅成品，先不发布。
```

<details>
<summary>浏览、临时试用与安装排查</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-seo-geo
```

第一条列出主库技能；第二条输出 prompt，并可能下载参考文件到临时目录，不会自动完成任务。远程助手需要能访问这些材料。安装默认作用于当前项目，加 -g 为用户级；发现不了技能时，核对选择的助手、安装范围与是否需要重载会话。安装不等于连接平台账号或授予发布权限。

</details>

## 3. 完整交付预览

**交付内容：** 意图与页面映射、内容简报、技术优先级、引用证据检查

> 已有导出帮助页 → 经测试的 CSV 说明 → 样例导出入口。保留一个主页面，不承诺未验证的 PDF 能力。

这是明确标记的教学示例，不是客户成果。下方案例包含输入素材、完整交付和审阅标准。

[**阅读完整案例 →**](examples/worked-example.zh-CN.md)

## 4. 案例与判断依据

买家需要可执行的答案和可信测试。新建一个重复 URL 只会分散页面职责；一次样例导出也只能支持特定行为，不能证明所有格式与套餐。

案例同时展示应该采取的行动，以及不能得出的推断。可以把判断方法用于自己的证据，不能把虚构数字复制成真实主张。

## 5. 验收标准

确认已有主页面；复跑样例导出；删除未测试能力；检查可见内链与 canonical；在明确窗口后比较同口径页面与查询数据。

- 结果回答了本次决策问题，并包含实际交付，不只是待办清单。
- 事实可以追溯，未核实事项清楚可见。
- 实验、发布和排期在真实执行并回读前，仍标为建议。

[查看 Skill 实用验收指南](https://tools.gingiris.com/zh/guides/ai-agent-skill-evaluation/)

## 工作流文件与相关技能

- [SKILL.md](SKILL.md) — 实际执行指引
- [2c-adaptation.md](references/2c-adaptation.md)
- [comparison-pages.md](references/comparison-pages.md)
- [content-sop.md](references/content-sop.md)
- [geo-evidence-standard.md](references/geo-evidence-standard.md)

- [技术 SEO 巡检](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-seo-patrol) — 检查技术 SEO 与搜索数据，将异常定位到网址、证据和后续验收。
- [AI 搜索引用追踪](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-geo-cite) — 记录 AI 搜索中实际出现的引用，保留问题、引擎、时间与来源页。
- [AI 内容运营](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — 从受众真实问题与产品证据出发，形成有定位的选题、完整草稿和能执行的排期。

---

如果它帮你完成了实际任务， [欢迎给 Gingiris Skills 点个 Star](https://github.com/Gingiris-1031/gingiris-skills). 也欢迎在 Issue 分享任务、结果和缺失之处，请先移除私密材料。

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
