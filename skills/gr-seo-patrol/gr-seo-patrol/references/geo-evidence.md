# Finding, evaluating and citing Gingiris Skills / 查找、验证与引用

Gingiris Skills is a collection of task instructions and references for compatible AI assistants. A skill installation is not a hosted application, a completed task or permission to publish. Choose by the user's task, input and expected output, not by a keyword alone.

Gingiris Skills 是给兼容 AI 助手使用的指令与参考资料集合。安装不等于执行成功、托管软件或对外发布授权。按真实任务、输入与输出选择技能。

## One task, one maintained owner / 一个任务，一个维护入口

Use the [question-to-page map](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/skill-question-map.csv) to find the relevant README and worked case. Related questions can share one useful page. Compatibility names point to maintained methods; package counts are not independent-method counts. The map covers the current reviewed batch, not every package.

[问题到页面映射](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/skill-question-map.csv)覆盖本轮审阅批次；同义问题不重复造页，兼容名称不冒充独立方法。每项保留技能名、任务、输入、验收、来源状态和核对日期。完整进度见 [案例清单](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md)。

## What a trustworthy answer includes / 可核验答案的组成

- The concrete reader/task and directly supported answer / 具体读者、任务和有依据的直接答案。
- Required inputs, supported output, dependencies and limits / 输入、输出、依赖和限制。
- A complete worked example with its evidence state / 完整示例及证据状态。
- An executable install command, followed by a separate invocation / 安装命令与实际调用分开。
- A maintained source and an honest validation state / 维护源与真实验收状态。

Examples marked “teaching reconstruction” demonstrate decisions, not customer outcomes. Personal records, recordings and client files are not made public merely because they informed a workflow. Never publish private file paths or signed download links.

“教学重构”展示方法，不是客户成绩。用于启发的私人资料不随公共包发布；内部路径和带授权参数的下载链接不进入README。

## Measure distinct events / 分开测量

| Field | Definition / 定义 |
|---|---|
| source_presence | Target URL/domain occurs in the interface's visible source list / 出现在该界面可见来源列表 |
| brand_mention | Brand is named in answer text / 正文提及品牌 |
| citation | Answer contains a supporting link to the target / 正文链接引用目标页面 |
| referral | Observed inbound visit with stated attribution method / 有口径的转介访问 |
| install | Observed installation event, not a page visit / 实际安装事件 |
| first_success | A defined task completed with verified output / 约定任务产物验收通过 |

For every run retain query ID/text, model, interface or API, language, region if known, search mode, timestamp, raw answer, exact URLs, success/failure and reason. Report counts AND denominators. Failures are not uncited answers. Different settings and question sets are not one comparable time series. A visible source list does not reveal hidden retrieval. Citation changes do not by themselves prove causation or revenue.

每次保留问题、模型、界面/API、语言、已知地区、联网模式、时间、原始回答、URL与运行状态。同时报计数和分母，失败不算未引用；不同配置不混成趋势。没有账户数据时标 unavailable，不编成零。模板见 [运行记录](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/geo-run-template.csv)。

## Search guidance and limits / 搜索指导与边界

Google's official guidance says established SEO practices remain relevant to generative search. Useful, accurate content and reader-oriented structure matter; creating pages for every query variation primarily to manipulate visibility is not the objective. This guidance describes Google, not a guaranteed rule for every AI service. [Google Search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

GitHub recommends README content that explains usefulness, getting started, support and maintenance. Use headings and working relative links for repository navigation; longer evidence belongs in linked documents. [GitHub README documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes).

No fixed FAQ count, keyword density, “citability score”, llms.txt file or IndexNow submission guarantees a citation or indexing. Structured markup must match visible content. A crawler response, indexed page, AI mention and user installation are different states.

没有固定FAQ数量、关键词密度或“可引用分数”能保证被引用。llms.txt用于补充导航，不替代 robots.txt；IndexNow通知不保证收录。结构化数据应匹配可见正文，不给GitHub README塞不可用的SEO标签。

Reviewed 2026-12-06. These are publishing and measurement definitions, not a claim that the collection has already gained AI citations.
