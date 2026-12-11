![Gingiris Skills — Make your next move. 把正在做的事，往前推一步。](docs/assets/gingiris-skills-hero.png)

# Gingiris Skills

### プロダクトの問いを、根拠のあるリサーチ・コンテンツ・成長の意思決定に変える。

AI エージェントと働く創業者とグロースチームのためのオープンソース・スキル集です。製品の背景と素材を渡し、目的に合ったワークフローを 1 つ選ぶと、競合ブリーフ、記事、ローンチ計画、検証できる実験案がまとまります。

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md)

[![MIT license](https://img.shields.io/badge/license-MIT-C0D696?labelColor=000000)](LICENSE) [![Hugging Face mirror](https://img.shields.io/badge/Hugging%20Face-mirror-B0D5DF?labelColor=000000)](https://huggingface.co/datasets/Gingiris/gingiris-skills) [![GitHub stars](https://img.shields.io/github/stars/Gingiris-1031/gingiris-skills?style=flat)](https://github.com/Gingiris-1031/gingiris-skills/stargazers)

役に立ったら [GitHub でスター](https://github.com/Gingiris-1031/gingiris-skills)をお願いします。使った感想や事例は Issues で歓迎しています。

## クイックスタート

Node.js/npm と Skills に対応したエージェントが必要です。今の課題に合うスキルだけをインストールし、インストーラーで実際に使うエージェントを選んでください。

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-seo-geo
```

課題がはっきりしない場合は `gr` をインストールし、今のボトルネックを説明してください。スキルの指示文は主に英語と中国語ですが、日本語で依頼しても使えます。

## 課題からスキルを選ぶ

| ワークフロー | できること | ブラウザで無料で試す |
|---|---|---|
| [成長ワークフロー・ルーター](skills/gr/README.md) | 具体的な成長課題に合う専門スキルを 1 つ選びます。 | [成長診断](https://tools.gingiris.com/tools/growth-diagnostic/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [競合リサーチ](skills/competitor-research-playbook/README.md) | 買い手・段階・ビジネスモデルで比較対象を選び、日付付きの証拠から小さな実験を 1 つ決めます。 | [SWOT テンプレート](https://tools.gingiris.com/tools/swot-analysis-template/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [ユーザーインタビュー](skills/gr-user-interview/README.md) | 観察した事実を検証可能な要件・優先度・フォローアップに変えます。 | [依頼メール件名チェッカー](https://tools.gingiris.com/tools/email-subject-line-tester/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [AI コンテンツ運用](skills/gr-ai-content-ops/README.md) | 読者の質問と製品の証拠から、調査済みのテーマ・完成稿・実行可能な配信計画を作ります。 | – |
| [記事のソーシャル展開](skills/gr-social-distill/README.md) | 1 本の記事を、著者・出典・文体を保ったまま各チャネル向けの投稿案に書き換えます。 | – |
| [SEO と AI 検索（GEO）](skills/gingiris-seo-geo/README.md) | 検索質問を役立つページに対応付け、測定可能な SEO/GEO 改善計画を作ります。 | [CTR 計算機](https://tools.gingiris.com/tools/ctr-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [KOL・インフルエンサー施策](skills/gingiris-kol-outreach/README.md) | 再生数の中央値で候補を絞り、価格・ブリーフ・UTM 計測まで設計します。 | [CPM 計算機](https://tools.gingiris.com/tools/cpm-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [海外展開](skills/gingiris-go-global/README.md) | 市場規模、競合調査、ポジショニング、最初の 100 ユーザーを段階的に進めます。 | [TAM/SAM/SOM 計算機](https://tools.gingiris.com/tools/tam-sam-som-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [プロダクトローンチ](skills/gingiris-launch/README.md) | 買い手に合うローンチ経路を選び、準備・当日・アクティベーションまで整理します。 | [Product Hunt メーカーコメント生成](https://tools.gingiris.com/tools/ph-comment-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [オープンソース成長](skills/gingiris-opensource/README.md) | リポジトリの準備度とチームの体制から、公開と普及の戦略を選びます。 | [GitHub スター推移トラッカー](https://tools.gingiris.com/tools/github-star-tracker/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [B2B 成長と初受注の診断](skills/gr-b2b-growth/README.md) | 買い手・価格・導入・活性化の制約を見極め、PLG か営業主導かを選びます。 | [SaaS 指標計算機](https://tools.gingiris.com/tools/saas-metrics-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |
| [GitHub README 作成](skills/gr-readme/README.md) | 明確な用途、すぐ試せる最初の一歩、確認できる結果を中心に README を書き直します。 | [README ジェネレーター](https://tools.gingiris.com/tools/github-readme-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) |

[全 66 パッケージのカタログ（英語）→](docs/CATALOG.md)

ブラウザツールは登録不要で、スキルと同じ方法を使っています。チェックリスト、タイムライン、事例データを含む詳しい版は [Gingiris playbooks](https://tools.gingiris.com/playbooks/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) にあります。

## 作者について

**Iris Wei / Gingiris** がメンテナンスしています。AFFiNE では在任 18 か月で GitHub スターを 0 から 3.3 万に伸ばし（現在は 8 万超）、Product Hunt の日間 1 位を 30 回以上獲得しました。

| リソース | 用途 |
|---|---|
| [完全なカタログ](docs/CATALOG.md) | 課題別に全パッケージを比較 |
| [使い方ガイド](docs/USAGE.md) | どのスキルから始め、何を引き継ぐか |
| [Hugging Face ミラー](https://huggingface.co/datasets/Gingiris/gingiris-skills) | ミラーされたパッケージを閲覧 |
| [skills.sh](https://skills.sh/gingiris-1031/gingiris-skills) | インストール数を見て、ディレクトリから導入 |
| [Agent Skills 公式ドキュメント（Anthropic）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | エージェントが `SKILL.md` を読み込む仕組み |
| [無料グロースツール](https://tools.gingiris.com/ja/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ja) | エージェントなしで同じ方法を使える計算機とジェネレーター |
| [Gingiris](https://gingiris.com/en) | コンサルティングと最新の記事 |

[MIT license](LICENSE)
