# 변경 이력 (CHANGELOG)

2027-01-02 KST 갱신 · [기준 커밋 a87265c](https://github.com/hamian84/AIFSHeavyRain/commit/a87265c5e9ffb94b55aaea9a0c5516c2a3b01d27) · Step10 종합판단 배치 개선 코드 작성·격리 검증 완료 / 운영 및 Git 미반영

## [Unreleased] — 2027-01-02 Step10 종합판단 배치 개선

### 변경

- `func/step10/forecaster_product.py`의 종합판단과 상세 분석 보기를 일기도·운영 요약의 좌우 배치 아래로 이동하여 후보 영역 전체 너비를 사용하도록 변경했다.
- 종합판단 본문 15px(모바일 14px), 줄 간격 1.72, 문단 간격 11px을 적용했다. 일기도, 운영 요약, 감시 정보, 기본 접힘 상태, 신호체인 및 후속 상세분석은 유지한다.
- 템플릿 식별값을 `step10-forecaster-triage-v43-full-width-assessment`로 갱신했다. 생성기 버전·입출력 스키마·Step01~09·AI 프롬프트·검증 규칙 및 JavaScript는 변경하지 않았다.

### 검증 및 배포 주의

- 기존 `2027010112` 운영 HTML의 네 후보 조각으로 격리 렌더링 4/4, 후보 4·1·0개 조건의 전체 템플릿 격리 렌더링 3/3, Python 및 JavaScript 문법 검사를 통과했다. 분석·상세분석 원문과 의도한 배치/CSS 외 HTML 및 JavaScript가 일치함을 확인했다.
- 실제 운영 Step10 재생성·웹 발행과 수정 화면의 브라우저 동작 검증은 미수행이다. 기존 산출물을 보존한 뒤 Step10만 재생성하고 웹 결과를 확인한다. 상세 근거는 [개발 이력](docs/DEVELOPMENT_HISTORY.md), [검증 이력](docs/VALIDATION_HISTORY.md)에 기록했다.

---

> 아래는 이전 기록이며 당시 기준과 상태를 그대로 보존한다.

2026-12-29 KST 갱신 · [기준 커밋 b85b654](https://github.com/hamian84/AIFSHeavyRain/commit/b85b65437704688957ab3563a4a5ee1631dded7c) · 1~7차 최적화 운영 시험 확인 / Git 반영 전

## [Unreleased] — 2026-12-28~29 1~7차 누적 최적화 [운영 부분 재수행 확인 / Git 반영 전]

### 변경

- 1차: Step03 입력 해시, Step05 자료 준비, Step07 입력 지문, Step08 문서 로드·중복 스키마 검사, Step10 영상 참조 처리의 중복을 줄였다. Step08 근거 부족 안내와 후보명 사유의 내부 표현을 보완하고 Step04 공통 근거 검사를 정리했다.
- 2~4차: 응답 스키마 캐시, Step07 독립 판독 간 공통 입력 준비 재사용, Step08 보정 요청 중복 입력 감소, 모델·추론 설정 전달 경로를 검증했다. Step07 이미지 SHA 불일치의 사전 차단 및 기존 검증·재개를 유지했다.
- 5차: Step02·05 GRIB 디코딩 재사용 및 제한된 캐시를 적용했다. YAML 및 스키마 로드, Step06·07 문서 재사용, Step07 두 저장 산출물의 저널 기반 복구·동시 기록 방지, Step08 중복 저장, Step10 비표출 후보 근거 처리와 입력 재사용을 개선했다.
- 6차: 단계·AI 요청별 경과시간·종료 상태·입력 크기·이미지 수·사용량 계측 및 캐시 지표를 추가했다. GNU time을 사용할 수 있으면 최대 RSS를 기록하며, Codex JSONL 사용량 수집은 명시적 선택 사항이다.
- 7차: Step04 후보 탐지·계획의 검사/전송 직렬화 공유, Step07 공통 프롬프트 읽기·해시의 중복 감소, Step08 검증된 정량관계 구성 재사용을 적용했다. 기존 운영 요청 문자열과 독립 판독·보정 계약을 유지했다.

### 검증 및 배포 주의

- 차수별 파일 수는 10, 9(2~4차 통합), 15(5차), 12(6~7차 통합)이며 중복 제거 후 기준 대비 운영 파일 27개다.
- 로컬 모의 검증 및 실제 GRIB 지도 대조를 수행했다. 일부 차수만 배포하면 `file_version` 의존성 누락으로 Step04 import 오류가 발생할 수 있어 누적 변경 파일을 함께 적용해야 한다.
- `2026122800` 7차 산출물의 Step03~10 완료, Step09 차단 0개, Step10 표출 3개를 확인했다. 4차와 비교한 후보 및 등급 변동의 원인, 실모델 사용량, 운영 성능은 후속 검증 대상이다. 상세 결과는 [검증 이력](docs/VALIDATION_HISTORY.md)에 기록했다.
- 분석 모델·추론등급 기본값을 본 최적화에서 변경하지 않았으며, 근거·판정 계약을 완화하거나 미검증 분석 품질 향상을 주장하지 않는다.

> 이하의 기존 개발·검증 기록은 당시 상태를 보존한 것이다. 기존 v03·v04 병합 전 검토 기록의 기준 커밋은 d7c838d이며, 이번 최적화 4차·7차 시험과는 별개다.

## [Unreleased] — v03·v04 통합 변경 범위

- Step04·07·08에서 Codex CLI와 Antigravity CLI를 선택할 수 있도록 공급자별 실행 및 모델 설정을 연결했다.
- Step05 강수 영상에 직접강수 판정 대상 운영권역 경계를 점선으로 표시하고 강수 분포와 권역별 통계를 함께 확인할 수 있도록 했다.
- 예보관 정량 질문에서 ‘최대 6시간 강수량’, ‘6시간 최대 강수량’, ‘6시간 강수량의 최댓값’을 같은 통계량으로 인식한다. 권역 평균과 최대의 구분은 유지한다.
- 직접강수 감사, 물리량 해석, 시계열과 이력 화면의 세부 변경은 아래 12월 27일 항목에 기록했다. 버전별 중간본이 없는 변경은 통합 범위로 관리한다.

## [Unreleased] — 2026-12-27 운영 분석 방법 독립 검토

- Step04의 실제 운영권역 직접강수 감사를 분석 출처에 저장한다. 분석 이력에서는 광역 강수영상 관찰의 후보 근거 연결과 운영상 필수 직접강수 충족 여부를 구분한다. 기존 이력은 보관한 Step03 지문으로 Step02 원본을 확인할 수 있을 때 운영 집계를 복원한다.
- Step07·08의 근거 입력에 화살표 방향과 기상학적 풍향, 수렴·발산 부호, 원본 omega와 파생 상승운동 강도의 해석을 제공한다. Step08은 기존 Step05 요청에서 검증된 강수 비교와 같은 변수·권역·통계량의 시계열을 읽는다.
- `2026122600`의 실제 자료를 이용한 회귀시험과 현재 설정의 AI 검증 결과는 [운영 검증 이력](docs/VALIDATION_HISTORY.md#2026-12-27-2026122600-운영-분석-방법-독립-검토)에 기록했다.

이전 문서의 갱신일은 **2026-11-26(KST)**이다. 이전 문서의 Git 커밋·날짜 설명은 당시 기준 기록으로 보존. 2026-11-15 확인된 GitHub `main` 기준은 [`8afd3c3`](https://github.com/hamian84/AIFSHeavyRain/commit/8afd3c329d4fa1358adeb9e6d2035bb371e8732e)이다. 2026-11-13까지의 이전 문서 기준은 [`15b0e07`](https://github.com/hamian84/AIFSHeavyRain/commit/15b0e076f897a77cdd7f5fd6d6ea8ee966997b60)이다. 과거 기록: 2026-11-04 작성 당시 기준 `main`: [`d37500b`](https://github.com/hamian84/AIFSHeavyRain/commit/d37500b6ef7cae11028545b52acbb4b1e69a1c6f). 2026-11-06 운영 검토의 공개 기준 커밋은 `ffa5f78`이며 실제 로컬 코드 Diff 확인 전이다. 이 문서는 실제 Git 변경을 우선 기록한다. 최초 Git 등록 이전 개발사는 [날짜별 개발 이력](docs/DEVELOPMENT_HISTORY.md)에 복원 기록으로 분리한다.

## [Unreleased] — 2026-11-26 Step04 예측시간 및 정량·정성 검증 계약 개선

- 기준 `main=c619c10`; 작업 브랜치 `fix/step04-verification-contract-20261126`. `init=2026112512`의 예측시간 범위 위반 및 `QUANTITATIVE_SCOPE_CONTRACT_INVALID` / `STEP04_ATOMIC_REPAIR_NONPROGRESS`로 인한 계획 중단에 대응했다.
- 후보 시간창과 제품별 실행 가능 시간의 교집합을 계획 입력·검증·확장에 일관되게 적용한다. 개요의 참조 시각은 상세 진단 실행 시각과 구분한다.
- 후보별 `quantitative_execution_options`와 오류별 복구 정보를 제공한다. 영상 전용 진단에 실행 불가능한 정량 범위를 만들지 않고 정성적 공간 명제와 실제 정량 비교를 구분한다.
- Check 단위 정량 계약 복구가 반복 실패하거나 기존 예산을 소진하면 기존 bounded chunk 복구로 전환한다. 검증 기준, 복구 예산의 수치, Step07 정량계약, 운영 감시등급은 변경하지 않았다.
- 수정 파일: `func/step04/pass1_analysis.py`, `pass1_support.py`, `pass1_validation.py`, `pass1_workflow.py`, `prompts/step04/candidate_plan.ko.md`. 프롬프트 변경 후 Step03부터 재생성 필요.
- 수정본 문법검사 및 격리 회귀시험 통과(수정 보고서 기준). 사용자 운영 재수행 완료 보고, 웹 생성시각 2026-11-26 11:42 KST 및 표출 1건·비표출 0건 확인. 서버 변경 통계 5개 파일, 224줄 추가·44줄 삭제, `git diff --check` 오류 없음.
- 미확인: 동일 실패 CAND_001/CLM01의 재현, 자동 복구 실행 여부, 기존 실패 자료 후보 3건과 재수행 웹 후보 1건의 차이 원인, 이미지 실제 로딩, 관측 대비 성능. 종관 해석 개선은 별도 변경으로 관리한다.

## [Unreleased] — 2026-11-19 `2026111812` 종관분석 시험서버 검증

- `run_pipeline.ksh`에 단계별 외부 스위치와 재생성 옵션을 적용했다. 실제 종관 플래그와 정리·게시 스위치를 실행 로그에 기록한다.
- Step03은 개요 시각과 원시 GRIB 필드 인덱스를 대조한다. Step04는 사용 가능한 제품 시각과 후보 시간창의 종관 개요를 계획 모델에 전달한다. 최종 응답 스키마의 Check·요청 제품 목록에 `SYNOPTIC_CONTEXT_CORE`를 추가했다.
- Step08이 설명 전용 Check를 운영 신호 근거로 보내는 경우 해당 단계의 신호 판단 복구에서 처리한다. Step10은 설명 전용 역할을 표출 과정에서 직접 부여하고, Step06 해시 근거와 Step05 이미지별 최소·최대값을 연결한다. 좁은 화면에서 종관 정량표의 너비를 조정했다.
- 명령, 실행 결과, 기존 산출물과의 비교는 [검증 이력](docs/VALIDATION_HISTORY.md)에 기록한다.

## [Unreleased] — 2026-11-18 후보 중심 종관 심층분석 확장 [독립 개발본 / Git·운영 미적용]

- 기준: 원본 GitHub main SHA 9c93f0bf525878fe35509d149e5383cf3174b195. Git push·merge, AWS 운영 소스 변경 없음.
- Step03/04: 종관제품 실행능력 게이트, 설명 전용 synoptic_context, 가설·검증·질문·phase 제한 확대, transport/canonical/final 스키마 및 정규화 상수 동기화.
- Step05: SYNOPTIC_CONTEXT_CORE 및 지상 MSLP/10m 바람, 500hPa 기온/지위고도, 300hPa 제트/지위고도 실제 PNG 렌더러, 최소·최대 통계, GRIB 격자·결측·단위 검사. 기존 공간장 스키마는 보존하고 신제품에만 정량 출력 허용.
- Step06/07: 기존 요청·SHA-256 증거 계약·3회 판독 유지, 신규 종관해설 오해 방지 프롬프트.
- Step08/09: 종관 해석을 원래 종합판단에 포함하고, 설명 전용 Check가 감시등급 판단 근거에 섞이지 않도록 검증.
- Step10: 원래 종합판단 영역에서 설명용 근거 일기도·정량표 제공. 이미지 해시·후보·Check·시각 연계 및 JSON·HTML 일치 검사.
- 시험: 격리 Python 3.12에서 합성 격자 일기도 3종, Step05 schema, 카탈로그, 기능 플래그, 운영 근거 격리, Step10 자산 게시/HTML 등 7개 unittest 통과; Python compileall 및 git diff --check 수행.
- 미수행: 실제 초기시각 2026111800의 GRIB, LLM 호출, Step01~10 전체 실행·감시등급 회귀비교, 브라우저/운영 서버 웹 게시. 과거 실행 결과를 변경하지 않음.
- 기존 NumPy/Xarray/Matplotlib/Pillow/PyYAML/jsonschema와 AIFSHR 기존 소스만 재사용. 새로운 외부 저장소 코드나 신규 운영 의존성 도입 없음.
- 향후 연구: 와도 이류, Q벡터 수렴, 전선생성 및 추가 850hPa 온도이류 등은 검증되지 않아 본 변경에 미포함. 별도 실측 GRIB 시험 후 운영 적용.

## [Unreleased] — 2026-11-14~15 Step04·Step08 검증·복구 최적화 [사용자 시험 완료 보고 / Git 반영 전]

- **기준:** 2026-11-15 확인 GitHub `main=8afd3c3`. 이 커밋에는 이번 Step04·Step08 운영 코드 수정본이 포함되지 않는다. 운영 서버 적용·시험과 Git 반영을 구분한다.
- **Step04:** `init=2026111312`의 `HYPOTHESIS_CHECK_ROLE_CONFLICT` 대응. `func/step04/pass1_validation.py`의 Check 의미 지문 및 통합 전 검증, `pass1_workflow.py`의 chunk 단위 복구 경로, `pass1_context.py`의 정규화 버전 `1.0.1` 변경. 자동 반대 근거 삭제를 방지하고 기존 AI 판단·검증 원칙을 유지한다.
- **Step08:** 동일 초기시각 `OBSERVABLE_IDENTITY_INVALID` 대응. `func/step08/synthesis_analysis.py` 최초 입력의 물리량별 사용 가능 근거 계약 전달과 `synthesis_workflow.py` 복구 지시의 오류 필드 경로 보존. 기존 Step07 Check 판정·Step08 물리량 검증·Step09~10 계약 유지.
- **수정본 제공:** `AIFSHR_STEP04_VALIDATION_OPTIMIZATION_20261114.zip`(이전 기록), `AIFSHR_STEP08_GITHUB_MAIN_MODIFIED_20261114.zip`(이번 문서 작업에서 파일 직접 확인).
- **사용자 시험 보고:** 2026-11-15, Step04·Step08 수정 코드로 시험 완료. 현재 대화에 시험 초기시각·명령·완료 로그가 별도로 제공되지 않아 전체 파이프라인 성공 또는 관측 기반 예측성능 향상으로 확대하지 않는다.
- **문서 관리:** Step04·08 변경과 검증 상태는 이 기존 CHANGELOG 항목에서 관리하며, 새 단계별 이력 파일을 만들지 않는다. 시험의 범위와 한계는 기존 [VALIDATION_HISTORY.md](docs/VALIDATION_HISTORY.md), 근거 등급은 [EVIDENCE_REGISTER.md](docs/EVIDENCE_REGISTER.md), 미해결 항목은 [KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md)에 추가한다. 이번 문서 갱신은 운영 코드·GitHub 업로드를 수행하지 않았다.
- **검증 경계:** 앞서 제공한 Step04 수정본은 Check 중복 처리 및 모의 AI chunk 복구, Python 문법·변경 범위 시험을 수행했으며, Step08 수정본은 근거 사용 가능 상태 전달, TCW 오류 경로 보존, 연직바람시어 복구 지시 유지, Python 문법 검사를 수행했다. 이는 **코드 단위 시험**이며 실제 `2026111312` Step04/Step08 전체 재수행의 독립 검증이 아니다.
- **남은 위험:** Step04 통합 체크포인트 버전 상향 시 후보계획 재생성 가능성, Step08 유효 Check가 없는 물리량의 단정 방지, 동일 입력 반복 재현성은 추가 운영 증거가 필요하다. `2026111400` Step07 `SPATIAL_NARRATIVE_GROUNDING_INVALID` 사례는 별도 미해결 사안으로 Step04·08 수정 성과로 간주하지 않는다.

## [Unreleased] — 2026-11-13 Step07 다수 운영권역 정량 근거 연결 보완 [운영 적용 확인/ Git 반영 전]

### Fixed / Changed

- `init=2026111112`, `CAND_002 / CHK_CAND002_05`: `QUANTITATIVE_CLAIM_INVALID` 및 `QUANTITATIVE_RELATION_MISMATCH`로 Step07 중단. 925 hPa 수렴 `majority + strengthen` Check의 `quantitative_scope=null`에 기존 원자료 연결 기능이 적용되지 않아 AI가 일부 정량 선택자와 비교 관계를 잘못 작성했다.
- **Git 반영 예정 코드 6개**: `func/step07/checks_analysis.py`, `checks_context.py`, `checks_support.py`, `checks_validation.py`, `checks_workflow.py`, `prompts/step04/candidate_plan.ko.md`. 명시적 정량계약 또는 범위가 명확한 레거시 Check에 한해 Step05의 선택자·비교 관계를 기존 함수로 연결하고, 수치와 모순되는 AI 판단은 계속 검증한다. 기존 `not_strengthen` 기능 유지, 새 검증기 도입·검증 완화 없음.
- **검증 기록**: 업로드된 실패 DAIO에 대해 F054→F072 공통 18개 운영권역, 수렴 강화 8개·비강화 10개, 선택자 36개·관계 18개를 재계산. 기존 실패 진단 및 명시적/레거시 계약 회귀검증, Python 구문 검사·`git diff --check` 통과(수정본 제공 시점).
- **운영 확인**: 사용자가 수정본을 반영한 뒤 정상 수행을 확인했다고 2026-11-13 보고. 이 대화에서 수정 후 운영 로그·전체 Step07~10 결과를 직접 확보하여 독립 검증하지는 않았다. GitHub `main` 반영과 관측 기반 예측성능 검증도 아직 수행하지 않았다.

## [2026-11-08] — PR #5 Step04/07/08 역할 분리·런타임 정리 개선 [Git 병합]

- [PR #5](https://github.com/hamian84/AIFSHeavyRain/pull/5) 병합 커밋 [`15b0e07`](https://github.com/hamian84/AIFSHeavyRain/commit/15b0e076f897a77cdd7f5fd6d6ea8ee966997b60), 2026-11-08 00:26 KST. 변경 파일 31개가 `main`에 반영됨.
- Step04의 `func/step04/pass1_*.py`, Step07의 `func/step07/checks_*.py`, Step08의 `func/step08/synthesis_*.py` 중심으로 역할을 분리. 옛 `pass1_engine.py`, `checks.py`, `synthesis.py`는 현행 직접 실행 모듈이 아니다.
- `scripts/cleanup_runtime_data.py` 및 `scripts/run_pipeline.ksh`의 런타임 정리 구조와 보존 정책을 개선. 기본 설정 `CLEANUP_RETENTION_DAYS=4`는 UTC 날짜 기준 D0~D4 보호이며, 삭제 대상은 안전조건을 충족하는 `dain/daio`로 한정.
- **검증 한계**: 병합 커밋과 파일 변경은 Git 확인 사실이다. 이 사실만으로 병합 직후 전체 파이프라인이나 실제 삭제 작업을 재수행해 검증했다고 간주하지 않는다.

## [2026-11-04~11-06] — Step04 정량 범위·Step07 직접강수 평가 상태 [기존 Git 반영, 당시 파일명 기준]

### Fixed

- `func/step04/pass1_engine.py` (당시 통합 모듈, PR #5 이후 역할 분리): 후보영역과 겹치는 Step05 실행 가능 운영권역이 없을 때 `majority + not_strengthen` 정량 명제를 명시적인 후보 단위 범위 오류로 판정한다. Check 하나를 반복 수정해도 해결되지 않는 오류는 기존 후보·가설 컨텍스트에서 현재 계획 chunk 전체를 제한된 횟수로 재생성한다. 후보영역·가설 의미·정량 조건을 바꾸어 오류를 우회하지 않는다.
- [`945320f`](https://github.com/hamian84/AIFSHeavyRain/commit/945320fed4003102e072197734dc033936df6dd3) — 위 Step04 수정, Step07 상태 구분 및 회귀 테스트.
- [`4d797cc`](https://github.com/hamian84/AIFSHeavyRain/commit/4d797cc4eefc3985a11b5447026575c4052c6e81) — Step07 평가 불가 상태의 오판 방지, 누락된 운영권역 메타자료 처리 및 관련 회귀 테스트.

### Changed

- `func/step07/checks.py` (당시 통합 모듈, PR #5 이후 역할 분리): 직접강수 1.0 mm/6h 임계값은 유지하면서 운영권역 중첩·유효 강수값·범위 메타자료 상태를 구분한다. 핵심시각 평가가 불완전하면 Step07 검증기가 `insufficient_evidence / indeterminate`를 강제해 결측을 강수 부재로 판정하지 않는다. 누락된 Step05 scope 메타자료는 중단 오류 대신 평가 불가 상태로 전달한다. 이 계약 버전은 Anchor 체크 지문에 포함된다.
- Step08은 직접강수 Anchor 평가가 불충분하면 `insufficient_evidence`로 유지하고, Step09는 이를 강수 미확인으로 바꾸지 않는다. 환경 선행신호 후보는 별도 환경 근거와 표출 게이트에 따라 평가한다.

### Tests

- `/home/ubuntu/miniconda3/envs/aifsheavyrain/bin/python -B -m unittest discover -s tests -v`: 23/23 회귀 테스트 통과(프로젝트 Conda Python 3.13.13).
- `/home/ubuntu/miniconda3/envs/aifsheavyrain/bin/python -B -m compileall -q func/step04 func/step07 tests` 및 `git diff --check` 통과.

### Notes

- `2026110300`: Step01~10 완료, Step07 17개 Check(11 unanimous, 5 majority, 1 unresolved; 각 판독 3회), Step08 후보 3개, Step09 valid 3·blocked 0·surfaced 1, Step10 제품 생성. 이는 해당 실행 산출물의 확인이지 기상학적 예측성능 검증이 아니다.
- 같은 실행의 Step04 직접신호 감사는 11개 중 5개만 후보 근거와 연결되어 6개가 미연결이다. CAND_003의 직접강수 상태·문장 범위는 검토 대상으로 남기며, 현재 증거만으로 결함이라고 확정하지 않는다.
- 저장 산출물은 현재 수정 코드로 재생성하지 않았다. 특히 위의 결정론적 Step07 assessment guard는 운영 재실행으로 확인하지 않았으며, 회귀 테스트에서만 확인했다.
- 운영 웹페이지는 이 작업에서 브라우저 렌더링까지 독립 확인하지 않았다. 상세 운영 수치와 제한은 [VALIDATION_HISTORY.md](docs/VALIDATION_HISTORY.md)를 참조한다.

### 2026-11-06 — Step08 환경 지속성 검증 오류 재수행 [실행검증 / 로컬 변경 미확정]

- `init=2026110600`: 최초 Step08 `CAND_002`에서 `ENVIRONMENT_PERSISTENCE_INVALID` 발생으로 중단.
- 같은 초기시각 후속 Step08~10 완료. Step09 후보 3/3 유효·차단 0, 표출 2, 비표출 1.
- 추가 Step08·09 재생성(`daio(3).zip`) 후에도 후보 상태와 표출 결정 동일. Step04~07 입력/근거 파일은 이전 ZIP과 같음.
- 관련 점검 파일: `func/step08/synthesis.py`, `prompts/step08/candidate_synthesis.ko.md`, `func/shared/signal_validation.py`. **실제 서버 로컬 Diff는 미확인**이므로 특정 함수/프롬프트 수정이 완료됐다고 기록하지 않음.
- 검증: DAIO 후보별 계약·표출 상태 비교 및 제공 로그 확인. 코드 단위 회귀 테스트, 22:12 KST 최신 재생성 로그, 최신 Step10 웹 게시 및 관측 대비 성능 검증은 미수행.

### 후속 개선 제안 — **적용 완료 아님**

- Step04 후보별 후속 환경의 공간적 지속성을 확인할 분석계획·Check 보강.
- Step08 동일 근거의 판단 재현성 검증과 내부 표출 검증 용어의 예보관용 문장 노출 억제.
- Step10 육상·해상 영향을 첫 화면에 분리 제시하는 개선.
- Step04 포괄성 감사의 그룹 개요 강수 신호와 운영 임계치 충족 신호를 분리 표시.
- 부분 재수행 `run_status.json`에 이전 완료 단계와 미수행 단계를 명확히 구분.
- 배포 이미지·JS 동작에 대한 브라우저 자동 테스트 추가.

## [2026-10-30] — P1 환경 지속성 근거 및 설명 일치 수정

### Fixed

- `func/shared/signal_validation.py`: `POST` 문자열만으로 후속 시각을 인식하던 로직을 개선하여 Step04의 정식 `analysis_phases[].phase_type=post_peak`와 Check 단계 매핑을 사용하도록 함. 근거 적용 범위가 모호하거나 단일권역 정량 주장인 경우 기존 제한 유지.
- `func/step08/synthesis.py`: Step08 환경 지속성 검증 호출에 분석단계 정보 전달.
- `func/step09/operational.py`: Step09 검증에도 정식 분석단계 정보 전달.
- `func/shared/tier_narrative.py`: 감시등급과 충돌하는 ‘일반 감시후보로 제시할 가치가 있다’ 계열 서술을 검출하도록 개선.

### Verified

- `2026102712`, `2026102800`, `2026102812`, `2026102900`: Step08~10 재수행. Step09 유효·표출 15/15, 차단 0.
- 지속성 `limited` 후보 2→5, `insufficient_evidence` 13→10; 기존 15개 최종 등급 유지.
- `2026102912`: Step01~10 전체 완료, Step07 25개 확인항목, Step09 유효/표출 3/3.
- 신규 소스에 대한 Python 구문·공백 검사 및 제한된 회귀 테스트 진행. **회귀 테스트 파일은 해당 PR의 Git 커밋에 포함되지 않았다.**

### Git

- [`2f5a1a1`](https://github.com/hamian84/AIFSHeavyRain/commit/2f5a1a166f4d46ab37c0db60e99628f6cd99eae5) — 실제 수정 파일 4개 반영.
- [`4b66fc3`](https://github.com/hamian84/AIFSHeavyRain/commit/4b66fc32dd012ec95e0ee73ff7136973f07c781d) — Pull Request #1을 `main`에 병합.
- [`82f42b1`](https://github.com/hamian84/AIFSHeavyRain/commit/82f42b193663bb65f8ccf4b9af276ca7524d05f0) — 로컬 과거 재수행 스크립트 `/scripts/his_run_pipeline.ksh` 추적 제외.

## [2026-10-27] — 최초 Git 운영 기준선

- [`24ff2e2`](https://github.com/hamian84/AIFSHeavyRain/commit/24ff2e291468384fd790303bd451e2e6c59e2434) — `AIFSHeavyRain operational baseline` 등록.
- `func/shared`, `func/step02`~`func/step10`, `scripts/`, `prompts/`, `daba/` 등 당시 운용 코드와 설정 데이터의 스냅샷을 등록.
- 이는 해당 날짜에 모든 기능을 처음 개발했다는 의미가 아니라 **그 시점의 코드 전체를 최초로 형상관리한 것**이다.
- 운영 원시자료, 로그, 출력물, 개인·인증 설정 등은 커밋 제외 대상으로 관리.

## 2026-06~10-26 — Git 이전 개발 기록 (사후 복원)

이 기간의 세부 작업은 Git에 개별 커밋으로 남아 있지 않으므로, 날짜별 정리와 근거 출처를 [DEVELOPMENT_HISTORY.md](docs/DEVELOPMENT_HISTORY.md)와 [EVIDENCE_REGISTER.md](docs/EVIDENCE_REGISTER.md)에 기록했다. **대화에서 코드 수정안을 제공한 사실과 AWS 현업 코드에 실제로 적용된 사실을 동일하게 취급하지 않는다.**

### 주요 진행 단계

- **6월:** 초기 Phase 1A/1B, 수동 AI 응답, 기상자료 진단 및 2-pass 구조의 단계적 개발.
- **7월:** AIFS 수집 항목 최적화 및 Step01의 337개 파일 수집 검증; 개요자료·Step05 진단 패키지 검증.
- **8월:** AWS Ubuntu/Lightsail/Nginx 운영 배포, Step01~10 실행·웹 게시, API timeout/경로·화면 오류 분석.
- **9월:** SYSTEM 직접강수 anchor, Step07~09 근거 계약, 3회 판독, 후보 위치·시간축·웹 표현 개선.
- **10월 초~중:** 후보가 없는 시각의 파이프라인 실패, Step04·08 검증 오류, 정량 주장·언어 계약·시공간 정합성 문제 대응.

위 요약은 확인된 대화/기록 중심의 개발사이며, **현재 코드의 반영 시점을 입증하는 릴리스 이력이 아니다.**
