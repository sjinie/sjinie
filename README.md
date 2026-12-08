## 홍석진 | 데이터 엔지니어링과 분석

데이터를 모으고, 미래 정보가 섞이지 않게 검증하고, 매일 도는 서비스로 띄우는 일까지 직접 만들며 배우고 있습니다.
주력 언어는 Python이고, 결과를 숫자로 비교해서 채택 여부를 정하는 방식을 좋아합니다.

- 명지대학교 데이터사이언스 전공 졸업 (2026.08)
- SSAFY 16기 데이터 트랙 (2026.07 ~)
- ADsP, OPIc AL

<br/>

## 프로젝트

### [커피 원두 가격 범위 예측](https://github.com/sjinie/Coffee_Price_Prediction) | 1인 프로젝트, 매일 운영 중

아라비카 커피 선물 가격이 20, 60, 120거래일 뒤 어느 범위에 있을지 매일 예측해 대시보드로 공개합니다. 학부 캡스톤을 처음부터 다시 설계했습니다.

- 2005년부터의 공개 데이터 13개 소스를 수집하고, 자료마다 쓸 수 있는 시점을 정해 미래 정보 누수를 막았습니다
- GitHub Actions가 수집, 예측, PostgreSQL 적재를 매일 실행하고 FastAPI와 Vue 대시보드가 결과를 보여 줍니다
- 2022~2026 walk-forward 평가에서 분포 모델이 세 지평 모두 기준선보다 CRPS가 낮았습니다 (−0.6%, −4.0%, −3.8%)
- 잘못 기록된 환율 값 하나가 예측 범위를 망가뜨리는 것을 추적해 이상치 규칙을 다시 정했고, 테스트 336개로 시점 규칙을 고정했습니다

`Python` `LightGBM` `CatBoost` `PostgreSQL` `FastAPI` `Vue 3` `Docker` `GitHub Actions` `Azure`
&nbsp;→ [운영 대시보드](https://coffee-price-sjinie.koreacentral.cloudapp.azure.com/)

### Dreaming LLM Wiki (가제, 비공개 진행 중) | 3인 팀

Notion 필기와 관심 토픽 문서(뉴스, RSS, 논문)를 스키마에 맞춰 개념별 위키로 자동 컴파일하고, 밤마다 새 자료와 대조해 갱신(Dreaming)하는 웹 서비스입니다. 위키 위에서 출처 기반 하이브리드 RAG 챗봇도 제공합니다.

- 핵심 백엔드를 맡아 위키 데이터 모델(Day 1 11개 모델 통합 마이그레이션), 스키마 기반 LLM 컴파일, 출처 코드 검증을 구현하고 있습니다
- 새 자료가 기존 내용을 보강하면 자동 반영하고, 충돌하거나 사용자가 직접 고친 구간이면 제안(Proposal)으로 남겨 검수받는 Dreaming 배치를 Airflow DAG로 설계했습니다
- 팀원 3명이 폴더 소유권과 Day 1 API 계약을 먼저 정한 뒤 병렬로 개발합니다

`Django REST Framework` `PostgreSQL` `Airflow` `Elasticsearch` `Vue 3` `Docker Compose`

### [Weather RAG](https://github.com/sjinie/weather-rag) | SSAFY AI 코어 프로젝트

관측 지점의 오늘 날씨를 과거 유사 사례, 최근 10년 기준값, 외부 문서에 비추어 설명하고 답변이 실제로 인용한 근거만 원문 링크와 함께 보여 주는 RAG 서비스입니다.

- 숫자(관측값, 기준값)는 SQLite에서 코드로 계산하고, 문장(예보 개황, 용어집)은 벡터 검색으로 찾도록 나눴습니다
- 골든셋(검색 66문항, 질문→답 40문항)으로 기준 수치를 재고 실패 원인을 고친 뒤 같은 문항으로 다시 평가했습니다
- 기상청 특보와 예보용어 질문 정답: 근거 없는 채팅 5/13 → RAG 12/13

`Python` `LangGraph` `Chroma` `SQLite` `Streamlit` `기상청 API`

### 그 밖의 작업

| 저장소 | 내용 |
|---|---|
| [MouseLock](https://github.com/sjinie/MouseLock) | macOS 창 모드 게임용 커서 고정 앱. 1000~8000Hz 마우스 입력을 전용 스레드에서 처리 (`Swift`) |
| [orca-dev](https://github.com/sjinie/orca-dev) | 구현하는 모델과 검토하는 모델을 다른 프로바이더로 나누는 멀티 에이전트 개발 스킬 |
| [Algorithm](https://github.com/sjinie/Algorithm) | 백준, SWEA 문제 풀이 (`Python`) |

<br/>

## 기술 스택

| 분야 | 기술 |
|---|---|
| 언어 | Python (주력), SQL, JavaScript, Swift |
| 분석과 모델링 | pandas, NumPy, scikit-learn, LightGBM, CatBoost, SciPy, PyTorch |
| 데이터 파이프라인과 백엔드 | PostgreSQL, SQLite, FastAPI, Django REST Framework, Airflow, GitHub Actions 배치 |
| LLM | LangGraph, Chroma, RAG 평가 설계 |
| 인프라와 도구 | Docker Compose, Azure VM, Linux, Git |
| 화면 | Vue 3, Streamlit |
| 수업에서 다뤄 봄 | Hadoop, Spark, Kafka, Hive |

<br/>

## 활동

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
  <img alt="GitHub 기여 그래프" src="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
</picture>
