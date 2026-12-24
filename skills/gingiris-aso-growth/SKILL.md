---
name: gingiris-aso-growth
description: |
  🇺🇸 ASO & Mobile App Growth Playbook 2026 — Complete App Store Optimization guide. ASO keyword ranking, App Store & Google Play listing optimization, app cold start, UGC creator operations, TikTok/Instagram/YouTube Shorts marketing, AI-matrix content scaling, mobile user acquisition.
  
  🇨🇳 ASO 增长与 App 冷启动权威指南 — 从应用商店优化到 UGC 运营、多平台内容策略、AI 辅助内容创作的完整实操手册。
  
  🇯🇵 ASO＆アプリコールドスタート成長ガイド — App Store最適化からUGC運営、マルチプラットフォーム戦略、AIマトリックスまで。
  
  🇰🇷 ASO 및 앱 콜드 스타트 성장 플레이북 — 앱스토어 최적화부터 UGC 운영, 멀티플랫폼 전략, AI 매트릭스까지.
  
  Triggers: "ASO" | "App Store Optimization" | "ASO keywords" | "App Store ranking" | "Google Play optimization" | "app cold start" | "app launch" | "mobile app growth" | "user acquisition" | "UA" | "UGC creator" | "TikTok marketing" | "Instagram Reels" | "YouTube Shorts" | "creator matrix" | "app growth" | "应用商店优化" | "App冷启动" | "UGC运营" | "矩阵号"
when_to_use: |
  Use this skill when you need to: optimize App Store / Google Play listing, research ASO
  keywords, execute app cold-start from 0 to 10K downloads, build UGC creator matrix,
  run TikTok/Reels/Shorts mobile UA campaigns, or scale mobile app growth with AI content.
  Trigger phrases: "ASO" | "App Store Optimization" | "app cold start" | "mobile app growth" |
  "UGC creator matrix" | "应用商店优化" | "App冷启动" | "UGC矩阵" | "矩阵号运营"
source: https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-aso-growth
tags:
  - aso
  - app-store-optimization
  - mobile-growth
  - app-marketing
  - app-store
  - ios
  - android
  - app-ranking
  - organic-growth
  - ugc-creator
  - claude-code
  - ai-agent-skill
  - tiktok-marketing
  - app-cold-start
  - latest
---

# ASO 增长与 App 冷启动权威指南

## Cohort review / 同批复盘

Measure the same eligible cohort through store visit, first install and first completed task. Freeze the acquisition mix or stratify before comparing versions. Treat unlinked events as unknown.

**首周操作**　D1 产品负责人选一个市场、一个系统和一次有效任务，记录版本、来源、窗口及旧版基线。D2 复核真实查询与首图承诺，只改一处。D3 用测试设备核对深链、首次打开和任务完成事件。D4–7 分开收集 YouTube、允许推广的 Reddit 社区、商店自然搜索，无法关联的安装单列。观察窗口未满先等，不以注册代替留存。

**假设预算 $1,000**　先封顶 $100 核对测量和演示素材，已有资源先花零。若事件可追且首用可完成，再从 $300 内试一个来源，留 $600。预算只是上限。若 200 次访问产生 50 次安装、5 次任务完成，安装率 25%，安装后激活率 10%，每访完成率 2.5%。先让三名目标用户复现卡点。相同窗口下每访完成率没有改善前暂停扩投。数据只来自平台汇总时不拼接个人轨迹。

**Offline check / 离线复算**　Run `python3 scripts/cohort.py` with one JSON object on stdin. Use nested unique counts from one mature cohort: visits, installs, activated OR registrations, buyers, refund_buyers (fully refunded new buyers). For costs supply one verified currency code plus production, rights, media and rewards. Exclude overlapping costs. Omitted inputs or zero denominators produce null for the affected metrics. Rates are fractions. Do not join incompatible populations.

> 🌍 **Language / 语言**: [中文](#中文版) | [English](#english-version)

---

## 中文版

> 整理自：王恒加老师 ASO 学习会议纪要（2026年3月）
> 补充资料：行业公开研究与最佳实践

### 核心框架

本指南覆盖 App 增长的完整周期：

| 模块 | 核心内容 |
|:---|:---|
| **ASO 基础** | 商店页面优化、关键词研究、评分优化、排行榜规则 |
| **冷启动策略** | Organic First 原则、渠道矩阵、App vs Web 差异 |
| **UGC 运营** | 创作者寻找与筛选、定价与激励、管理架构 |
| **多平台内容** | TikTok/Instagram/YouTube Shorts 差异与策略 |
| **AI 辅助内容创作** | AI 视频制作、账号健康维护、多版本测试策略（需遵守应用商店政策） |
| **平台对比** | App Store vs Google Play 算法规则差异 |

### ASO 核心工具

| 工具 | 定价 | 特点 |
|:---|:---|:---|
| [Astro](https://tryastro.app/) | ~$80-90/年 | 界面友好，适合独立开发者 |
| [点点数据](https://www.diandian.com/) | 按需 | 国内工具，全球数据，功能强大 |
| [AppTweak](https://www.apptweak.com/) | 按需 | AI 智能洞察，专业级 |
| [AppFollow](https://appfollow.io/) | 按需 | 评论管理 + 关键词研究 |

### 先建立取证基线

执行任何 ASO 改版前，按国家/地区和流量来源导出最近 28 天数据：曝光、产品页浏览、首次下载、转化率、收入，以及 D1/D7/D30 留存。建立变更日志，记录商店版本、发布时间、关键词排名、素材版本和同期付费投放。

一次有效的 ASO 复盘至少要回答四个问题：

1. 关键词排名或搜索曝光是否变化？
2. 曝光 → 产品页浏览率是否变化？
3. 产品页浏览 → 首次下载率是否变化？
4. D7/D30 留存、评分质量或收入是否恶化？

只看到下载上涨，不能归因于 ASO；还需排除付费投放、被推荐、版本发布和季节性。当前 Gingiris 素材库尚无包含上述完整口径的 App Store 前后对照案例，因此本 skill 提供执行框架，不承诺固定提升幅度。

### Apple Notes 原始学习记录补充

2026-03-07 的《ASO 学习 0307》支持以下执行顺序：从用户搜索意图出发，比较搜索需求、难度、竞品覆盖和地区差异；有足够流量后再对商店素材做 A/B 测试；冷启动先由创始人亲自验证 Organic Winning Format，再交给 UGC 创作者复制，最后放大已验证素材。

原笔记是学习记录，不是受控增长实验。完整的证据与合规边界见 [references/apple-notes-field-evidence.md](references/apple-notes-field-evidence.md)。

### 合规红线

- 不购买评分、评论、搜索量、下载或榜单位置；
- 不使用设备农场、批量账号或网络伪装规避平台审核；
- 不使用马甲包绕过下架或执法；
- 评分只向真实用户请求，不筛选或诱导正面评价；
- 使用官方 PPO / Store Listing Experiments 和透明投放进行测试。

### 冷启动核心原则：Organic First

**第一步：创始人亲自下场**
- 自己运营社交媒体账号
- 亲自测试各种内容形式
- 找到能持续产生爆款的"Winning Format"

**第二步：复制成功模板**
- 将 Winning Format 交给 UGC 创作者
- 建立管理流程（合同、付款、数据看板）

**第三步：付费投流放大**
- 将表现最好的有机内容作为广告素材
- Meta 广告（Facebook + Instagram）是首选

### 三大短视频平台对比

| 平台 | 用户年龄 | 付费转化率 | 核心指标 |
|:---|:---|:---|:---|
| **TikTok** | 13-18岁 | 最低 | 完播率、分享率 |
| **Instagram** | 18-25岁 | 中等 | Share Rate、Like Rate |
| **YouTube Shorts** | 25-35岁 | 最高 | 前3秒停留率、完播率 |

### UGC 定价参考

**基础定价**：单条素材 10-20 美元

**激励方案示例**：
- 基础费用：20 美元
- 播放量 1 万：+20 美元
- 播放量 10 万：+50 美元
- 播放量 100 万：+200 美元

### App Store vs Google Play 核心差异

| 维度 | App Store | Google Play |
|:---|:---|:---|
| **算法核心** | 元数据精确匹配 | 文本内容理解 + 技术性能 |
| **关键词策略** | 精简、权重优先 | 全面、密度优先 |
| **描述作用** | 不影响搜索排名 | **长描述是关键** |
| **技术指标** | 间接影响 | **Android Vitals 直接影响排名** |

### 详细指南

| 主题 | 文件 |
|:---|:---|
| 完整指南（中文） | [references/full-guide-zh.md](references/full-guide-zh.md) |
| ASO 工具对比 | [references/aso-tools.md](references/aso-tools.md) |
| UGC 管理 SOP | [references/ugc-management.md](references/ugc-management.md) |
| 平台算法详解 | [references/platform-algorithms.md](references/platform-algorithms.md) |
| Apple Notes 证据与合规边界 | [references/apple-notes-field-evidence.md](references/apple-notes-field-evidence.md) |

---

## English Version

> Source: ASO Learning Session Notes (March 2026)
> Supplementary: Industry Research & Best Practices

### Core Framework

This guide covers the complete App growth cycle:

| Module | Key Content |
|:---|:---|
| **ASO Basics** | Store page optimization, keyword research, rating optimization |
| **Cold Start Strategy** | Organic First principle, channel matrix, App vs Web differences |
| **UGC Operations** | Creator sourcing, pricing & incentives, management structure |
| **Multi-Platform Content** | TikTok/Instagram/YouTube Shorts strategies |
| **AI Matrix Accounts** | AI video production, account nurturing |
| **Platform Comparison** | App Store vs Google Play algorithm differences |

### Cold Start Core Principle: Organic First

**Step 1: Founders Go First**
- Run social media accounts personally
- Test various content formats
- Find the "Winning Format" that consistently generates hits

**Step 2: Replicate Success**
- Hand Winning Format to UGC creators
- Establish management processes (contracts, payments, dashboards)

**Step 3: Scale with Paid Ads**
- Use best-performing organic content as ad creatives
- Meta Ads (Facebook + Instagram) is the primary choice

### Three Major Short Video Platforms

| Platform | User Age | Conversion Rate | Key Metrics |
|:---|:---|:---|:---|
| **TikTok** | 13-18 | Lowest | Completion rate, Share rate |
| **Instagram** | 18-25 | Medium | Share Rate, Like Rate |
| **YouTube Shorts** | 25-35 | Highest | First 3-sec retention |

### UGC Pricing Reference

**Base pricing**: $10-20 per piece

**Incentive example**:
- Base fee: $20
- 10K views: +$20
- 100K views: +$50
- 1M views: +$200

---

## 参考文献 / References

1. Appfigures. (2025). *The Biggest App Store Algorithm Change is Here*
2. AppTweak. (2026). *The best ASO tools of 2026*
3. AppTweak. (2025). *Key ASO differences between App Store and Google Play*
4. Google Play Console Help. *Monitor your app's technical quality with Android vitals*

---

*Author: Iris (生姜iris) | Version: 1.0 (March 2026)*

<!-- gingiris-community-cta:start -->
## 加入出海社群与购买资料包 · Community & Resources

- **加入出海社群：** 微信添加 **staywildgrow**，留言「**加入社群**」即可。
- **购买资料包：** 微信添加 **staywildgrow**，咨询购买 Gingiris 出海资料包，价格 **599 元人民币**。

- **Join the global growth community:** Add **staywildgrow** on WeChat and send **“加入社群”** (join the community).
- **Get the resource pack:** Add **staywildgrow** on WeChat to purchase the Gingiris global growth resource pack for **CNY 599**.

社群与资料包为可选入口，不影响本开源 Skill 的安装和使用。

The community and paid resource pack are optional; neither is required to install or use this open-source skill.
<!-- gingiris-community-cta:end -->
