<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# SEO/GEO Agent 迁移说明

[English](README.md) · [全部技能](https://github.com/Gingiris-1031/gingiris-skills)

**兼容或迁移入口。** 新安装请使用 [gingiris-seo-geo-agent](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-seo-geo-agent)。此包保留已有安装名称，不代表另一套独立方法。

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-seo-geo-agent
```

使用方式、示例与材料见推荐包的 README。现有用户可先查看本包的 [SKILL.md](SKILL.md) 再迁移。

[支持与许可](https://github.com/Gingiris-1031/gingiris-skills#support)

喜欢这份技能？欢迎在 [GitHub 点个 Star](https://github.com/Gingiris-1031/gingiris-skills)，也可以把使用反馈提到 Issues，帮助我们继续改进。

[浏览全部技能](https://tools.gingiris.com/skills/) · [Gingiris 官网](https://gingiris.com)


## 浏览、试用和安装

需要 Node.js/npm、网络连接，以及能读取 Skills 的 AI 助手。以下命令在终端运行；业务任务在助手对话框里提出。

**先看有哪些技能（不安装）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
```

2026-12-03 用 CLI 1.10.0 实测显示 `Found 66 skills` 和各项描述；数量会随仓库变化。`skills list` 查看的是已安装项，含义不同。

**先试一次（无需正式安装）：**

```bash
npx -y skills use Gingiris-1031/gingiris-skills@gr-seo-geo-agent
```

命令输出 prompt，并可能将参考文件下载到临时目录。把 prompt 和你的任务、素材一起交给助手；命令本身不会替你完成业务任务。远程助手无法读取本机临时路径时，需要另行提供它要读取的参考文件。

**长期使用（只安装本技能）：**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-seo-geo-agent
```

按提示选择助手，默认安装到当前项目；加 `-g` 才是用户级安装。这里 `npx -y` 只跳过 npm 下载确认，不代表跳过技能安装选项。不要为试一个技能选择安装全部。

安装后在助手中明确说“请使用 gr-seo-geo-agent”，附上下面的实际任务示例。若助手未发现技能，检查所选助手与项目位置，按该助手说明重新加载会话。
