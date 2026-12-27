# 홍석진

**데이터 엔지니어 · AI 엔지니어 지망**

데이터를 모으고 검증해 예측 모델과 RAG 서비스로 만듭니다. 주로 Python과 SQL을 쓰고, 배포와 운영까지 직접 합니다.

[LinkedIn](https://www.linkedin.com/in/seokjin-hong-81884622a/)

## 프로젝트

### [원두 예산, 얼마로 잡을까](https://github.com/sjinie/Coffee_Price_Prediction)

1인 프로젝트 · 2026.09 시작, 운영 중 · [서비스 보기](https://coffee-price-sjinie.koreacentral.cloudapp.azure.com/)

커피 선물 가격이 여섯 달 뒤까지 얼마나 오를 수 있는지 매일 계산해, 카페가 원두 예산을 정하도록 돕는 서비스입니다.

- 가격, 환율, 날씨 등 데이터 12개를 매일 수집하고 검증해 예측합니다. 결과는 PostgreSQL에 저장하고 실제 가격이 나오면 채점합니다.
- 2026년 10월 5일부터 12월 24일까지 예약 실행 79번이 모두 완료됐습니다.
- 테스트를 통과한 코드만 배포하고, 새 버전이 응답하지 않으면 이전 버전으로 되돌립니다.

`Python` `PostgreSQL` `CatBoost` `FastAPI` `Vue` `Docker` `GitHub Actions`

<a href="https://coffee-price-sjinie.koreacentral.cloudapp.azure.com/"><img src="https://raw.githubusercontent.com/sjinie/Coffee_Price_Prediction/main/docs/images/dashboard.png" width="640" alt="커피 선물 가격의 지난 예측 범위와 오늘 계산한 예산 상한을 보여 주는 서비스 화면"></a>

### [Wikify](https://github.com/3-Way-Merge/wikify)

SSAFY 최종 프로젝트 · 3인 팀

흩어진 노트를 LLM으로 정리해 문장마다 출처가 달린 위키로 만들고, 그 위키를 근거로 질문에 답하는 데스크톱 앱입니다.

- LLM이 단 인용을 원문과 대조하고, 검증에 실패한 문서는 반영하지 않는 파이프라인을 만들었습니다.
- PostgreSQL과 Elasticsearch로 돌던 저장과 검색을 SQLite로 옮겨, Docker 없이 설치해 쓸 수 있게 했습니다.

`Python` `Django` `LangChain` `SQLite` `Vue`

### [Weather RAG](https://github.com/sjinie/weather-rag)

SSAFY AI 프로젝트

관측 데이터와 기상청 문서를 근거로 오늘 날씨를 설명하는 RAG 서비스입니다.

- 수치는 SQLite에서, 문서는 벡터 검색으로 찾고 답변이 실제로 인용한 근거만 보여 줍니다.
- 틀린 문항을 분석해 검색어 생성 프롬프트를 고쳤고, 핵심 사실 정답이 25문항 중 20개에서 24개로 늘었습니다.

`Python` `LangGraph` `Chroma` `SQLite` `Streamlit`

### 그 밖의 작업

- [orca-dev](https://github.com/sjinie/orca-dev): 개발 요청을 계획, 구현, 검증으로 나눠 서로 다른 AI 세션에 맡기는 스킬
- [2026 빅콘테스트](https://github.com/sjinie/2026BigContest): AI데이터분석 부문 참가, 4인 팀. 날씨에 따라 매출이 줄어드는 지역과 업종 분석

## 기술

| 분야 | 사용 기술 |
|---|---|
| 언어 | Python, SQL |
| 데이터 | PostgreSQL, SQLite, pandas, Airflow |
| AI | LangChain, LangGraph, Chroma, CatBoost, scikit-learn |
| 서비스 | FastAPI, Django, Docker, GitHub Actions |
| 학습 | Spark, Kafka, Hadoop |

## 이력

| 기간 | 내용 |
|---|---|
| 2026.07 ~ 2026.12 | SSAFY 16기 데이터 트랙 1학기 수료 |
| 2026 | 명지대학교 데이터사이언스 학사 졸업 |
| 2023.08 ~ 2024.02 | 쓰리에스코어 서버 관리 인턴 |

자격: SQLD, ADsP, OPIc AL

<details>
<summary>최근 활동</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
  <img alt="GitHub 기여 그래프" src="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
</picture>

<!--START_SECTION:activity-->
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) PR 병합 #12: [feat!: 계획, 구현, 검증을 새 세션에 차례로 맡기는 루프로 바꾼다](https://github.com/sjinie/orca-dev/pull/12)
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) 커밋 13건: [docs: correct the Orca guide after its review](https://github.com/sjinie/orca-dev/commit/d1ee58f55450819c951e27a17947598ec0667e76)
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) PR 병합 #11: [feat!: 멀티 에이전트 절차를 세션 하나와 독립 리뷰로 바꾼다](https://github.com/sjinie/orca-dev/pull/11)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) PR 병합 #64: [docs: 예측 기간의 이유와 선물 가격의 반영 시차를 적는다](https://github.com/sjinie/Coffee_Price_Prediction/pull/64)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) PR 병합 #63: [feat(web): 다루는 가격의 범위를 첫 문장에 적고 상세 자료를 접는다](https://github.com/sjinie/Coffee_Price_Prediction/pull/63)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) PR 병합 #62: [docs: 문서와 화면의 문장을 자연스러운 한국어로 다듬는다](https://github.com/sjinie/Coffee_Price_Prediction/pull/62)
- `12.26` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) 커밋 2건: [docs(readme): 2025년 팀 캡스톤에서 맡은 역할을 적는다](https://github.com/sjinie/Coffee_Price_Prediction/commit/bbc8ee6ffbacf953b7e051a8001c4cf30fc98a4c)
- `12.25` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) 커밋 15건: [docs(readme): 만든 사람을 첫 화면에 적는다](https://github.com/sjinie/Coffee_Price_Prediction/commit/910176a22511fa26d9f6a3a84879ea1e41934c56)
<!--END_SECTION:activity-->

</details>
