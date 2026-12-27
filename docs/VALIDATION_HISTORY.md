# 실행·검증 이력

2026-12-27 KST 갱신 · [기준 커밋 d7c838d](https://github.com/hamian84/AIFSHeavyRain/commit/d7c838d88a256c1c166a6329203dbe2ba0b5f16b) · v03·v04 병합 전 검토본

## v03·v04 검증 범위 요약

| 2026122600 검증 대상 | 확인 결과 | 해석 범위 |
|---|---|---|
| 15:58 KST 운영본 재생 | Step09 유효 3건, 표출 2건 | 기존 게시 결과 대조 |
| 격리 연계 시험 | F048 신규 판독과 기존 Check 28건을 결합해 유효 3건, 표출 3건 | 풍향 해석과 Step08 재생성 효과가 함께 포함됨 |
| Step04 | 기존 후보로 필수 직접강수 7건 모두 연결 확인 | 새 AI 후보 탐지 및 새 출처 저장은 이 시험에서 미검증 |
| Step08 정량 답변 | 최대 강수량 표현 인식 코드와 기존 오류 회귀 기록 확인 | 최초 실패 응답 전체의 재현 여부는 미확인 |

아래 시험 명령 중 `tmp/`의 회귀 스크립트와 복구 패치는 당시 서버에서만 사용한 자료다. 공개 저장소만으로 해당 명령을 그대로 재현할 수 없다. 여러 초기시각의 재현성과 관측 대비 예측 성능은 별도 검증 대상이다.

**이전 기준일:** 2026-11-26(KST; Step04 재수행 및 운영 웹 검토 추가. 이전 검증 기록은 당시 기준으로 보존). 초기시각(init)은 UTC `YYYYMMDDHH`를 사용하며 웹 표출 시간은 KST다. 이 문서는 실행 스냅샷과 검증 계약의 일치 여부를 기록한다. 관측 대비 예측 정확도 검증은 이 자료에 포함되지 않는다.

## 1. 검증 범위·원천

- 2026-10-27 12UTC~10-29 00UTC 수정 **전**: `daio(20261029-120756).zip`
- 위 4개 초기시각 Step08~10 수정 **후**: `daio(20261029-160538).zip`
- 신규 `2026102912` 전체 실행: `AIFSHeavyRain_daio(6).zip`
- 운영 사이트 각 `/YYYYMMDDHH/` 페이지: 결과 텍스트·감시등급·시각·강수 수치 조회.
- GitHub P1 코드: `2f5a1a1` 및 병합 `4b66fc3`.

로컬 업로드 ZIP은 **Git에 첨부하지 않는다**. 자세한 SHA256은 [근거 등록부](EVIDENCE_REGISTER.md) 참고.

## 2. P1 수정 전후, 동일 초기시각 4회 비교

### 2.1 실행상태 요약

| init (UTC) | Step07 Checks | Step09 유효·표출 | 차단 | 수정 전 지속성 limited | 수정 후 limited | Step08 수정 후 재시도 |
|---|---:|---:|---:|---:|---:|---|
| `2026102712` | 23 | 3/3 | 0 | 1 | 2 | 의미 0 / 언어 0 / observable 0 |
| `2026102800` | 31 | 4/4 | 0 | 1 | 1 | 의미 1 / 언어 0 / observable 0 |
| `2026102812` | 29 | 4/4 | 0 | 0 | 1 | 의미 1 / 언어 0 / observable 0 |
| `2026102900` | 27 | 4/4 | 0 | 0 | 1 | 의미 1 / 언어 0 / observable 0 |
| **합계** | **110** | **15/15** | **0** | **2** | **5** | **의미 3** |

모든 재수행에서 Step08 `reused_candidates=0`. `run_status.json`의 `step01~07=not_started`와 `pipeline_status=partial_completed`는 **이번 작업에서 그 단계를 재실행하지 않았다는 뜻**이며, 기존 Step02~07 산출물은 두 ZIP 사이에서 동일하다. 이를 ‘원시 단계 실패’로 기록하지 않는다.

### 2.2 환경 지속성 판단 변화

| init | 후보 | 관련 Check | 수정 전 | 수정 후 | 판독 의미 |
|---|---|---|---|---|---|
| `2026102712` | CAND_002 | `CHK_CAND002_05` | 근거 부족 | 제한 | 후속 하층 수렴 축소 |
| `2026102812` | CAND_002 | `CHK_CAND002_06` | 근거 부족 | 제한 | 후속 925 hPa 수렴대 축소 |
| `2026102900` | CAND_001 | `CHK_CAND001_04` | 근거 부족 | 제한 | 후속 700 hPa 상승운동 소멸·하강 전환 |

나머지 12개 후보의 환경 지속성 상태는 변경되지 않았다. `confirmed`는 전후 0개다. 수정 전 13개 `insufficient_evidence` → 수정 후 10개.

### 2.3 감시등급 유지 여부

| init | `priority` 중점 | `elevated` 우선 | `general` 일반 | 전후 등급 변경 |
|---|---:|---:|---:|---|
| `2026102712` | 1 | 2 | 0 | 없음 |
| `2026102800` | 2 | 2 | 0 | 없음 |
| `2026102812` | 2 | 2 | 0 | 없음 |
| `2026102900` | 1 | 2 | 1 | 없음 |
| **합계** | **6** | **8** | **1** | **0건** |

### 2.4 P1 수정과 직접 무관한 재생성 변동

- `2026102900/CAND_002`: `environment_support_status`가 `partial` → `confirmed`, 이에 따른 `signal_class` 변화. Step07 근거 자체는 같음. 동일 입력 재생성에 따른 **LLM 종합판단 변동**이며 지속성 제한 근거 인정 결과와 혼동하지 않는다.
- `2026102900/CAND_004`: 최종 후보명 표현의 공간적 세부성이 이전보다 감소한 사례. 근거 정합성 판단과 후보명 문장 재현성을 구분할 필요가 있다.
- `2026102812/CAND_001`: 웹 `감시 판단 이유`에 **내부 표출 계약 설명에 가까운 표현**이 노출됨. 검증 상태는 `valid`였으나 예보관용 자연어 품질은 후속 보완 필요.
- 웹의 이전 분석과 비교 영역은 `2026102800`, `2026102812`, `2026102900`에서 확인; `2026102712`에서 확인되지 않은 이유는 현재 자료로 확정할 수 없음.

## 3. 2026102912 신규 전체 수행 검증

| 항목 | 값 | 증거 |
|---|---:|---|
| Step01~10 | `completed` | `run_status.json` |
| Step07 Check | 25 | `step07/pass2_check_results.json` |
| Step08 후보 | 3 | `step08/pass2_result.json` |
| Step08 의미·언어·observable 재시도 | 각각 0 | Step08 run_status.summary |
| Step09 유효·표출 | 3/3 | `step09/operational_result.json` |
| Step09 차단 | 0 | Step09 summary |
| Step10 웹 생성시각 | 2026-10-30 06:46 KST | 게시 페이지 |
| 환경 지속성 `limited` | 0 | Step08/09 결과 |
| 환경 지속성 `insufficient_evidence` | 3 | Step08/09 결과 |

### 후보별 게시 판단

| 후보 | 최종 등급 | 환경 지지 | 환경 지속성 | 대표 6h 최대강수량 및 대표 운영권역 |
|---|---|---|---|---|
| CAND_001 대한해협 강수 | `general` | `partial` | `insufficient_evidence` | 동해남부 19.0 mm |
| CAND_002 서해남부 강수 | `priority` | `confirmed` | `insufficient_evidence` | 서해남부 19.8 mm |
| CAND_003 남해동부 강수 | `priority` | `confirmed` | `insufficient_evidence` | 남해동부 27.9 mm |

대표 운영권역 최대값과 후보의 전 영역 최대값은 같지 않을 수 있다. 위 수치는 감시시간축에서 표출된 수치다.

### Step07 다수결·수렴 부호 일관성

- 25 Check 중 23건 3/3, 2건 2/3 판독으로 당시 검토됨. 소수의견 보고서에는 **결과 상태 이견 2건 + 위치 관련 이견 1건**으로 총 3개 설명이 포함될 수 있음.
- CAND_001의 925 hPa 권역평균 2026-10-30 03→09 KST를 비교한 후속 강제력 Check에서 `수렴 강화 아님` 9/9와 실제 `수렴 약화`, `수렴→발산`, `발산 약화`를 구분. 음수의 절댓값이 작아지는 것을 `수렴 강화`로 오분류하지 않도록 검증 계약 유지.
- CAND_001의 모델 강수는 존재하지만 4개 환경요소의 한 격자 또는 운영권역 완전 중첩을 확정하지 않아 `partial` 및 `general`로 표시.

### 숫자·위치 검증 주의

- 6시간 강수량의 특정 격자 최대값을 예보 구역 전체의 강수량으로 일반화해서는 안 된다.
- `2026102912`의 남해동부 강수는 경남·전남 육상 격자에도 큰 강수가 포함되어 있으나, 첫 화면 이름이 해상 중심임. 육상 영향 관련 메모는 `KNOWN_ISSUES.md`에 기록.
- 같은 유효시각을 비교한 다른 init 예측은 일치도/변화를 볼 수 있으나 동일 강수계 이동·발달의 확정 근거는 아니다.

## 4. 2026102912 운영 완료의 의미와 미검증 범위

**확인된 범위:** 5개 초기시각의 실행 상태·JSON 계약, P1 4회 재실행의 후보별 판단 및 웹 텍스트 일부.

**확인되지 않은 범위:** 관측 대비 적중·오경보·POD/FAR/CSI, 모든 예측기간/계절/강수사례의 재현성, 모든 이미지의 HTTP 200과 실제 브라우저 렌더링, JS 상호작용 전수 테스트, API 장애/중단/재시작 주입 시험, 보안 침투 테스트.

운영사례에서 정상 완료한 사실과 연구 검증에서 예측 성능을 입증했다는 주장은 구분한다.

## 5. 2026110300 Step04 및 Step07~10 재실행

기존 로컬 실행 결과만 읽어 확인했으며 파이프라인을 다시 실행하거나 운영 산출물을 수정하지 않았다. 아래 운영 결과는 마지막 Step07 assessment guard를 추가하기 전 저장된 자료다. 주요 파일의 SHA256은 [근거 등록부 R-005](EVIDENCE_REGISTER.md)를 참조한다.

### 단계별 실행 결과

| 단계 | 저장 결과 | 해석·제한 |
|---|---|---|
| Step01~03 | 완료 | 입력·개요·Step04 요청 패키지가 저장됨 |
| Step04 | 완료; 후보 3, 진단 요청 15, provenance 사용 가능 | `mandatory_direct_signal_audit`: required 11, covered 5, missing 6, `all_required_anchors_covered=false`. 후보 근거 포괄률 미완료를 운영 1.0 mm/6h 임계치 실패와 동일시하지 않음 |
| Step05~06 | 진단 요청 15 성공; Step06 후보 3, Check 17 | 진단 영상·수치 산출과 패키지 입력이 존재함 |
| Step07 | Check 17; Check별 독립 판독 3회; unanimous 11, majority 5, unresolved 1 | minority report `member_count=3`, `entries=7`; grounding retry 2, language retry 0, quantitative relation selector 자동수정·자동교정·실패 각각 0 |
| Step08 | 후보 3; 재사용 0; semantic retry 1 | Step07 직접강수 Anchor 상태를 후보별 종합에 전달함 |
| Step09 | valid 3, blocked 0, surfaced 1 | 계약 검증 통과가 표출을 보장하지 않으며 후보 2개는 hidden |
| Step10 | 제품 `published`; 후보 3 중 1개 표출; 자산 16; 분석 이력 생성 | 로컬 `daou/2026110300`의 `index.html`과 `forecaster_product.json` 존재를 확인함 |

### Step08~09 후보별 전달

| 후보 | 직접강수 | 환경 지지 | 지속성 | 물리 일관성 | Step09 |
|---|---|---|---|---|---|
| CAND_001 | `confirmed` | `confirmed` | `insufficient_evidence` | `conditionally_coherent` | `priority`, 표출 |
| CAND_002 | `confirmed` | `not_confirmed` | `not_applicable` | `conditionally_coherent` | `hidden` |
| CAND_003 | `insufficient_evidence` | `partial` | `limited` | `incoherent` | `hidden` |

CAND_003의 `CHK_CAND003_07`은 `uncertain / indeterminate`이며, uncertainty는 후보영역과 겹치는 운영권역 강수 기준의 완전 평가가 불가능했다고 설명한다. 제품 `current_action`도 강수 존재를 확정하기 어렵다고 기술한다. 한편 `final_assessment`에는 고정 분석영역 안에서 강수영역이 확인되지 않았다는 문장이 있다. 공간 범위가 서로 다를 수 있으므로 오류로 확정하지 않고, 예보관 화면에서 기준 평가범위와 후보영역 설명이 구별되는지 추가 확인 대상으로 기록한다.

### 재현·검증 범위

- 회귀 테스트 `tests/test_step04_unavailable_majority_scope.py` 10건과 `tests/test_step07_direct_precipitation_scope_availability.py` 13건, 총 23건 통과. 프로젝트 Conda Python 3.13.13으로 전체 `unittest` discovery 실행.
- `compileall -q func/step04 func/step07 tests`와 `git diff --check` 통과.
- 실제 `2026110300`의 JSON 결과와 로컬 웹 제품을 대조했다. 운영 URL은 도구에서 불러오지 못했고 별도 브라우저 자동화도 수행하지 않아 웹 렌더링·이미지 HTTP 응답·JavaScript 상호작용은 확인하지 않았다.
- 실행 완료와 계약 검증은 해당 실행의 산출 상태만 보증한다. 마지막 Step07 assessment guard의 운영 적용 여부는 확인하지 않았다. Step04 미연결 anchor 6건, CAND_003 표현 범위, 관측 대비 적중률·오경보율 및 전체 기상학적 타당성은 별도 검증 대상이다.

## 6. 2026110600 Step08 오류 및 재수행 대조

### 실제 실행 로그(`logs.zip`)

| 구분 | 기록(UTC) | 결과 |
|---|---|---|
| 최초 Step08 | 2026-11-06 09:02:54 | `CAND_002 / ENVIRONMENT_PERSISTENCE_INVALID`로 실패, 전체 파이프라인 중단 |
| 후속 Step08~10 | 2026-11-06 12:15:09~12:17:35 | Step08·09·10 완료, `PIPELINE_OK` |
| 후속 Step08 | 2026-11-06 12:17:27 | 후보 3, 체크포인트 재사용 1·신규 2, 재시도 0 |
| 후속 Step09 | 2026-11-06 12:17:29 | valid 3 / blocked 0 / surfaced 2 |

### `daio(2).zip` → `daio(3).zip` 비교

- 동일: Step04~07 산출물, `run_status.json` SHA-256 `864d5b9f9750b66d91b111a7d4893484644056370aa5a43ef858ab3143eda6a2`.
- 변경: `step08/pass2_result.json` SHA-256 `21cdf6fc98b1db358372f2f638044b55ea899b2846c6b52a8cf954f805b6da5e` → `42c3ba2b54497a3182dcc51f21b966d9df8e578a632208fa2adc759564fbc154`.
- 변경: `step09/operational_result.json` SHA-256 `ceb9631dbe6d21851a94f1e5f5aa680cbbf67db96017f809157c5f4d3dc4c07f` → `e287889a1d99dde4915d2682509936073061b8f87cf9aa78587cc04368d0d7e4`.
- 최신 Step08/09 파일의 ZIP 시각은 2026-11-06 22:12:36/22:12:38 KST다. 이 시점의 로그는 `logs.zip`에 포함되지 않았다.

| 후보 | 직접 강수 | 환경 존재 | 환경 지속성 | Step09 | 표출 상태 |
|---|---|---|---|---|---|
| `CAND_001` 동해중부 | `confirmed` | `confirmed` | `limited` | `valid` | `elevated`(우선 확인) |
| `CAND_002` 서해남부 서부 | `confirmed` | `not_confirmed` | `not_applicable` | `valid` | `hidden`(비표출) |
| `CAND_003` 동해남부 | `confirmed` | `partial` | `insufficient_evidence` | `valid` | `general`(일반 감시) |

### 검증의 한계

- `CAND_002`의 환경 미확인/지속성 미적용 조합은 현행 검증 계약과 일치한다. Step07 Check 22건 중 합의 미성립 1건은 설계된 제외 처리다.
- **Step08·09 JSON 검증 통과를 동일 오류의 재발 방지 입증이나 기상학적 정확도 검증으로 해석하지 않는다.**
- 운영 서버에서 미커밋 변경된 실제 코드 Diff, 최신(22:12 KST) 실행의 로그, 최신 Step10 제품 재생성·웹 게시, 브라우저 내 PNG/JS 동작은 확인 대상이다.

## 7. 2026111112 Step07 정량 선택자 오류 수정 검증 (2026-11-11~13)

### 실패 원본과 수치 확인

- **원본:** 사용자 업로드 `AIFSHeavyRain_daio.zip` (SHA256 및 근거 파일 경로는 [EVIDENCE_REGISTER.md](EVIDENCE_REGISTER.md)의 R-006 참조).
- **오류:** `CAND_002 / CHK_CAND002_05 / BND_642E5798D6AC520A`; 첫 번째 판독은 복구, 두 번째 판독은 성공, 세 번째 판독에서 `QUANTITATIVE_RELATION_MISMATCH` 후 `QUANTITATIVE_CLAIM_INVALID`이 재발하며 Step07 실패(2026-11-11 21:58:54 UTC).
- **Step05 유효 자료:** `REQ_CAND002_005`, `convergence925_1e5_s`, F054·F060·F066·F072. F054→F072의 공통 운영권역 18개 중 물리적 수렴 강화 8개, 비강화 10개(부호 의미 고려). 이 집계는 전체 기간 중 모든 시각의 기상학적 지속성을 확정하는 결과는 아님.

### 수정본의 정적·연결 회귀검증

| 검사 | 결과 | 증거 범위 |
|---|---|---|
| 실패 진단과 동일한 Check의 데이터 선택자 연결 | 통과 | Step05 기반 정량 선택자 36개·비교 관계 18개 |
| 잘못된 `feature_id` 및 수치 비교 관계를 원자료 기준으로 교정 | 통과 | 저장된 오류 진단 4건의 구조를 이용한 소스 연결 검증 |
| 실제 8/18 강화인데 `observed`로 주장한 판정 | 거부 확인 | `QUANTITATIVE_EXPECTED_STATE_MISMATCH` |
| 같은 자료에 맞는 `opposite_observed` 판정 | 정량계약 통과 | 실제 AI 응답의 전체 문장 검증을 의미하지 않음 |
| 명시적 강화 계약·기존 비강화 계약·누락/중복 자료 | 통과 | 범위 검증 및 기존 기능 회귀검증 |
| Python 구문 및 `git diff --check` | 통과 | 수정본 제공 시점의 파일 검사 |

### 실제 운영 재수행 상태와 한계

- **사용자 확인:** 2026-11-13, 수정 내용을 적용한 후 "문제없이 수행되는 걸 확인"했다고 보고.
- **독립 확인 여부:** 수정 후 운영 `run_status.json`, 단계별 로그, 전체 Step07 앙상블·Step08~10 산출물 및 운영 웹 결과는 이번 문서 작업에서 추가로 확보하지 않았다. 따라서 완료 시각·후보 수·Step09 표출 수 등 세부 수치는 기재하지 않음.
- **Git 상태:** 문서화 시점의 공개 `main`은 `15b0e07`이며 이번 수렴 강화 정량연결 수정은 Git 반영 예정. 사용자 운영 성공 보고를 Git 병합 완료나 예측성능 검증과 동일시하지 않음.

## 8. 2026111312 Step04·Step08 수정 및 사용자 시험 완료 보고 (2026-11-14~15)

### 장애와 변경의 직접 관련성

- **Step04**: `init=2026111312`, `CAND_001`, 후보 분석계획의 `HYPOTHESIS_CHECK_ROLE_CONFLICT`. continuation Check 지문의 원자 명제 구분, 최종 병합 정규화의 chunk 승인 전 재사용, 가설 근거 역할 충돌 시 전체 chunk 재생성 경로를 수정. 정규화 버전 `1.0.0 → 1.0.1`.
- **Step08**: 동일 초기시각에 Step07 정상 완료 후 `OBSERVABLE_IDENTITY_INVALID` 발생. TCW 상세자료가 있어도 종합판단에 사용 가능한 Step07 판독이 없으면 상태·변화·공간구조를 확인된 사실로 단정할 수 없다. 최초 AI 입력의 물리량별 사용 가능 근거 계약 전달과 오류 재생성 시 필드 경로 보존을 수정.
- Step04와 Step08의 **AI 기상학적 판단, 자료 검증 기준 및 재시도 횟수는 유지**. Step07·09·10 데이터 계약을 별도 변경하지 않음.

### 검증 구분

| 항목 | 확인 상태 | 근거·한계 |
|---|---|---|
| Step04 수정본의 코드 단위 시험 | 제공 당시 통과 기록 | 중복 지문 오판 재현·수정, 동일 Check 재사용, 모의 AI chunk 복구, 재시도 소진, Python 문법 및 diff 검사. 이 문서 작업에서 코드를 다시 실행하지 않음 |
| Step08 수정본의 코드 단위 시험 | 제공 당시 통과 기록 | TCW 근거 계약 전달, 오류 필드 경로 보존, 연직바람시어 복구 지시 유지, Python 문법 및 ZIP 무결성 검사. 전체 운영 재호출은 해당 수정본 제공 시 미수행 |
| 사용자 시험 | **2026-11-15 완료 보고** | 사용자가 Step04·Step08 수정 코드로 시험을 마쳤다고 알림. 시행 초기시각, 사용 명령, 단계별 정상 종료 로그는 이 문서 작업에 별도 제출되지 않음 |
| `2026111312` 동일 초기시각 재수행 정상 여부 | **독립 확인하지 못함** | 사용자 완료 보고만으로 오류가 해당 초기시각에서 재현성 있게 해결됐다고 단정하지 않음 |
| 수정 코드의 GitHub `main` 병합 | **미반영** | 2026-11-15 확인 기준 `main=8afd3c3`. 운영 서버 적용 사실과 Git 병합은 구분 |
| 관측 기반 예측성능 | **시험 대상 아님** | 시스템의 코드/계약 시험과 POD·FAR·CSI 등 기상학적 성능 검증은 별도 절차 |

**후속 확인:** 운영 시험이 확정된 범위를 기록하려면 실제 `run_status.json`, Step04·08 종료 로그, 관련 후보 상태 및 Step09~10 연결 결과를 확보해야 한다. 로그가 없다는 이유로 사용자 시험 완료 보고 자체를 부정하지 않는다.

## 2026-11-18 독립 종관 확장 소스 검증

실행: 별도 Python 3.12, 합성 위경도 격자와 임시 PNG 기반 7개 단위시험 통과.
검증: Step03 플래그/제품 노출, Step05 3종 지도 생성·유한값·정량, 산출물 JSON schema, Step07/08 기능 계약·설명 전용 근거 격리, Step10 참조 자산 생성 및 종합판단 HTML.
정적: Python 구문, JSON/YAML 호환성, git diff --check.
미실행: 실제 AIFS 2026111800 GRIB·AI 모델·Step01~10 통합·최종 브라우저 및 AWS 운영 게시. 성능향상/운영 안정성 전체 인증 아님.

## 2026-11-19 시험서버 `2026111812` 종관분석 검증

- 초기시각은 2026-11-18 12 UTC, 21 KST다. 기준 SHA는 `9c93f0bf525878fe35509d149e5383cf3174b195`, 브랜치는 `feature/synoptic-upgrade-20261118`이다. `AIFS_ROOT`의 물리 경로는 `/mnt/d/99.project/31.AIFSHeavyRain`이다. `WEB_PUBLISH=False`, `CLEANUP=False`로 실행했다.
- 이전 결과는 `logs/2026111812/baseline-synoptic-off-CdTM4Q.tar.gz`에 보존했다. Step04 후보 3개·요청 17개, Step05 진단 PNG 35개, Step07 Check 16개, Step09 유효·표출 3개와 `priority`·`elevated`·`general` 각 1개, Step10 등록 자산 19개를 확인했다. 이전 로그에는 Step10 완료 뒤 `WEB_PUBLISH` 종료 코드 2가 기록돼 있다.
- Step01 수집기의 종료 코드는 0이었다. 기존 GRIB 337개 재사용, 신규 다운로드·실패는 각각 0개였다. Step02의 기존 개요 데이터와 PNG 26개를 사용했다. 재생성한 Step03은 종료 코드 0이었고, 20개 가용 예측시각(F006~F120)과 `synoptic_support`를 제공했다.
- 실제 GRIB의 F036, F108, F120에서 `msl`, 10 m 바람 두 성분, 500 hPa 기온·지위, 300 hPa 바람 두 성분·지위를 디코딩했다. 122~133°E, 30~41°N에서 제품별 2,025개 유한 격자점을 확인했다. Pa→hPa, K→°C, 두 풍속 성분으로 계산한 풍속의 최소·최대가 렌더러 통계와 일치했고 PNG 9개가 읽혔다. 원시 지위의 단위는 m²/s²였다.
- 첫 활성화에서 제한 환경의 Codex CLI가 읽기 전용 파일시스템 오류로 종료됐다. 승인된 환경에서 Step04를 실행한 첫 결과는 후보 2개·요청 10개·종관 요청 0개였다. 후보 시간창에 맞는 종관 개요를 계획에 전달하자 모델이 후속 실행에서 종관 요청을 선택했고, `product_id` 허용값 누락으로 Step04가 종료 코드 1을 반환했다. 최종 응답의 Check·요청과 OpenAI 호환 응답 스키마에 제품 ID를 추가했다.
- 계약 수정 뒤 Step04는 6분 31초에 종료 코드 0으로 완료했다. 패키지 `AIPASS1_FEA54459A2AE4FC1`에서 후보 3개, 가설 11개, Check 16개, 요청 16개, 질문 10개를 확인했다. 서해중부 해상 `CAND_002`의 `CHK_CAND002_04`는 `supplementary`와 `context`이며 `REQ_CAND002_005`로 F102·F108의 종관 기압배치 변화를 검사한다.
- Step05는 종료 코드 0으로 요청 16개를 처리하고 진단 PNG 38개를 생성했다. 이 가운데 종관 PNG는 6개, 시간열 정량 항목은 3개이며 항목별 두 시각의 최소·최대가 있다. 실제 요청영역 123.0~128.5°E, 35.0~38.5°N에서 제품별 345개 격자점을 대조했다. Step06은 종료 코드 0이며 Check·요청 ID와 PNG 6개의 SHA-256이 일치했다.

| 기상장 | F102 · 11월 23일 03 KST | F108 · 11월 23일 09 KST |
|---|---:|---:|
| 해면기압 | 1,020.43~1,028.99 hPa | 1,019.25~1,028.13 hPa |
| 500 hPa 기온 | -25.89~-21.39 °C | -26.76~-19.13 °C |
| 300 hPa 풍속 | 39.73~50.93 m/s | 48.49~60.94 m/s |

500 hPa 지위고도의 범위는 F102에서 5,534.37~5,642.07 gpm, F108에서 5,521.93~5,651.79 gpm이었다. 300 hPa 지위고도는 각각 9,041.13~9,231.95 gpm과 9,039.61~9,263.62 gpm이었다. 두 시각 모두 원시 `z`를 9.80665 m/s²로 나눴다.

- Step07 종관 Check의 독립 모델 판독 3회가 `observed`로 일치했다. 근거 상태는 `complete`이며 `usable_for_synthesis=true`였다. 합의 판독은 300 hPa 강풍대 재배치와 강화, 서쪽의 상대적 저압과 동쪽의 상대적 고압 사이 등압선 배치 변화를 근거로 인용했다.
- Step08은 `H_CAND002_03`의 지지 근거로 `CHK_CAND002_04`를 참조하고 종합판단에 지상 등압선 배치와 300 hPa 강풍대의 재배치·강화를 설명했다. 이전과 이번 실행 모두 F108 서해중부 광역의 최대 6시간 강수량을 10.5 mm로 확인했다. 이번 결합 Check는 동반 신호를 판독했으나 구체적인 위치 합의가 없어 환경 지지를 `confirmed`에서 `partial`로 판단했다. 종관 Check ID는 운영 신호의 구조화 근거에 포함되지 않았다.
- Step09는 후보 3개를 모두 유효로 판정했고 서해중부 해상과 중부 내륙을 표출했다. 종관 Check를 포함하지 않은 동해 해상 후보도 등급이 달라졌다. 동일 사례에서 모델이 다시 선택한 후보 영역·검증 근거가 달라져 등급 변화의 구조적 인과효과를 이 시험 한 번으로 추정할 수 없다.

| 후보 | 이전 감시등급 | 이번 감시등급 | 이번 운영 판단 근거 |
|---|---|---|---|
| `CAND_001` 동해 해상 | `priority` | `hidden` | 강수영역의 연속성에 비해 수증기 공급 지속성과 강수·수렴·상승운동의 결합 근거가 부족함 |
| `CAND_002` 서해중부 해상 | `elevated` | `general` | F108 국지 강수는 확인됐고, 결합 위치·연속 이동·환경 지속성 근거는 제한됨 |
| `CAND_003` 중부 내륙 | `general` | `general` | F114 강수 핵과 F120 재편을 확인했고, 연속 이동과 후속 하층 지지는 제한됨 |

- Step10 첫 실행은 설명 전용 Check의 표출 역할 처리 순서 때문에 `PUBLICATION_ROLE_INVALID`, 종료 코드 2로 중단됐다. 역할 처리와 모바일 정량표 폭을 수정해 Step10만 재실행했고 종료 코드 0을 확인했다. 최종 JSON에 종관 자산 6개와 같은 자산을 참조하는 정량표 6행이 있다. 일기도 6개의 최종 PNG 해시와 최소·최대값을 Step05 결과와 대조했다.
- `validate_web_release.py`는 종료 코드 0이었다. 표출 후보 2개, 등록 자산 18개, HTML 참조 PNG 30개를 확인했다. Chrome 1440px와 390px에서 종합판단 안의 이미지 6개와 정량 행 6개, 상세분석, 서해중부 후보의 예보관 질문·답변 3개와 감시 시간축을 확인했다. 390px의 수치 줄바꿈을 모바일 행 레이아웃으로 해결했다. 브라우저 검증은 종료 코드 0이며 결과와 캡처는 `logs/2026111812/synoptic-web-render.json`, `synoptic-web-1440.png`, `synoptic-web-390.png`에 있다. 운영 웹 주소의 읽기 요청은 인증서 체인 검증에서 중단됐다.
- Step04~10 단계별 시간은 `pipeline.log` 기준 이전/이번 순서로 Step04 12분 05초/6분 31초, Step05 2분 25초/2분 32초, Step06 10초/4초, Step07 11분 14초/14분 20초, Step08 3분 04초/3분 23초, Step09 2초/9초, Step10 17초/최종 재실행 18초였다. 실행 설정, 체크포인트, 자료 선택과 AI 재시도가 달라 처리 시간 차이를 종관 기능의 비용으로 환산할 수 없다.
- 이번 Step04 후보 계획 복구는 3회였다. Step07은 16개 Check를 새로 판독했고, 만장일치 10개·다수결 6개·미합의 0개였다. 일반 Check 2개가 근거 검증 후 재시도됐고 종관 Check는 3회 독립 판독에서 완료됐다. Step08은 후보 3개를 새로 처리했고 의미·언어·물리량 재시도가 각각 0이었다. 종관 Check가 추가되면 해당 Check의 세 판독과 이미지 입력이 필요하다. `codex_cli` 실행에서는 토큰 사용량과 청구액이 기록되지 않았다.

### 실행 및 검사 명령

모든 파이프라인 실행에 `AIFSHR_ENABLE_SYNOPTIC_CONTEXT=1 WEB_PUBLISH=False CLEANUP=False`와 초기시각 `2026111812`를 전달했다. 단계별 스위치와 종료 코드는 `logs/2026111812/pipeline.log`에 있다.

| 명령 | 최종 종료 코드 |
|---|---:|
| `/opt/miniforge3/envs/aifsheavyrain/bin/python -m compileall -q func scripts tests` | 0 |
| `/opt/miniforge3/envs/aifsheavyrain/bin/python -B -m unittest discover -s tests -p test_synoptic_integration.py -v` | 0 · 7건 통과 |
| `ksh -n scripts/run_pipeline.ksh` | 0 |
| `ksh scripts/run_pipeline.ksh 2026111812` | Step01·03~10 최종 0 · Step02 개요 재사용 |
| `/opt/miniforge3/envs/aifsheavyrain/bin/python -B scripts/validate_web_release.py --release-dir daou/2026111812` | 0 |
| `git diff --check` | 0 |

### 이번 작업에서 수정한 파일

- 실행과 카탈로그 `scripts/run_pipeline.ksh`, `scripts/03_build_pass1_request.py`, `func/step03/pass1_request.py`, `func/shared/synoptic_policy.py`
- 계획 입력과 검증 계약 `func/step04/pass1_analysis.py`, `func/step04/pass1_support.py`, `func/step04/pass1_workflow.py`, `prompts/step04/candidate_plan.ko.md`, `prompts/step04/candidate_response.schema.json`, `prompts/step04/openai/candidate_response.transport.schema.json`
- 종합과 표출 `func/step08/synthesis_analysis.py`, `func/step08/synthesis_validation.py`, `func/step10/forecaster_product.py`
- 회귀검사 `tests/test_synoptic_integration.py`
- 문서 `README.md`, `CHANGELOG.md`, `docs/VALIDATION_HISTORY.md`, `docs/KNOWN_ISSUES.md`, `docs/SYNOPTIC_INTEGRATION.md`

## 2026-11-26 `2026112512` Step04 수정 후 운영 재수행 검토

| 근거 | 확인 결과 |
|---|---|
| 사용자 실패 로그 | Step03 OK, Step04 `QUANTITATIVE_SCOPE_CONTRACT_INVALID` (`chunk01:C04/CLM01`, `specific + weaken`) 및 `STEP04_ATOMIC_REPAIR_NONPROGRESS`, 02:01:52 UTC 실패 |
| 수정본 격리 시험 | Python 4개 모듈 compile, 기존 3개 후보의 compact/noncompact·권역 가용/불가 12개 격리 입력 사례(권역 겹침 helper 대역), 모의 provider 복구 3개 시나리오 통과(수정 보고서 기준) |
| 사용자 재수행 보고 | 완료 |
| 웹 직접 판독(W1) | 초기 2026-11-25 21:00 KST, 생성 2026-11-26 11:42 KST, 표출 1·비표출 0 |
| Step07 근거 표출 | 확인 4, 부분 확인 2, 판정 3/3 5건·2/3 1건 |
| 서버 Git 점검 | `fix/step04-verification-contract-20261126`, 5개 파일, 224줄 추가·44줄 삭제, diff 공백 오류 없음(사용자 터미널 출력) |

- 표출 후보 동해중부 강수, F072~F084(11.28. 21시~11.29. 09시 KST), F078 최대 6시간 강수 6.8 mm(비교 F072 5.1 mm), 중점 감시. 핵심시각 환경 결합 확인, 지속성 제한.
- F078→F084 925 hPa 평균 수렴(10^-5 s^-1): 동해중부 3.09→-0.60, 강원영동 -4.99→3.16. 2권역 중 수렴 강화 아님 1·강화 1로 표시되며 종합 서술과 일치한다. 종관 배경 Check는 F072/F084의 3종 일기도 참조와 정량 요약을 표출했다.
- 이전 실패 자료의 후보 3건과 재수행 표출 후보 1건은 동일 후보 구성이 아니다. 원인 확정이나 동일 오류의 직접 재현 해소로 확대하지 않는다. 재수행 내부 로그, 자동 복구 경로, 실제 원본 이미지 로딩·상호작용, 전체 Step01~10 상태 JSON 및 관측 기반 예측성능은 독립 검증하지 않았다.

## 2026-12-27 `2026122600` 운영 분석 방법 독립 검토

### 1. 작업 전 운영 상태

- 브랜치 `chore/update-env-gitignore-20261127`, HEAD `14c8281b856d669288df1f2b403498ab719f02a6`, 로컬 `origin/main` 추적값 `f28f29d8f5a80da9f03f4e9ea6a3f6de05715158`. HEAD 커밋 차이는 `.gitignore` 1파일이고, 작업 시작 시 미커밋 24파일이 있었다. 기존 공급자 연결, 사용자 프롬프트·렌더러·검증 변경과 직전 6시간 최대 강수량 문구 인식 수정은 작업 기준에 포함했다.
- 정식 흐름은 `scripts/run_pipeline.ksh`의 Step01~10 → 웹 게시 → 정리다. 대상 게시본은 이력 `AN_2026122600_20261227T051253Z_BAB329B53230`(14:12 KST)과 `AN_2026122600_20261227T065834Z_41CF67366FAE`(15:58 KST)다. 해당 두 게시 로그는 과거 시각 재수행용 `his_run_pipeline.ksh` Step08~10 실행이다. Step03·Step04 결과 및 출처·Step07 결과는 두 스냅숏에서 바이트 단위로 일치한다. 이전 비교는 Step08 모델과 생성 결과가 달라 CAND_002의 표출이 표출에서 비표출로 달라졌다.
- 공개 URL은 외부 조회 도구에서 열리지 않아, 운영 서버의 게시 디렉터리와 두 스냅숏의 실제 JSON·HTML로 대조했다. 최신 운영 웹 링크는 `2026122600_20261227T065843Z_2362052`였다. crontab 조회 당시 정시 실행 두 줄은 주석 상태였고 06:49 UTC의 과거 시각 재실행 항목은 이미 종료됐다. 시험은 별도 출력 경로에서 수행했다.

### 2. 확인한 원인

- **직접강수** — 기존 `mandatory_direct_signal_audit`는 Group Summary의 `present`에서 강수 영상과 그 영상에 속한 관찰 시각을 결합한다. 후보가 같은 영상 ID를 사용하고 해당 시각을 후보 시간창 및 연결된 근거에 포함할 때 Covered다. 광역 영상의 범위는 국내 운영권역보다 넓고 이 장부에는 권역별 임계값이 없다. Step10이 이 장부에 «필수 직접강수» 제목을 붙여, 광역 이미지별 근거 링크가 운영 후보 생성 요건처럼 해석됐다.
- **운영 coverage** — Step02의 운영권역 마스크별 6시간 증가량 최대값, 위험순위 대상 여부, 권역 경계와 격자 극값 위치를 사용한다. 1.0 mm/6h 이상을 기록하고, 당시 설정상 5.0 mm/6h 이상에 후보 생성 의무를 적용한다. 직접강수 또는 혼합형, 신호 present, 후보 시간창, 극값 위치 포함 또는 기존 공간 중첩 기준, 해당 강수 영상 및 시각의 후보 근거를 함께 확인한다. 가설·계획의 시간 확장은 조사 범위로 사용하며 후보 시간창을 자동 확장하지 않는다. 이 케이스에서 Discovery와 최종 Step04의 운영 신호별 연결이 동일했다. 필수 7건을 모두 충족해 탐지 누락·후보 ID 연결 오류·강제 재조정의 근거가 없다. 후보별 Step07의 1.0 mm/6h 직접강수 존재 확인은 다른 역할이다.
- **풍향** — Step07의 `CHK_CAND002_06`은 F048 바람이 향하는 쪽을 불어오는 풍향과 바로 대조해 불일치로 판독했다. 지도 화살촉과 모델 U/V는 동쪽 계열 이동에 일치한다. 130–133.5°E, 36.5–40°N 후보 원본 225격자의 평균 U/V는 약 +13.42/−2.59 m/s이고 평균 벡터의 기상학적 풍향각은 280.9°다. 인접 서쪽 확인 범위 126–130°E, 36.5–40°N의 원본 255격자는 +12.13/−3.62 m/s, 286.6°다. 평균 벡터와 개별 격자의 풍향은 구분했다. 수증기 플럭스 크기와 해당 경계를 통과하는 유입도 별개다. [ECMWF 풍향 정의](https://confluence.ecmwf.int/pages/viewpage.action?pageId=133263625)
- **수렴과 omega** — 수평 수렴량은 `−div(V)`이며 양수가 수렴이다. 기존 3권역 모두 수렴 비강화 집계는 맞았고 `majority_aggregation.regions`와 기존 상세표에도 전이가 들어 있었다. 해석에서 세 전이를 집계 문구로 압축하면 물리 상태가 사라진다. 또한 지도와 단면의 원본 omega는 Pa/s의 음수 상승·양수 하강이고, 정량 특성 `omega700_upward`는 각 격자에서 `max(-omega, 0)`을 계산한 뒤 공간 통계를 내는 양수 강도다. 원자료와 컬러바 계산은 F012·F024에서 맞았다. 문제는 종합 문구에 두 물리량이 함께 올 때의 해석 근거가 분산된 점이다.
- **시계열** — Step04가 후보별 요청·시각과 지표를 정하고 Step05가 후보영역으로 자른 운영권역 마스크의 통계량을 계산한다. Step06 패키지와 Step07은 F006~F024 셀을 갖고 있으나, Step08에는 Step07이 선택·검증한 관계의 일부 시각만 전달됐다. Step05의 일반 `time_series`는 면적가중 평균을 우선하는 평균 계열이다. 최대와 격자 산술평균은 검증 관계의 통계량대로 `per_forecast_hour.regional_statistics`에서 읽어야 한다. 전체 운영권역, 후보 사각영역, 두 영역의 마스크 교집합, 실제 강수 객체와 발달환경 결합 위치는 서로 다른 공간 정보다.

### 3. 적용한 방법

- 새 Step04 분석 출처에 실제 운영 coverage의 결과를 추가한다. 기존 영상 장부와 오류 게이트를 보존하고, 기존 스냅숏은 보존된 Step03 파일의 원본 SHA-256 일치가 확인될 때만 운영 coverage를 재집계한다. Step10의 기존 비교 영역에서 두 지표를 각각 보여주고 광역 미연결의 동시간 정량 범위를 펼쳐 볼 수 있게 했다.
- Step07은 관련 이미지와 정량 특성에 대해서만 공통 물리량 정의를 넣고 해당 입력의 지문을 갱신한다. Step08은 같은 정의와 검증된 권역별 전이를 읽는다. AI가 풍향 일치와 공급원·대상 간 연결, 수렴 전이와 환경 영향 등을 각각 판단한다. Step07·08의 기존 물리량·근거·운영판단 검증 경로를 사용한다.
- Step08이 검증된 6시간 강수 QREL의 요청 ID, 운영권역, 통계량에 해당하는 같은 입력의 시계열을 읽도록 했다. F006~F120의 할당 시각 중 실제 제공 자료를 사용한다. 표시값 기준 6시간 간격 차분과 표본 극값 시각을 전달하며, 0·결측·표시 정밀도 미만의 양수를 구분한다. 동일 범위의 보조 수치와 기존 QREL의 유효 범위를 함께 알린다. 새 강수 객체 추적이나 강수율 계산을 도입할 근거는 없었다.

### 4. 14개 광역 관찰의 전수 추적

연결은 원래 광역 영상 장부 기준이다. 최대값은 같은 시각의 **위험순위 대상 운영권역 전체**에서 가장 큰 Step02 6시간 값이다. 영상이 관찰한 개별 현상의 극값으로 역추정할 수 없으므로, 표에서는 같은 시각의 별도 정량 근거로 제시한다. 좌표는 위도 N, 경도 E다. `EC`는 동해중부 광역(`MARINE_EAST_CENTRAL`, 37.1–38.6°N·128.5–132.0°E), `WC`는 서해중부 광역(`MARINE_WEST_CENTRAL`, 35.9–38.0°N·124.0–126.5°E), `JJ`는 제주해상 광역(`MARINE_JEJU`, 32.5–34.0°N·125.5–127.5°E)이다. 영상 ID는 `OV_QL_PRECIP_6H_` 뒤에 표의 그룹 코드가 붙는다.

| 예측시간 | 유효시각 UTC | 영상 | 운영권역 최대 mm/6h · 격자 위치 | 후보 및 처리 |
|---|---|---|---|---|
| F006 | 12-26 06:00 | G01 | EC 4.7500 · 38.25, 130.50 | CAND_001 연결 |
| F012 | 12-26 12:00 | G01 | EC 5.6250 · 37.25, 132.00 | CAND_001 연결, 필수 1건 |
| F018 | 12-26 18:00 | G01 | EC 4.7500 · 38.00, 132.00 | CAND_001 연결 |
| F024 | 12-27 00:00 | G01 | EC 3.3750 · 37.50, 132.00 | CAND_001 연결 |
| **F030** | 12-27 06:00 | G02 | WC 2.0000 · 38.00, 124.50 | **미연결**. EC 1.7500. CAND_001 종료와 CAND_002 시작 사이이며 별도 후보 생성 기준 미만 |
| **F036** | 12-27 12:00 | G02 | EC 1.6250 · 38.50, 132.00 | **미연결**. 후보 생성 기준 미만이며 CAND_002의 F042 시작 이전. Step05·07에서 F048 대비 선행 강수와 수렴 비교에 사용 |
| F042 | 12-27 18:00 | G02 | EC 2.0625 · 38.50, 132.00 | CAND_002 연결 |
| F048 | 12-28 00:00 | G02 | EC 2.8125 · 38.00, 132.00 | CAND_002 연결 |
| F054 | 12-28 06:00 | G03 | EC 2.2500 · 37.50, 132.00 | CAND_002 연결 |
| **F060** | 12-28 12:00 | G03 | EC 1.6250 · 37.25, 132.00 | **미연결**. 후보 생성 기준 미만이며 CAND_002의 F054 종료 이후. 후속 강수 분포·종관 판독에 사용 |
| **F066** | 12-28 18:00 | G03 | EC 1.1875 · 37.25, 132.00 | **미연결**. CAND_002 시간창 밖이고 후보 생성 기준 미만. 광역 관찰에서 보존 |
| **F072** | 12-29 00:00 | G03 | EC 1.5000 · 38.50, 132.00 | **미연결**. CAND_002 시간창 밖이고 후보 생성 기준 미만. 광역 관찰에서 보존 |
| F114 | 12-30 18:00 | G05 | JJ 3.8125 · 32.50, 125.75 | CAND_003 연결 |
| F120 | 12-31 00:00 | G05 | JJ 12.0000 · 32.50, 127.50 | CAND_003 연결, 필수 6건 |

F120의 필수 6건은 제주해상 12.0000, 남해동부 10.5000, 남해서부 9.5625, 서해남부 7.1875, 대한해협 5.8125, 제주권 5.6250 mm다. 운영권역 정의가 일부 겹치므로 독립 강수객체 6개라는 뜻은 아니다. 이 여섯 건과 F012 동해중부의 5.6250 mm가 모두 연결됐다. 1.0 mm 이상의 전체 85건 중 27건 연결, 58건은 후보 생성 기준 미만·미연결이다. 두 게시본의 광역 관찰 집계는 14/9/5 그대로 확인됐다. 표시가 바뀌면서 운영 필수 집계 7/7/0 및 미연결 이유를 함께 확인할 수 있다.

### 5. 수정 파일

| 경로 | 변경 |
|---|---|
| `func/step04/analysis_provenance.py`, `func/step04/pass1_validation.py`, `prompts/step04/analysis_provenance.schema.json` | 원래 운영 감사 재사용, 범위·유효시각·후보 근거 보존, 하위 호환 선택 필드 |
| `func/step10/analysis_history.py` | 이력의 영상/운영 집계 구분, SHA-256 기반 기존 이력 재집계, 미연결 상세 |
| `func/shared/diagnostic_contracts.py`, `func/shared/quantitative_consistency.py` | 공통 화살표·풍향·수렴·omega 정의와 파생 강도 설명 |
| `func/step07/checks_analysis.py`, `func/step07/checks_workflow.py` | 관련 근거에 정의 전달 및 지문 반영 |
| `func/step08/synthesis_analysis.py`, `prompts/step08/candidate_synthesis.ko.md` | 시계열, 권역별 전이, 표시 정밀도, 공간 범위 및 해석 지침 |
| `README.md`, `CHANGELOG.md`, `docs/SYSTEM_ARCHITECTURE.md`, `docs/DEVELOPMENT_HISTORY.md`, `docs/KNOWN_ISSUES.md`, `docs/EVIDENCE_REGISTER.md`, `docs/VALIDATION_HISTORY.md` | 실제 변경, 검증·증거·미수행 범위 기록 |

추적 대상 신규 파일은 없다. 검증 스크립트, JSON 감사 및 복구 패치는 Git 제외 경로 `tmp/method-review-20261227/`에 둔다.

### 6. 수정 전후 분석 비교

- **Step08 CAND_001 동일 모델 비교** — 운영 설정의 Codex CLI `gpt-6.2-sol`로 같은 Step06·07 자료를 각각 한 번 종합했다. 수정 전에는 동해중부 최대 F006 4.8 → F012 5.6 mm와 다른 권역인 동해남부 평균 F012 1.2 → F024 0.8 mm를 이어 설명했다. 수정 후에는 동해중부 최대 4.8 → 5.6 → 4.8 → 3.4 mm와 동해남부 평균 1.5 → 1.2 → 1.0 → 0.8 mm를 F006·F012·F018·F024에 맞춰 각각 설명했다. 동해중부 최대의 인접 차분은 +0.8, −0.8, −1.4 mm다. 양쪽 실행에서 직접강수·환경 지지는 confirmed, 환경 지속성은 limited였다. 동일 강수계의 이동·지속은 단정하지 않았다.
- **수렴** — F012→F024 경북권 −0.92→−0.07 및 동해남부 −1.40→−0.58은 발산 약화다. 동해중부 +1.76→−0.83은 수렴에서 발산으로 전환했다. 이번 동일 모델 비교의 두 응답 모두 확인사항에서 전이를 구분했고, 수정 후 답변은 값의 공간 기준과 발산 상태 유지를 더 명확히 설명했다.
- **상승운동** — CAND_001의 동해중부 중첩 구간 평균 파생 상승운동 강도는 약 0.18 Pa/s에서 0.01 Pa/s 미만으로 약해졌다. 원본 omega의 음·양 부호는 GRIB 및 지도와 일치했다. 파생 강도 감소를 하강으로 확정할 수 없다.
- **Step07 F048 풍향** — 15:58 게시본의 이전 판독은 화살표와 기대 풍향을 다르다고 했다. 같은 F048 영상과 현재 설정의 Codex CLI `gpt-6-luna`를 사용한 단일 비교에서도 수정 전 응답은 동향·동남향 화살표가 서북서~북서풍과 일치하지 않는다고 했다. 수정 후 단일 응답은 이 방향을 유입 풍향으로 환산했다. 별도 수정 후 3회 독립 판독에서 2건 observed·1건 partially_observed였고, 저장된 대표 판독과 소수 판독은 방향 기준을 일치시켰다. 일부 판독에는 고수증기 플럭스 영역의 부재에 대한 불확실성이 남았다. 당시 운영 게시본과 현재 시험에는 모델 차이도 있다.
- **후보와 최종 판단** — 새 F048 Check와 기존 28개 Check를 결합한 격리 연계 시험에서 CAND_002는 표출로 바뀌었다. 직접강수 confirmed, 환경 partial, 지속성 insufficient_evidence를 유지했고 감시 가치는 marginal이었다. 종합 결과에 F036·F042·F048의 중첩영역 6시간 최대 1.6→2.1→2.8 mm가 표시됐다. 새 풍향 Check와 Step08 종합 재생성의 영향이 섞여 있으므로 표출 변화 전부를 풍향 수정으로 귀속할 수 없다.

### 7. 검증과 실제 실행 방법

- 추적된 Python 81파일 AST 파싱, YAML 13파일 파싱, JSON Schema 23파일 문법·스키마 확인, `ksh -n scripts/run_pipeline.ksh` 및 재수행용 셸 문법 검사. `python -m unittest discover`는 수집할 기존 테스트가 없어 0건을 반환했다. 별도 회귀 스크립트는 원래 산출물로 집계, 스키마, 새/구 이력, 근거와 좌표, 방향 세 가지, 수렴 전이, 원본·파생 omega, F006/F120, 누락/0 및 통계 혼용 거부를 확인했다.
- 종전 `FORECASTER_QUANTITATIVE_ANSWER_INVALID`, `ENVIRONMENT_PERSISTENCE_INVALID`, `OBSERVABLE_IDENTITY_INVALID`, `SYSTEM_DIRECT_PRECIPITATION_COVERAGE_REQUIRED` 경로를 확인했다. 후보 근거 링크 제거, 잘못된 강수값·환경 지속성·기상량 문구 등 실패 주입은 회귀 스크립트의 메모리 복사본에서 했다.
- 시험 명령은 아래와 같다. 배정한 `AIFS_DAIO_DIR`, `AIFS_DAOU_DIR`, `AIFS_LOG_DIR`, `AIFS_TMP_DIR`은 모두 시험 디렉터리다. Step07 풍향 앙상블은 기존 Python 코디네이터에 실제 패키지의 해당 Check를 선택해 실행했다. HTML 재생성의 첫 호출은 별도 이력 디렉터리가 있으므로 `FORECASTER_PRODUCT_EXISTS`로 멈췄고 해당 시험 경로에만 `--overwrite`를 붙여 재실행했다.

```sh
aifs_python=/home/ubuntu/miniconda3/envs/aifsheavyrain/bin/python
PYTHONPATH="$PWD" "$aifs_python" tmp/method-review-20261227/regression.py
"$aifs_python" scripts/08_run_pass2_synthesis.py --init 2026122600 --candidate-id CAND_001 --env-file "$PWD/envi/api_keys.env"
"$aifs_python" scripts/09_finalize_pass2.py --init 2026122600
"$aifs_python" scripts/10_run_forecaster_product.py --init 2026122600 --overwrite
```

- Step04·07·08 dry-run을 통과했다. 보존된 15:58 결과 재생에서 Step09 후보 3건 유효·2건 표출, Step10 42개 자산 및 기존 이력 비교가 확인됐다. 새 풍향 Check를 결합한 격리 경로에서는 Step08이 기존 시험의 CAND_001을 재사용하며 3건을 완료했고, Step09 유효·표출 3건, Step10 자산 62개와 격리 이력 1건을 생성했다. 운영 SHA-256 대조에서 기존 상태·Step08·09·웹 제품 및 두 이력의 바이트가 일치했다.

### 8. 남은 검증과 해석의 한계

단일 초기시각과 제한된 동일 모델 비교에서 전체 사례의 모델 응답 변동 감소폭은 측정하지 않았다. Step04의 새 AI 탐지는 재호출 범위에서 제외했고, 원래 후보와 해시가 일치하는 입력에 기존 게이트를 재적용했다. 기존 스냅숏의 Step02 원본이 정리됐거나 지문이 다르면 광역 영상 관찰만 남고 운영 재집계는 «원자료 확인 불가»다. 격자 극값이나 순간 풍향만으로 동일 강수계 연결과 수증기 수송량을 확정할 수 없다.

### 9. 최소 재수행 범위

이 초기시각에 이미 검증한 풍향까지 새 결과에 반영하려면 기존 Step06 입력으로 Step07 → Step08 → Step09 → Step10이다. 정식 Step07 CLI에서 해당 후보만 먼저 갱신하려면 `--candidate-id CAND_002`를 선택한다. 세 후보의 관련 Check에 새 물리량 입력을 적용하려면 범위 제한 없이 Step07을 시작한다. Step07–08의 기존 입력 지문과 체크포인트가 재사용 범위를 결정한다. 이력 집계 화면만 갱신하려면 Step10 단독으로 가능하다. 새 Step04 실행부터 정량 감사가 출처에 함께 저장되며, 이번 시각의 기존 이력은 원본으로 재집계할 수 있다.

시험 시 운영 Step06 및 그 참조가 유효하도록 Step02~06 디렉터리는 읽기용 링크로 두고, 쓰기 대상인 Step07~10 결과 및 이력은 시험 경로에 복사한다. `AIFS_ROOT`는 운영 소스, `AIFS_DAIO_DIR`, `AIFS_DAOU_DIR`, `AIFS_LOG_DIR`, `AIFS_TMP_DIR`은 시험 하위 경로로 지정한 뒤 아래를 실행한다.

```sh
aifs_python=/home/ubuntu/miniconda3/envs/aifsheavyrain/bin/python
"$aifs_python" scripts/07_run_pass2_checks.py --init 2026122600 --candidate-id CAND_002 --env-file "$PWD/envi/api_keys.env"
"$aifs_python" scripts/08_run_pass2_synthesis.py --init 2026122600 --env-file "$PWD/envi/api_keys.env"
"$aifs_python" scripts/09_finalize_pass2.py --init 2026122600
"$aifs_python" scripts/10_run_forecaster_product.py --init 2026122600 --overwrite
```

### 10. 변경분과 복구

이번 작업의 변경분만 `tmp/method-review-20261227/changes.patch`에 보존했다. 복구가 필요하면 작업 루트에서 `git apply --check --reverse tmp/method-review-20261227/changes.patch`로 적용 가능 여부를 확인한 뒤 같은 경로에 `git apply --reverse`를 사용한다. 이 패치는 작업 시작 시 있던 미커밋 변경을 기준으로 생성했다.
