![Gingiris Skills — Make your next move. 把正在做的事，往前推一步。](docs/assets/gingiris-skills-hero.png)

# Gingiris Skills

### 제품에 대한 질문을 근거 있는 리서치, 콘텐츠, 성장 의사결정으로 바꿉니다.

AI 에이전트와 함께 일하는 창업자와 그로스 팀을 위한 오픈소스 스킬 모음입니다. 제품 배경과 자료를 주고 목적에 맞는 워크플로 하나를 고르면 경쟁사 브리프, 글, 런칭 계획, 검증 가능한 실험안을 얻을 수 있습니다.

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어**

[![MIT license](https://img.shields.io/badge/license-MIT-C0D696?labelColor=000000)](LICENSE) [![Hugging Face mirror](https://img.shields.io/badge/Hugging%20Face-mirror-B0D5DF?labelColor=000000)](https://huggingface.co/datasets/Gingiris/gingiris-skills) [![GitHub stars](https://img.shields.io/github/stars/Gingiris-1031/gingiris-skills?style=flat)](https://github.com/Gingiris-1031/gingiris-skills/stargazers)

도움이 되었다면 [GitHub에서 스타](https://github.com/Gingiris-1031/gingiris-skills)를 눌러 주세요. 사용 후기와 사례는 Issues에서 환영합니다.

## 빠른 시작

Node.js/npm과 Skills를 지원하는 에이전트가 필요합니다. 지금 과제에 맞는 스킬만 설치하고, 설치 화면에서 실제로 쓰는 에이전트를 고르세요.

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-seo-geo
```

과제가 분명하지 않다면 `gr`을 설치하고 현재 병목을 설명하세요. 스킬 지침은 주로 영어와 중국어로 되어 있지만 한국어로 요청해도 됩니다.

## 과제별 스킬 고르기

| 워크플로 | 하는 일 | 브라우저에서 무료로 써 보기 |
|---|---|---|
| [성장 워크플로 라우터](skills/gr/README.md) | 구체적인 성장 문제에 맞는 전문 스킬 하나를 고릅니다. | [성장 진단](https://tools.gingiris.com/tools/growth-diagnostic/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [경쟁사 리서치](skills/competitor-research-playbook/README.md) | 구매자·단계·비즈니스 모델로 비교 대상을 고르고, 날짜가 있는 근거로 작은 실험 하나를 정합니다. | [SWOT 템플릿](https://tools.gingiris.com/tools/swot-analysis-template/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [사용자 인터뷰](skills/gr-user-interview/README.md) | 관찰한 사실을 검증 가능한 요구사항·우선순위·후속 확인으로 바꿉니다. | [요청 메일 제목 테스트](https://tools.gingiris.com/tools/email-subject-line-tester/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [AI 콘텐츠 운영](skills/gr-ai-content-ops/README.md) | 독자의 질문과 제품 근거로 조사된 주제, 완성 초안, 실행 가능한 발행 계획을 만듭니다. | – |
| [글의 소셜 재가공](skills/gr-social-distill/README.md) | 한 편의 글을 저자·출처·어조를 유지한 채 채널별 게시물 초안으로 바꿉니다. | – |
| [SEO와 AI 검색(GEO)](skills/gingiris-seo-geo/README.md) | 검색 질문을 유용한 페이지에 연결하고 측정 가능한 SEO/GEO 개선 계획을 세웁니다. | [CTR 계산기](https://tools.gingiris.com/tools/ctr-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [KOL·인플루언서 마케팅](skills/gingiris-kol-outreach/README.md) | 조회수 중앙값으로 후보를 좁히고 단가·브리프·UTM 추적까지 설계합니다. | [CPM 계산기](https://tools.gingiris.com/tools/cpm-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [글로벌 진출](skills/gingiris-go-global/README.md) | 시장 규모, 경쟁 조사, 포지셔닝, 첫 100명의 사용자를 단계별로 진행합니다. | [TAM/SAM/SOM 계산기](https://tools.gingiris.com/tools/tam-sam-som-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [제품 런칭](skills/gingiris-launch/README.md) | 구매자에 맞는 런칭 경로를 고르고 준비·당일·활성화 후속까지 정리합니다. | [Product Hunt 메이커 코멘트 생성기](https://tools.gingiris.com/tools/ph-comment-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [오픈소스 성장](skills/gingiris-opensource/README.md) | 저장소 준비도와 팀 역량에 맞춰 공개 및 확산 전략을 고릅니다. | [GitHub 스타 추적기](https://tools.gingiris.com/tools/github-star-tracker/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [B2B 성장과 첫 매출 진단](skills/gr-b2b-growth/README.md) | 구매자·가격·도입·활성화의 제약을 찾고 PLG와 영업 주도 중 하나를 고릅니다. | [SaaS 지표 계산기](https://tools.gingiris.com/tools/saas-metrics-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |
| [GitHub README 작성](skills/gr-readme/README.md) | 명확한 용도, 바로 해볼 수 있는 첫 단계, 확인 가능한 결과를 중심으로 README를 다시 씁니다. | [README 생성기](https://tools.gingiris.com/tools/github-readme-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) |

[전체 66개 패키지 카탈로그(영어) →](docs/CATALOG.md)

브라우저 도구는 가입 없이 쓸 수 있고 스킬과 같은 방법을 사용합니다. 체크리스트, 일정표, 사례 데이터가 담긴 자세한 버전은 [Gingiris playbooks](https://tools.gingiris.com/playbooks/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko)에 있습니다.

## 만든 사람

**Iris Wei / Gingiris**가 관리합니다. AFFiNE 재직 18개월 동안 GitHub 스타를 0에서 3.3만으로 늘렸고(현재 8만 이상), Product Hunt 일간 1위를 30회 이상 기록했습니다.

| 리소스 | 용도 |
|---|---|
| [전체 카탈로그](docs/CATALOG.md) | 과제별로 모든 패키지 비교 |
| [사용 가이드](docs/USAGE.md) | 어떤 스킬로 시작하고 무엇을 넘길지 |
| [Hugging Face 미러](https://huggingface.co/datasets/Gingiris/gingiris-skills) | 미러된 패키지 보기 |
| [skills.sh](https://skills.sh/gingiris-1031/gingiris-skills) | 설치 수 확인 및 디렉터리에서 설치 |
| [Agent Skills 공식 문서(Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | 에이전트가 `SKILL.md`를 불러오는 방식 |
| [무료 그로스 도구](https://tools.gingiris.com/ko/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills-ko) | 에이전트 없이 같은 방법을 쓰는 계산기와 생성기 |
| [Gingiris](https://gingiris.com/en) | 컨설팅과 최신 글 |

[MIT license](LICENSE)
