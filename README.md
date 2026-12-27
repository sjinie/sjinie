## Jinie

- Aspiring AI/Data Engineer
- Building data pipelines, forecasting models and RAG services with Python and SQL
- Education: B.E. in Data Science, Myongji University (2026)
- Certifications: SQLD, ADsP, OPIc AL
- [LinkedIn](https://www.linkedin.com/in/seokjin-hong-81884622a/)

## Projects

### [Wikify](https://github.com/3-Way-Merge/wikify)

SSAFY final project · Team of 3

An LLM wiki desktop app that turns scattered notes into a wiki with a source for every sentence, and answers questions based on that wiki.

- Built a pipeline that checks the LLM's citations against the original text and rejects documents that fail verification.
- Moved storage and search from PostgreSQL and Elasticsearch to SQLite, so the app installs and runs without Docker.

`Python` `Django` `LangChain` `SQLite` `Vue`

### [Coffee Price Prediction](https://github.com/sjinie/Coffee_Price_Prediction)

Solo project · Started Sep 2026, in operation · [Live service](https://coffee-price-sjinie.koreacentral.cloudapp.azure.com/)

Calculates every day how high coffee futures prices could rise over the next six months, to help cafes set a budget for beans.

- Collects and validates 12 datasets daily, including prices, exchange rates and weather, then runs the forecast. Results are stored in PostgreSQL and scored once actual prices come out.
- All 79 scheduled runs between Oct 5 and Dec 24, 2026 completed.
- Deploys only code that passes the tests, and rolls back to the previous version if the new one does not respond.

`Python` `PostgreSQL` `CatBoost` `FastAPI` `Vue` `Docker` `GitHub Actions`

### [Weather RAG](https://github.com/sjinie/weather-rag)

SSAFY AI project

A RAG service that explains today's weather using observation data and Korea Meteorological Administration documents.

- Looks up numbers in SQLite and documents with vector search, and shows only the sources the answer actually cites.
- Analyzed wrong answers and fixed the query generation prompt, raising answers with the correct key facts from 20 to 24 out of 25 questions.

`Python` `LangGraph` `Chroma` `SQLite` `Streamlit`

### Other Work

- [orca-dev](https://github.com/sjinie/orca-dev): An agent skill that splits a development request into planning, implementation and verification, each handled by a separate AI session
- [2026 BigContest](https://github.com/sjinie/2026BigContest): Participated in the AI data analysis track as a team of 4, analyzing which areas and business types lose sales depending on the weather

## Tech Stack

| Area | Technologies |
|---|---|
| Languages | Python, SQL |
| Data | PostgreSQL, SQLite, pandas, Airflow |
| AI | PyTorch, scikit-learn, LangChain, LangGraph, Vector DB |
| Services | FastAPI, Django, Docker, GitHub Actions |
| Learning | Spark, Kafka, Hadoop |

<details>
<summary>Recent Activity</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
  <img alt="GitHub contribution graph" src="https://raw.githubusercontent.com/sjinie/sjinie/output/github-snake.svg" />
</picture>

<!--START_SECTION:activity-->
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) PR 병합 #12: [feat!: run plan, build and review as separate fresh sessions](https://github.com/sjinie/orca-dev/pull/12)
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) 커밋 13건: [docs: correct the Orca guide after its review](https://github.com/sjinie/orca-dev/commit/d1ee58f55450819c951e27a17947598ec0667e76)
- `12.27` [orca-dev](https://github.com/sjinie/orca-dev) PR 병합 #11: [feat!: replace multi-agent flow with one independently reviewed session](https://github.com/sjinie/orca-dev/pull/11)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) 커밋 3건: [docs: 예측 기간의 이유를 원래 기록에 맞추고 반영 시차를 한계에 적는다](https://github.com/sjinie/Coffee_Price_Prediction/commit/7c4c2bf7b49aa038c1557eb644af0b930961efb3)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) PR 병합 #64: [docs: 예측 기간의 이유와 선물 가격의 반영 시차를 적는다](https://github.com/sjinie/Coffee_Price_Prediction/pull/64)
- `12.27` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) PR 병합 #63: [feat(web): 다루는 가격의 범위를 첫 문장에 적고 상세 자료를 접는다](https://github.com/sjinie/Coffee_Price_Prediction/pull/63)
- `12.26` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) 커밋 9건: [fix(web): 주소의 구역으로 바로 이동한다](https://github.com/sjinie/Coffee_Price_Prediction/commit/77cd7607aba6881df8136a41bc188b9f85048117)
- `12.25` [Coffee_Price_Prediction](https://github.com/sjinie/Coffee_Price_Prediction) 커밋 15건: [docs(readme): 만든 사람을 첫 화면에 적는다](https://github.com/sjinie/Coffee_Price_Prediction/commit/910176a22511fa26d9f6a3a84879ea1e41934c56)
<!--END_SECTION:activity-->

</details>
