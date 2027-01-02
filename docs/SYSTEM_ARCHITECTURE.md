# 운영 시스템 구조 및 입출력 계약

2027-01-02 KST 갱신 · [기준 커밋 a87265c](https://github.com/hamian84/AIFSHeavyRain/commit/a87265c5e9ffb94b55aaea9a0c5516c2a3b01d27) · Step10 종합판단 배치 개선 코드 작성·격리 검증 완료 / 운영 및 Git 미반영

## 2027-01-02 Step10 웹 표출 구조 변경안 (코드작성·격리검증 완료 / 운영 미반영)

Step10의 `func/step10/forecaster_product.py` 내 `_render_surface_candidate()`와 `_render_html()`를 변경했다. 기존 후보별 렌더링 및 데이터 계약을 유지하면서, 장문 종합판단과 상세 분석 보기를 상단 2열 배치에서 분리해 후보 workbench의 전체 너비에 출력하도록 구성한다.

### 후보 화면 DOM 계층

```text
candidate-workbench
├── hero-grid
│   ├── overview-viewer        (후보 시간대 주요 기상장)
│   └── decision-rail          (후보 제목, 상태, 운영 요약, 감시 정보)
├── analysis-core-panel       (종합판단, 기본 표시)
├── analysis-detail-disclosure (모델 강수 예측·강수 발달 환경·예보관 확인, 기본 접힘)
└── 이후 기존 강수 감시 신호체인과 후속 상세분석
```

- 본문은 15px, 모바일(760px 이하) 14px이며 종합판단 줄 간격 1.72와 문단 간격 11px을 적용한다. 기존 상단 반응형 전환 기준과 일기도 선택·팝업·후속 상세분석 JavaScript는 유지한다.
- `TEMPLATE_IDENTITY`는 v43-full-width-assessment로 갱신하고 생성기 버전·JSON 스키마·판정·근거 참조·Step01~09는 변경하지 않는다. 기존 `</head>`, `</main>` 이력 삽입점도 유지한다.
- 운영 재검증은 기존 Step10 입력 산출물이 유효하면 AI를 다시 실행하지 않고 수행할 수 있다. 수정 코드는 격리 렌더링 검증을 완료했으나 실제 운영 화면은 아직 검증하지 않았다.

---

> 아래는 이전 기록이며 당시 기준과 상태를 그대로 보존한다.

2026-12-29 KST 갱신 · [기준 커밋 b85b654](https://github.com/hamian84/AIFSHeavyRain/commit/b85b65437704688957ab3563a4a5ee1631dded7c) · 1~7차 최적화 운영 시험 확인 / Git 반영 전

## 2026-12-28~29 최적화 이후 실행 구조 및 경계

Step01~10의 순서와 입출력 계약은 유지한다. 다음은 최적화에서 바뀐 내부 처리 및 계측 경계다.

| 구성 | 적용 처리 및 불변 조건 |
|---|---|
| Step02·05 | 같은 실행 범위의 GRIB 필드·인덱스·변수 정의와 디코딩 결과 재사용. 제한된 캐시(최대 48개 필드 및 32 MiB)를 사용하며 원자료·시각·제품 식별 조건을 유지한다. 캐시 재사용과 성공 디코딩 수는 별개 지표다. |
| Step03·04 | 입력 해시 공유, 응답 스키마 재사용, 후보 탐지 및 계획의 검사와 전송에 같은 직렬화 문자열 사용. 기존 근거 ID·시간·공간·직접강수 감사 계약 유지. |
| 공통 자료 로더 | 파일 버전 지문을 활용한 YAML 및 스키마 캐시. `func/shared/pipeline_common.py`와 `func/shared/pass2_common.py`는 함께 배포한다. 파일 변경 시 재사용 여부를 판정하며 기존 검증은 유지한다. |
| Step07 | 검증된 입력 지문·공통 이미지 준비·프롬프트 읽기를 재사용하되, 독립 3회 판독과 합의·소수의견을 유지한다. 입력 PNG SHA가 Step06 기록과 불일치하면 호출 전 차단한다. 저장 결과와 소수의견의 복구는 저널 및 동일 초기시각 단일 기록자 잠금으로 관리한다. |
| Step08 | Step06·07 문서 로드, 정량 관계 구성 및 중복 검증·저장 감소. 보정은 실패한 의미 단위에 한정하고 기존 응답 스키마, 검증, 근거 연결 및 원자 저장을 유지한다. |
| Step09·10 | 기존 단계 간 무결성 검사와 표출 판정 유지. Step10의 문서·영상 참조 재사용에도 표출·비표출 후보의 근거 계약은 동일하게 적용한다. |
| 실행 계측 | Step01~10 및 웹 발행의 실행시간과 종료 상태, 이용 가능한 경우 GNU time 최대 RSS, Step02·05 캐시 지표 및 AI 요청별 입력 크기·사용량 기록을 추가한다. |

모델 선택 및 추론등급은 기존 운영 설정과 공급자별 우선순위를 유지한다. `AIFS_CODEX_JSON_USAGE=1`일 때 Codex CLI JSONL의 완료 이벤트에서 사용량을 읽되 최종 응답은 기존 출력 파일에서 읽는다. 사용량 이벤트가 없거나 일부 값이 누락되면 이를 미확인으로 처리한다. 로그는 계측을 위한 자료이며 AI 응답이나 판단의 권위 있는 입력을 대체하지 않는다.

> 이하의 기존 개발·검증 기록은 당시 상태를 보존한 것이다. 기존 v03·v04 병합 전 검토 기록의 기준 커밋은 d7c838d이며, 이번 최적화 4차·7차 시험과는 별개다.

## v03·v04 실행 및 자료 재사용

Step04·07·08은 `func/shared/ai_provider.py`를 통해 `codex_cli` 또는 `antigravity_cli`를 호출할 수 있다. Step04 결과는 공급자별 경로에 저장된다. 공급자를 바꾸면 기존 후보가 그대로 재사용된다고 가정할 수 없다.

| 작업 목적 | 2026122600에서 확인한 재수행 범위 |
|---|---|
| 새 Step04 출처에 운영 감사 저장 | Step04~10. 새 출처 파일의 `operational_direct_signal_audit`를 확인한다. 후보 요청이 달라질 수 있어 Step05·06도 다시 만든다. |
| 기존 후보로 물리량 해석과 강수 시계열 갱신 | Step06 입력이 유효하면 Step07~10. 모든 후보를 대상으로 지문이 일치하는 판독만 재사용한다. |
| 기존 이력의 비교 화면만 갱신 | Step10. 원본 확인에 실패하면 운영 집계는 확인 불가로 표시한다. 기존 Step04 출처는 그대로 둔다. |

Step05 강수 영상의 점선은 판정 대상 권역의 경계다. Step08의 후보별 강수 통계는 후보영역과 권역이 겹치는 범위에서 산출하므로 Step02 권역 전체 최대값과 다를 수 있다.

## 2026-12-27 운영 직접강수 감사와 종합판단 입력

- Step04의 광역 영상 감사 단위는 Group Summary·강수 영상·시각이다. 운영 직접강수 감사 단위는 Step02 위험순위 대상 운영권역·시각이다. 최대 1.0 mm/6h부터 감사하고, 후보 생성 의무는 실행 카탈로그의 후보 기준을 따른다. 후보의 탐지 유형, 강수 신호, 시간창, 공간 근접 또는 중첩, 강수 영상/시각 근거를 원래 coverage 검증으로 확인한다.
- Step04 출처의 `operational_direct_signal_audit`에는 두 임계값, 운영권역 범위와 최대값 위치, 후보 연결 및 미연결 사유를 기록한다. Step10은 영상 관찰과 운영 기준을 두 카드로 표시하며, 기존 이력의 운영 감사는 보관된 Step03의 Step02 SHA-256이 실제 원본과 일치할 때만 재집계한다.
- Step07은 관련 이미지와 Step05 특성에 적용되는 물리량 정의를 공통 코드에서 읽는다. 바람의 방향 기준과 수렴·원본 omega의 부호를 해석 전에 제공한다. 관련 정의는 Check 입력 지문에도 들어간다. 기존 합의, 마이너리티 및 근거 검증 계약을 사용한다.
- Step08의 보조 강수 시계열은 Step07이 검증한 6시간 강수 비교의 Step05 요청·권역·통계량을 기준으로 원래 요청의 값만 가져온다. 공간 범위는 운영권역 마스크와 후보영역의 교집합이다. 결측을 보존하고 인접한 6시간 간격의 표시값 차분과 표본 극값 시각을 제공한다. 추가 QREL은 생성하지 않는다.

## 2026-11-18 독립 개발본 변경사항 (당시 main 미반영)

Step01~02는 기존 수집/개요 유지.
Step03: 카탈로그 및 실행 가능한 종관제품 SYNOPTIC_CONTEXT_CORE 가용성 등록(기본 비활성화).
Step04: 설명용 종관 Check와 가설/분석계획 확장, 기존 후보 및 SYSTEM 직접강수 존재 앵커 불변.
Step05: 지상 MSLP·10m 바람, 500hPa 기온·지위고도, 300hPa 제트·지위고도 이미지 3종 및 시각별 통계.
Step06: 원래 요청 ID/이미지 SHA-256/정량증거 전달 계약 재사용.
Step07: 기존 3회 판독으로 후보별 종관 모델 예측장 검증.
Step08: 검증 가능한 종관환경을 원래 final_assessment에 통합.
Step09: 설명 전용 종관 Check의 운영 판단 필드 혼입 방지.
Step10: 종합판단 내 종관 이미지·정량 표 및 JSON·HTML·해시 참조 검증.
WEB_PUBLISH 및 CLEANUP 구조와 4일 런타임 보존 정책은 수정하지 않음.
관련 시험은 [검증 이력](VALIDATION_HISTORY.md)을 참고한다.

**당시 변경 기준(2026-11-26):** GitHub `main` [`c619c10`](https://github.com/hamian84/AIFSHeavyRain/commit/c619c10cf9c96a048f1abbe6cfdedf60f7cdcaa6), 작업 브랜치 `fix/step04-verification-contract-20261126`. Step04 계약과 복구 변경은 4.1절에 기록한다. 아래 이전 기준은 당시 구조 검토의 이력이다.

**이전 적용 기준:** GitHub `main` 병합 커밋 [`15b0e07`](https://github.com/hamian84/AIFSHeavyRain/commit/15b0e076f897a77cdd7f5fd6d6ea8ee966997b60) (2026-11-08, PR #5). 이전 검토 기준은 `d37500b`와 작업 브랜치 코드 커밋 [`945320f`](https://github.com/hamian84/AIFSHeavyRain/commit/945320fed4003102e072197734dc033936df6dd3). 2026-11-03 UTC(`2026110300`) 수행자료는 당시 운영 검증 증거로 보존하며, 현행 Step04/07/08 모듈 경로는 PR #5가 병합된 `main`을 기준으로 확인했다. 일부 코드 내부 상세 구현은 대표 모듈·회귀 테스트·저장 산출물로 확인한 수준이며 모든 런타임 분기를 전수 실행한 것은 아니다.

## 1. 주요 경로와 실행 방식

- 운영 프로젝트: `/home/ubuntu/AIFSHeavyRain`
- 정식 실행셸: `scripts/run_pipeline.ksh`.
- 각 단계 Python 엔트리포인트: `scripts/01_collect_aifs.py`~`scripts/10_run_forecaster_product.py`.
- `envi/pipeline.env`: 프로젝트 루트, Conda Python, `dain/daio/daou`, `logs/tmp`, 웹 루트 등의 운영 경로.
- `envi/api_keys.env`: API 제공자·모델·인증정보. 공개 Git에 등록하지 않음.
- `scripts/zrun_pipeline.ksh`, `scripts/zzrun_pipeline.ksh`, `scripts/his_run_pipeline.ksh`: 테스트 또는 과거 재수행용. 정식 운영 구조에서 제외.
- `func/shared/runtime_paths.py`: `AIFS_*_DIR` 환경변수와 논리적인 `dain/<init>/...` 참조의 물리 경로를 연결.

## 2. Step별 계약

| Step | 정식 실행 스크립트 | 주요 구현 모듈 | 대표 입력 | 대표 산출물/검증 |
|---|---|---|---|---|
| 01 AIFS 수집 | `01_collect_aifs.py` | shared AIFS 데이터 모듈 | ECMWF AIFS 원격 자료/수집 목록 | `dain/<init>/raw/aifs/` 및 ingest/run 상태·manifest; 요청 수·누락·자료 유효성 검사 |
| 02 개요·특성 | `02_build_pass1_overview.py` | `func/step02/*`, shared overview/map | Step01 GRIB, 데이터 카탈로그·운영권역 CSV | `daio/<init>/step02/overview_data.json`, `overview/*.png` |
| 03 1차 AI 요청 | `03_build_pass1_request.py` | `func/step03/pass1_request.py` | Step02 개요·요약/영상, 요청 프롬프트 | `daio/<init>/step03/pass1_request.json` |
| 04 후보·분석계획 | `04_run_ai_pass1.py` | `func/step04/pass1_analysis.py`, `pass1_validation.py`, `pass1_workflow.py`, `analysis_provenance.py` | Step03 요청, Step04 한국어 프롬프트·스키마 | `daio/<init>/step04/<provider>/pass1_result.json`, `step04_analysis_provenance.json`, 체크포인트 |
| 05 진단 산출 | `05_run_step05.py` | `func/step05/diagnostics.py`, `renderer.py`, `candidate_overview.py` | Step04 진단 요청·기상장·정량 정책 | `daio/<init>/step05/diagnostics/REQ_*.json` 및 PNG, `candidate_overview_data.json` |
| 06 Pass2 입력 구성 | `06_build_pass2_package.py` | `func/step06/package.py` | Step04 후보·계획/Step05 진단 | `daio/<init>/step06/pass2_input_package.json` |
| 07 독립 판독 | `07_run_pass2_checks.py` | `func/step07/checks_api.py`, `checks_analysis.py`, `checks_validation.py`, `checks_workflow.py`, shared majority | Step06 Check별 증거 이미지/정량값, Step07 프롬프트 | `daio/<init>/step07/pass2_check_results.json`, `llm_wiki_minority_report.json`, 진단기록 |
| 08 후보별 종합 | `08_run_pass2_synthesis.py` | `func/step08/synthesis_api.py`, `synthesis_analysis.py`, `synthesis_validation.py`, `synthesis_workflow.py`, `func/shared/signal_validation.py` | Step04 후보/가설, Step06 패키지, Step07 판독, Step08 프롬프트 | `daio/<init>/step08/pass2_result.json` 및 후보별 체크포인트 |
| 09 운영 게시 판단 | `09_finalize_pass2.py` | `func/step09/operational.py`, shared tier validation | Step08 후보별 신호·근거 + Step04~07 검증 자료 | `daio/<init>/step09/operational_result.json`; valid/blocked, display tier, should_surface |
| 10 예보관용 최종물 | `10_run_forecaster_product.py` | `func/step10/forecaster_product.py`, `analysis_history.py`, `llm_wiki.py` | Step04~09 결과, 지도/영상 자산, 템플릿 | `daou/<init>/index.html`, `forecaster_product.json`, `assets/`, 분석이력 관련 파일 |

위 출력은 **대표 경로**이며 부가 JSON·이미지·캐시는 초기시각별로 달라진다. Step01 경로·구성은 운영 환경 설정과 요청에 따라 변할 수 있다.

## 3. 주요 설정 파일 및 프롬프트

### 기상자료·진단 설정

- `daba/ai_pass1/product_catalog.yaml`: 개요 자료 제품 목록.
- `daba/ai_pass1/feature_definitions.yaml`, `field_summary_policy.yaml`: 특성량·요약 통계 처리.
- `daba/ai_pass1/discovery_execution_policy.yaml`, `discovery_operational_regions.yaml`, `discovery_spatial_grid.yaml`: 후보 탐색 실행·권역·격자 관련 설정.
- `daba/ai_pass1/broad_map_products.yaml`, `broad_map_render_styles.yaml`: 개요 영상/지도 표출 설정.
- `daba/analysis/diagnostic_catalog.yaml`, `step05_render_styles.yaml`: Step05 정량·영상 진단 목록 및 스타일.
- `daba/analysis/aifs_operational_region_grid_map.csv`: 운영권역-격자 매핑에 대한 권위 자료.
- `daba/collection/aifs_download_namelist.yaml`: Step01 다운로드 항목 정책.

### 프롬프트·스키마

| 단계 | 주요 파일 |
|---|---|
| Step04 | `prompts/step04/batch_observation.ko.md`, `group_summary.ko.md`, `candidate_discovery.ko.md`, `candidate_plan.ko.md`, `candidate_response.ko.md`, 관련 `*.schema.json`, `openai/*.transport.schema.json` |
| Step05 | `prompts/step05/diagnostic_result.schema.json` |
| Step06 | `prompts/step06/input_package.schema.json` |
| Step07 | `prompts/step07/check_assessment.ko.md`, `check_assessment_response.schema.json`, `check_results.schema.json`, `minority_report.schema.json` |
| Step08 | `prompts/step08/candidate_synthesis.ko.md`, `synthesis_response.schema.json`, `pass2_result.schema.json` |
| Step09 | `prompts/step09/operational_result.schema.json` |
| Step10 | `prompts/step10/forecaster_product.schema.json`, `analysis_history_snapshot.schema.json`, `wiki_explanation.ko.md`, `wiki_explanation_response.schema.json`, `wiki_result.schema.json` |

프롬프트는 LLM 역할과 표현·근거 제약을 정의하고, Python·JSON schema가 최종 수용가능성을 판정한다. 프롬프트의 문장만으로 결정론 검증을 대체하지 않는다.

## 4. 중요한 계약 경계

### 4.1 Step04 정량 범위와 복구 단위

- `majority + not_strengthen` 정량 계약에 필요한 Step05 실행 가능 운영권역이 고정된 후보영역과 겹치지 않으면 `CANDIDATE_QUANTITATIVE_SCOPE_UNAVAILABLE`로 판정한다. 이는 해당 명제의 실행 범위가 없는 후보 단위 제약이다.
- 후보영역을 넓히거나 옮기고, 정량 명제를 정성 문장으로 바꾸거나 극성을 뒤집어 통과시키지 않는다. Check 하나를 재생성해도 후보 범위 제약은 바뀌지 않으므로 원래 후보·가설 컨텍스트에서 계획 chunk 전체를 bounded budget으로 재생성한다. 같은 상태가 반복되면 `STEP04_CANDIDATE_CHUNK_REPAIR_NONPROGRESS`로 중단한다.
- 독립적인 국소 Check 계약 오류는 기존처럼 해당 Check 전체를 재생성한다. 수치 명제를 지원하는 운영권역과 입력이 있을 때의 기존 정량 검증은 유지한다.
- Step04 단계 체크포인트는 입력·프롬프트·스키마·provider 구성을 포함한 지문으로 재사용 여부를 확인한다. 이 수정은 해당 매칭·재개 절차를 바꾸지 않았다.

- 2026-11-26 변경(`main=c619c10` 기반): 후보별 시간 가용성과 제품별 허용 시각의 교집합을 계획 입력·검증·확장에 사용하고 개요 참조 시각과 상세 진단 실행 시각을 구분한다.
- `quantitative_execution_options`는 실제 사용할 수 있는 모드·기상요소·제품·정량 feature·시각을 안내한다. 정량 계약의 필수 범위와 Step07 검증은 유지한다. 영상 전용 진단은 실행 불가능한 정량 값을 만들지 않는다.
- 정량 계약 관련 Check 복구가 반복 실패하거나 기존 예산을 소진하면 기존 계획 chunk 복구 경로로 전환한다. 무관한 오류의 기존 중단 정책, 전체 복구 예산, Step01~10 입출력 구조 및 감시등급 기준은 유지한다. 프롬프트 지문 변경으로 Step03 패키지 재생성이 필요하다.

### 4.2 직접 강수 신호

- 후보를 위해 **Step04 SYSTEM 직접강수 존재 확인 anchor**가 있어야 하며, 현재 운영 정책상 육상·해상 운영권역의 **6시간 강수량 1.0 mm 이상** 여부를 독립 확인한다.
- 직접 강수 `confirmed`와 수분·수렴·상승 등의 환경 `confirmed`를 동일시하지 않는다.
- 후보 원시 위치, 대표 강수 객체, 실제 환경 결합 위치를 분리하여 공간을 과장하지 않는다.
- Step07은 핵심시각별 운영권역 중첩, 유효 강수값, scope 메타자료를 구분한다. 평가한 어느 핵심시각에서든 기준을 만족하면 직접강수 존재 신호가 성립할 수 있다. 기준 미충족을 강수 미관측으로 해석하려면 전체 핵심시각 평가가 완결되어야 한다. 미완결이면 `unavailable` 또는 `incomplete`로 유지한다.
- 필수 Step05 scope 요약이 누락되면 평가 불가 상태를 생성한다. 불완전 평가에는 결정론적 validator가 `insufficient_evidence / indeterminate`만 허용하며, 위반 시 bounded grounding retry를 수행한다. Anchor 지문에는 `scope-availability-v1` 계약 버전이 들어가 기존 Anchor 체크포인트를 다시 평가한다.

### 4.3 Check와 3회 판독

- Step07은 확인항목에 대해 3회 독립 판독 후 구조화 합의·소수 이견을 보존한다.
- 반대·제한 근거를 표시하고 특정 판독의 예측 시각·물리량·권역·의미를 고정한다.
- 응답에 값이 존재해도 미사용 상태(`available_but_unusable`)이면 Step08이 결론에 임의 반영해서는 안 된다.
- 정량 selector는 성공한 Step05 근거의 허용 namespace에 있는 request·feature·region·forecast hour·statistic 조합을 사용해야 한다. selector가 중복되거나 근거 namespace를 벗어나면 검증·복구 대상으로 처리한다.
- Check 입력 지문에는 요청 및 Step05 결과·이미지, prompt/schema, provider·ensemble 계약과 직접강수 Anchor 문맥이 포함된다. 관련 입력·범위 평가가 달라져 지문이 바뀌면 해당 체크포인트를 재사용하지 않고, 영향을 받지 않은 일치 체크는 재사용할 수 있다.

### 4.3.1 2026-11-13 Step07 정량연결 수정의 적용 상태

- **당시 확인된 GitHub `main` (`15b0e07`)**: `majority + not_strengthen` 수렴 정량 연결 기능이 구현되어 있고, `majority + strengthen`에서 정량 범위가 `null`이면 모델이 정량 관계를 직접 작성해야 한다. 이 문서 갱신 시점에는 신규 강화 연결 수정이 공개 `main`에 **미반영**임.
- **사용자 운영 적용 확인(병합 예정 수정본)**: Step04에 명시된 두 시각과 `convergence925_1e5_s`의 후보 중첩 운영권역 범위가 유일하고 유효한 경우 기존 Step05 선택자·비교 함수로 자료를 연결. 값의 방향에 반하는 AI 결론은 기존 검증으로 거부. 모호하거나 자료가 누락된 레거시 범위는 임의로 유추하지 않음.
- 수정본 파일: `func/step07/checks_analysis.py`, `checks_context.py`, `checks_support.py`, `checks_validation.py`, `checks_workflow.py`, `prompts/step04/candidate_plan.ko.md`. Step05 자료 생성·Step08~10 계약은 변경 대상 아님.
- **운영 검증 경계:** 사용자 정상 수행 보고가 있지만 수정 후 전체 로그·웹 결과 독립 검증은 수행하지 않았으며, 코드가 Git에 병합된 후에는 본 항목을 현재 상태에 맞춰 갱신해야 함.

### 4.4 환경 지속성과 P1 수정

- Step04 내부 local `phase_keys`는 `chunk01:P02` 등 비의미적 식별자일 수 있음.
- 공식 `analysis_phases[].phase_type=post_peak`를 Check의 `phase_ids` 및 `intent_contract`, `atomic_claim_contract`와 대조해 후속 환경 Check를 식별한다.
- 단일 운영권역 정량값만으로 후보 전체 환경 지속성을 확정하지 않는다.
- `limited`는 **검증 가능한 제한 근거**가 있을 때, `insufficient_evidence`는 적격한 후속 환경 증거가 부족할 때 구분한다. 직접 강수 신호는 유지할 수 있다.

### 4.5 Step08 종합과 Step09 최종 게시 게이트

- Step08은 직접강수 SYSTEM Anchor를 별도 계약으로 읽는다. 완전하고 사용할 수 있는 Anchor의 `observed`는 `confirmed`, `partially_observed`는 `partial`, `not_observed`/`opposite_observed`는 `not_confirmed`로 매핑한다. Anchor 평가불능·무효·미분류 상태는 `insufficient_evidence`로 둔다.
- Step08은 usable한 Step07 Check의 증거 참조를 사용하고 지지·반대 근거와 uncertainty를 별도 구성한다. 직접강수, 선행 환경 지지, 환경 지속성은 서로 다른 상태로 유지하므로 직접강수 상태가 불충분해도 선행환경 신호의 적격성을 별도로 검토할 수 있다.
- Step09는 Step08 출력만으로 게시하지 않고 Check 참조·근거 일치·상태·강수·후속 설명을 다시 검증한다.
- `display_tier`: `priority` / `elevated` / `general` / 비표출(결과 구조·규칙에 따름).
- `validation_status=valid`는 계약 검증 통과를 뜻하며 표출을 보장하지 않는다. `should_surface` 및 표출 등급은 검증 상태와 별도로 운영 게이트를 거친다. `validation_status=blocked`가 있으면 정상 Step09 게시 완료로 처리하지 않는다.
- 감시등급은 전문 예보관의 특보·예보 판단과 별개임.

## 5. 예보관용 웹 배포

```text
Step10 → daou/<init>/ (영구 보존)
           ├── index.html
           ├── forecaster_product.json
           └── assets/...

WEB_PUBLISH → /var/www/html/.releases/<init>_<build-id>/
           → validate_web_release.py 검사
           → /var/www/html/<init> 심볼릭 링크 전환
           → /var/www/html/latest 심볼릭 링크 전환
```

- 새 release를 먼저 별도 위치에 복사·검증하고 최종 링크를 교체해 중간에 이미지만 깨지는 구간을 줄인다.
- 동일 init 재게시 뒤에는 페이지의 내용이 바뀔 수 있으므로 과거 실행결과 비교는 `analysis_history`와 당시 스냅샷을 사용한다.
- `CLEANUP`은 런타임 보존 정책에 영향을 줄 수 있으므로 과거 디버깅자료가 필요한 경우 실행 전에 주의한다.
- 페이지가 텍스트로 조회되는 것만으로 이미지를 실제로 불러오고 JS 버튼/그래프가 정상 동작한다는 증거가 되지 않는다.

### 5.1 PR #5 런타임 정리 정책 (현재 `main`)

- `scripts/run_pipeline.ksh`의 기본 `CLEANUP_RETENTION_DAYS=4`는 UTC 날짜 기준 D0~D4를 보호한다. 기한이 지난 자료라도 **완료·게시 및 경로 안전 조건**을 확인한 대상만 정리 계획에 포함된다.
- `scripts/cleanup_runtime_data.py`에서 정리 가능한 경로는 `dain/<init>`와 `daio/<init>`이다. `daou`, 웹 배포 경로 및 `logs`는 삭제 대상이 아니다. 심볼릭 링크 및 보호 경로의 상세 검사는 코드 기준을 따른다.
- 이 항목은 **Git 코드에서 확인한 정책**이며, 이번 문서 작업에서 실제 삭제/복구를 수행해 검증한 기록은 아니다.

## 6. 현재 코드에 대해 부정확하게 기술하면 안 되는 내용

- 범용 Agent 프레임워크(Hermes 등)를 반드시 사용했다는 주장 — **근거 없음**. 시스템의 Agentic 특성은 단계별 계획·증거 생성·검증·후속 행동의 분리된 workflow에 있음.
- Step07 다수결을 확률예측 또는 수치모델 ensemble이라고 표현하는 주장 — **부정확**.
- 후보별 6시간 최대강수량을 해당 권역 전역 또는 도시별 대표값으로 표현하는 주장 — **부정확**.
- 지속성 판단 제한을 기상현상 부재·강수 자체 부정으로 해석하는 주장 — **부정확**.
- 모든 프롬프트·스키마와 소스가 10월 30일에 수정됐다는 주장 — **부정확**. P1 실코드 변경은 4개 파일뿐.
