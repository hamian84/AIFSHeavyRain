# 근거 등록부 및 복원 감사

2027-01-02 KST 갱신 · [기준 커밋 a87265c](https://github.com/hamian84/AIFSHeavyRain/commit/a87265c5e9ffb94b55aaea9a0c5516c2a3b01d27) · Step10 종합판단 배치 개선 코드 작성·격리 검증 완료 / 운영 및 Git 미반영

## 2027-01-02 Step10 종합판단 배치 개선 근거

| 근거 | 확인 범위 | 해석의 한계 |
|---|---|---|
| [2027010112 실제 운영 페이지](https://aifsheavyrain.duckdns.org/2027010112/) | 초기시각 2027-01-01 21 KST, 생성시각 2027-01-02 07:59 KST, 표출 후보 4개. 1,363 CSS px 너비에서 기존 일기도와 판단 영역 높이를 실측 | 수정 전 화면의 증거이며 수정 후 여백 감소량은 미실측 |
| [기준 main a87265c](https://github.com/hamian84/AIFSHeavyRain/commit/a87265c5e9ffb94b55aaea9a0c5516c2a3b01d27) | `func/step10/forecaster_product.py` 원본 Git blob `7114d1fe600b37c08d0b06b5f18aea2530f01aec` 일치 | 운영 서버의 배포 파일 전체 지문은 미확인 |
| 사용자 승인 권장 HTML 시안 및 수정 코드 | 상단 좌우 유지, 종합판단·상세 분석 전체 너비. 수정 파일 Git blob `71dfcc7b5a46563e5be2680bc56bce222cb3149d`, SHA256 `b2490098afbc2229818382d5394ffe8c86c298f4690fa16cabedb5963a30437c` | 시안·변경본의 실제 브라우저 렌더링 미수행 |
| 격리 렌더링/전후 DOM 비교 | 원본 운영 HTML 조각 활용 네 후보 분석·상세분석 원문 일치. 전체 템플릿 4·1·0개 조건 및 JavaScript 동일 | 관련 없는 의존성은 대체; 전체 모듈 import, 운영 Step10 실행 및 UI 통합시험 아님 |
| 최초 코드 단독 배포 ZIP | SHA256 `9ef3315526776d460596308f0b83254777662684dd55acbb5358d3ef0f074c5c` | 문서 추가 통합 ZIP과 구분. 실제 적용·Git 반영 미확인 |

원본 HTML, 이미지, 임시 시험파일 및 배포 보고서는 Git에 추가하지 않는다. [검증 이력](VALIDATION_HISTORY.md)에 시험 범위와 미수행 사항을 기록한다.

---

> 아래는 이전 기록이며 당시 기준과 상태를 그대로 보존한다.

2026-12-29 KST 갱신 · [기준 커밋 b85b654](https://github.com/hamian84/AIFSHeavyRain/commit/b85b65437704688957ab3563a4a5ee1631dded7c) · 1~7차 최적화 운영 시험 확인 / Git 반영 전

## 2026-12-28~29 최적화 근거

| 근거 | 확인 범위 | 해석의 한계 |
|---|---|---|
| GitHub `main` 기준 `b85b65437704688957ab3563a4a5ee1631dded7c` | 문서 원문 8개를 해당 커밋에서 조회하고 로컬 기준 자료와 대조 | 최적화 코드 Git 병합 전 |
| 1차 최적화 보고·진행 기록 | 수정 경로, 지도 15쌍, 모의 시험, 측정 조건 | 운영 실측이 아닌 로컬 국소 시험 |
| 2~4차·5차·6~7차 최적화 결과 및 검증 기록 | 차수별 코드, 파일 식별값, 모의·GRIB 시험, 변경 범위 및 후속 시험 조건 | 실제 모델 호출 비용·성능은 별도 실증 필요 |
| 누적 배포본 및 파일별 SHA256 | 중복 제거한 운영 변경 경로 27개, 공통 모듈 의존성 및 import 재현 | 운영 서버 배포 파일 전체의 SHA는 미확인 |
| 사용자 제공 `2026122800_v4.zip`, `2026122800_v7.zip` | run_status, 단계별 JSON, PNG 및 참조 해시 비교, Step09 재검증·Step10 제품 구성 재현 | 원본 전체 로그, 실제 최종 HTML, 운영 서버 및 웹 실시간 상태는 이 비교에서 확인하지 않음 |
| 2026-12-28 Step04 실패 로그 발췌 | 12:15:03 UTC `file_version` import 실패 식별 | 서버의 정확한 배포 파일 버전은 로그만으로 확정 불가 |

운영 결과의 증거는 원자료·JSON·이미지와 별도로 검증·비교 요약만 Git에 기록한다. 원본 ZIP, 모델 인증정보, 내부 전체 로그, 일시적 작업 디렉터리는 저장소에 추가하지 않는다. 수치 및 검증 범위는 [검증 이력](VALIDATION_HISTORY.md)을 참고한다.

> 이하의 기존 개발·검증 기록은 당시 상태를 보존한 것이다. 기존 v03·v04 병합 전 검토 기록의 기준 커밋은 d7c838d이며, 이번 최적화 4차·7차 시험과는 별개다.

## v03·v04 비교 근거

- 공개 기준은 PR #11 병합본이다. 당시 AWS HEAD `14c8281`과 공개 기준의 파일 내용은 같지만 AWS 작업 디렉터리에는 별도 변경이 있었다.
- 운영 소스는 제공된 `AIFSHR(1).zip`을 기준으로 검토했다. 공급자 선택은 `func/shared/ai_provider.py`, 강수 경계 표시는 `func/step05/renderer.py`, 최대 강수량 표현은 `func/shared/forecaster_quantitative.py`에서 확인할 수 있다.
- 아래 해시와 AI 실행 결과는 기존 검증 기록에서 인용한다. 원본 운영 자료와 로컬 인증 파일은 공개 대상에서 제외한다.

## 2026-12-27 운영 방법 검토 근거

- 대상 이력은 `daou/2026122600/history/`의 `AN_2026122600_20261227T051253Z_BAB329B53230`과 `AN_2026122600_20261227T065834Z_41CF67366FAE`이다. Step03·04·07 및 Step04 출처 파일의 양쪽 SHA-256이 각각 일치한다.
- 운영 직접강수 근거는 Step03이 지정한 `daio/2026122600/step02/overview_data.json`이며 SHA-256은 `e467e6b71303ddf17aa79c1fe4dc0d44094c1564393ef24d975ec00a5b9df142`이다. F048 풍향은 AIFS 원본 U/V와 `REQ_CAND002_008_QL_MOISTURE_FLUX850_WIND850_F048.png`로 대조했다. 풍향 산식 기준은 [ECMWF의 U/V 풍향 정의](https://confluence.ecmwf.int/pages/viewpage.action?pageId=133263625)다.
- 14건 추적표와 검증 수준은 [운영 검증 이력](VALIDATION_HISTORY.md#2026-12-27-2026122600-운영-분석-방법-독립-검토)에 있다. 운영 이력 원본과 독립 시험 산출물은 서로 다른 경로에 보관했다.

**이전 작성 기준:** 2026-11-26(KST; Step04 수정 및 운영 웹 검토 근거 추가. 기존 증거는 당시 시점 기준으로 보존)
**목적:** 이 문서 묶음의 사실이 실제 커밋·수행파일·과거 대화·추정 중 어디에서 나왔는지 구분하여 재검증할 수 있도록 한다.

## 1. 증거 등급

| 기호 | 등급 | 설명 | 허용하는 주장 |
|---|---|---|---|
| G1 | Git 검증 | GitHub가 현재 제공하는 특정 커밋/파일 변경 | 어떤 파일을 어떤 커밋에서 변경했는지, main 병합 여부 |
| R1 | 산출물 검증 | 동일 초기시각의 원본/재수행 JSON·run_status 등 | 실측된 실행상태, Step09 상태, Step08/09 상태 차이 |
| W1 | 웹 검증 | 특정 init의 운영 게시 페이지 본문 | 조회 시점의 표시 상태·문장·생성시각 |
| C1 | 과거 대화 기록 | 사용자 실측 로그 인용 또는 당시 상세 상담 요약 | 당시 발견한 문제·작성된 패치·사용자 보고 수치 |
| P0 | 제안·추정 | 당시 제안·위험 분석·후속 연구 필요성 | 미적용 계획 또는 조사 과제만 |

**주의:** G1의 날짜는 **버전 관리에 반영된 날짜**이지 최초 아이디어·실제 문제 발생 시점이 아니다. C1의 ‘수정파일 제공’은 시스템에 배포·검증됐다는 의미가 아니다.

## 2. GitHub 증거 — 외부에서 확인 가능

| ID | 기준 | 내용 |
|---|---|---|
| G-001 | [`24ff2e2` 초기 운영본](https://github.com/hamian84/AIFSHeavyRain/commit/24ff2e291468384fd790303bd451e2e6c59e2434) | 최초 Git 업로드, Step01~10 및 프롬프트·설정 스냅샷 |
| G-002 | [`2f5a1a1` P1 수정](https://github.com/hamian84/AIFSHeavyRain/commit/2f5a1a166f4d46ab37c0db60e99628f6cd99eae5) | 4개 Python 파일, 총 +49/-7줄 수정 |
| G-003 | [`4b66fc3` PR #1 병합](https://github.com/hamian84/AIFSHeavyRain/commit/4b66fc32dd012ec95e0ee73ff7136973f07c781d) | P1 코드 `main` 반영 |
| G-004 | [`82f42b1` .gitignore](https://github.com/hamian84/AIFSHeavyRain/commit/82f42b193663bb65f8ccf4b9af276ca7524d05f0) | `/scripts/his_run_pipeline.ksh` 제외 |
| G-005 | [`945320f` Step04/Step07 수정·회귀 테스트](https://github.com/hamian84/AIFSHeavyRain/commit/945320fed4003102e072197734dc033936df6dd3) | `func/step04/pass1_engine.py`, `func/step07/checks.py`, 관련 테스트 2개; unittest 17건 통과 |
| G-006 | [`4d797cc` Step07 평가 불가 상태 결정론 검증](https://github.com/hamian84/AIFSHeavyRain/commit/4d797cc4eefc3985a11b5447026575c4052c6e81) | 필수 scope 메타자료 누락 처리, 불완전 평가의 `insufficient_evidence / indeterminate` 강제, Anchor 지문 계약 버전 및 Step07 회귀 테스트 13건 |
| G-007 | [`15b0e07` / PR #5 병합](https://github.com/hamian84/AIFSHeavyRain/commit/15b0e076f897a77cdd7f5fd6d6ea8ee966997b60) | 2026-11-08 00:26 KST, `main`에 Step04·07·08 모듈 역할 분리, Cleanup 등 31개 파일 반영 |

2026-11-04 당시 검토 기준: `main`/`d37500b`. 당시 PR의 코드 커밋은 G-005·G-006이며, 이 서술은 병합 이전 시점의 기록이다. 2026-11-06 갱신 당시 최신 공개 `main`은 `ffa5f78`이다. 운영 산출물 R-005는 G-006의 최종 validator를 사용해 재생성한 결과가 아니다.

## 3. 업로드 ZIP 증거 — 로컬/대화 자료, Git 업로드 금지

아래 SHA256은 이 문서 생성 환경의 **원본 ZIP 바이트**를 대상으로 계산했다. 원시자료·이미지·API 인증파일이 포함될 수 있으므로 ZIP 자체를 공개 저장소에 올리지 않는다.

| ID | 파일명 | SHA256 | 내용 |
|---|---|---|---|
| R-001 | `oper_AIFSHeavyRain.zip` | `e7586bec6e14d4b921ae1077d5497051e96758f31e75681a2d9302b096b74cbe` | 이전 운영 코드 스냅샷, scripts/func/prompts/daba/envi |
| R-002 | `daio(20261029-120756).zip` | `2c592c36b0db9141847b1a4265971c03aacf339486b29469d7e2a4d41e5dc03f` | 4회 초기시각 수정 전 Step 결과 |
| R-003 | `daio(20261029-160538).zip` | `65a1e5ff0c834594798cd1df087bf5696ace0edd2cf3e147b3d62af5e3cd7ef6` | 같은 4회 초기시각 Step08~10 수정 후 |
| R-004 | `AIFSHeavyRain_daio(6).zip` | `e15b1cc227c98c1fb8a6c9971be66a5c597f06a405c3c4b6e6a1b123665e99ae` | 신규 `2026102912` 전체 실행 |

### R-005 — 로컬 `2026110300` 실행자료 (원본 Git 제외)

필요한 JSON만 읽어 SHA256을 기록했다. 실행 JSON·웹 제품 원본과 이미지 자산은 저장소에 추가하지 않았다.

| 경로(저장소 밖 실행 산출물) | SHA256 |
|---|---|
| `daio/2026110300/run_status.json` | `e1659bb37d3c9397c18735a83a3632d72d5d428e562568e6edac5fe2b7031929` |
| `daio/2026110300/step04/codex_cli/pass1_result.json` | `35db4e9eba7faa5aa432ba1e5664b61759a330eec48d82722f7887cb90ef42e4` |
| `daio/2026110300/step04/codex_cli/step04_analysis_provenance.json` | `880fb2b792f7bee62527b54b92401db13a405c3854fcbfca2c6280b456c919c8` |
| `daio/2026110300/step07/pass2_check_results.json` | `c76e60d4479e71b396f9f1aa7b5938feef15ab13e367c52dadff80cd3d9d96a4` |
| `daio/2026110300/step08/pass2_result.json` | `d948d1b1eec495c01f4fd1734656e14d53e5bfa68a2f4cf98e8ee5e925b8a7b9` |
| `daio/2026110300/step09/operational_result.json` | `91f06e612d9252a75abb5272c2e56565083c7de5b85f9faf4f14f35186a9219d` |
| `daou/2026110300/forecaster_product.json` | `80971afb886396d2ad1795c4d5973b3b3004662b112408daefdd320ebee59a3b` |

**중요 보안 주의:** `oper_AIFSHeavyRain.zip`에는 `envi/api_keys.env`와 과거 백업형 환경파일이 포함되어 있다. 이 파일들을 GitHub, Git Issue, PR, 공개 문서에 첨부하지 않는다. 실제 키/토큰 값은 이 문서에서 읽거나 전재하지 않았다. 과거 배포 여부와 노출 가능성은 별도 보안 점검 대상이다.

## 4. 실행 자료에서 직접 확인한 경로

| 확인사항 | 검증 근거 |
|---|---|
| 4회 Step07 확인항목 23/31/29/27 | R-002/R-003: `<init>/step07/pass2_check_results.json` |
| Step08 지속성 2→5 및 해당 Check | R-002/R-003: `<init>/step08/pass2_result.json`, `<init>/step09/operational_result.json` |
| Step09 15/15 valid·surface | R-003: `<init>/step09/operational_result.json` 및 run_status |
| `run_status` partial_completed | R-003: `<init>/run_status.json` |
| 신규 2026102912 Step01~10 completed | R-004: `2026102912/run_status.json` |
| 신규 Step07 Check 25, Step08 3, Step09 3 | R-004: `step07/`, `step08/`, `step09/` JSON |
| `2026110300` Step01~10 완료와 단계 요약 | R-005: `run_status.json` 및 Step04~10 결과 JSON |
| `2026110300` Step04 direct-signal audit 11 required / 5 covered / 6 missing | R-005: `step04_analysis_provenance.json` |
| `2026110300` CAND_003 direct precipitation `insufficient_evidence`, Step09 hidden | R-005: Step07/08/09 결과와 로컬 제품 JSON |

## 5. 실제 운영 사이트 — 조회 시점의 변동성 주의

- [`2026102712`](https://aifsheavyrain.duckdns.org/2026102712/)
- [`2026102800`](https://aifsheavyrain.duckdns.org/2026102800/)
- [`2026102812`](https://aifsheavyrain.duckdns.org/2026102812/)
- [`2026102900`](https://aifsheavyrain.duckdns.org/2026102900/)
- [`2026102912`](https://aifsheavyrain.duckdns.org/2026102912/)
- [`2026110300`](https://aifsheavyrain.duckdns.org/2026110300/)

`2026110300` 링크는 사용자가 제공한 운영 URL이다. 이번 검토에서 live 페이지를 도구로 불러오지 못했으므로 해당 URL의 현재 응답을 검증 근거로 쓰지 않고 R-005 로컬 제품 JSON을 사용했다. 현재 `/latest/` 또는 동일 init의 페이지는 재발행할 수 있다. 최초 웹 조회 내용과 나중 결과가 달라질 수 있으므로 불변 검증에는 R-002~R-005와 `daou` 이력 스냅샷을 사용한다.

## 6. 과거 대화 기록 기반 사건군 (C1)

| 사건군 | 근거 시점 | 검증 강도·주의 |
|---|---|---|
| 초기 Phase 1A/2-pass/수동 AI | 6/08, 6/18, 6/22, 6/23, 6/29 | 과거 사용자 수행 보고·검토. 현재 Git 당시 커밋 없음 |
| 데이터 수집·진단 | 7/02, 7/11, 7/21, 7/23, 7/30~31 | 당시 실행 수치 일부 사용자 제공. 현재 파이프라인과 버전 차이 존재 |
| AWS 배포·Step07/08 장애 | 8/13, 8/17~20, 8/25 | 터미널 로그·대화 맥락. 각 해결책의 실제 반영 여부는 부분 미확정 |
| 직접 강수 anchor·표출·Step07 3회 | 9/01~03, 9/14, 9/17, 9/21, 9/29 | 개선 제안과 재실행 확인 혼재: 본문에서 분리 |
| 연속 검증 오류 및 대응 | 10/02, 10/05, 10/12~19, 10/21~22, 10/25 | 오류 발생은 확인되나 최종 패치 적용 증거가 불완전한 항목 존재 |
| P1 원인·재검증·Git | 10/27~30 | Git/두 개 daio ZIP/웹페이지를 함께 확인 가능 |
| Step04 후보 범위 복구·Step07 평가 가능성 상태 구분 | 11/03 UTC | G-005 코드·테스트 커밋, R-005 운영 JSON | 구현·회귀검증 및 저장 실행 결과 확인; 웹 브라우저 표시·기상학적 정확도는 미검증 |

## 7. 엄격 검토에서 배제한 주장

1. ‘이 프로젝트의 전체 대화와 메모리의 모든 문장을 전수 읽었다’ — 현재 도구는 일부 과거 맥락만 반환하므로 **주장하지 않음**.
2. ‘2026-10-27 이전 모든 수정은 GitHub에서 추적할 수 있다’ — 최초 커밋 이전이라 **불가**.
3. ‘당시 제안한 모든 패치는 AWS 서버에 적용됐다’ — 별도 실행/코드 확인 없이는 **미확정**.
4. ‘이번 5회 재실행으로 현업 예보성능이 검증됐다’ — 검증된 것은 **파이프라인·근거 계약과 일부 결과 정합성**.
5. ‘2026102912 환경 지속성 판단 제한은 반드시 코드 오류다’ — 적격 Check 부족 가능성이 있으므로 **미확정**.
6. ‘웹페이지 텍스트 추출 성공은 모든 PNG·지도·JavaScript 정상이다’ — **아님**.
7. ‘10월 5일 구버전의 5mm 논의가 현재 1.0mm/6h 정책보다 우선한다’ — **아님**.


## 8. 기록 신뢰도 향상을 위한 다음 수집 항목

추후에는 Git PR 본문에 `init`, `candidate_id`, `check_id`, 단계별 입력 해시, 오류 코드, 수정 커밋, 재실행 결과, 웹 검증 URL, 적격성 반례 테스트를 함께 기입한다. 실행 전체 ZIP은 저장소 밖에 보관하고 SHA256만 문서에 넣는다.

## 9. 2026-11-06 실행근거 추가 (R1 / 코드 Diff 미확인)

| 자료 | SHA-256 | 확인 범위 |
|---|---|---|
| `logs.zip` | `96fcaa4579218e86f5c4a094ef750c99e9113352a22526ce0077ec78b69e458d` | 최초 Step08 실패와 12:17 UTC 재수행 성공 로그 |
| `daio(2).zip` | `6b628206997296e2c6a328a6e6376700e18681d2f5696f1464699a9946932ba6` | 21:17 KST 실행 Step08·09 최종 상태 |
| `daio(3).zip` | `9c4a751f503fcf858e561bf6267035616c06fef513d8bb2eb12f2a54744d8e45` | 22:12 KST 새 Step08·09 JSON, Step04~07 동일 |

- GitHub 공개 기준 `main`: [`ffa5f78`](https://github.com/hamian84/AIFSHeavyRain/commit/ffa5f7869204610b1693060c6844c960a14566c1). 이 커밋은 `.gitignore`의 `/tests/` 제외를 반영한 것이며, 11월 6일 미커밋 Step08 코드 수정 커밋은 아니다.
- **증거 수준:** 위 ZIP은 R1 실행 산출물 증거다. 서버 로컬 코드 Diff를 아직 받지 못했으므로 실제 수정 파일·함수에 대한 G1 변경 검증은 불가능하다. Git에 ZIP 원본을 올리지 않는다.
- Step08/09 최종 수치와 출처, 미확인 재발 위험은 `VALIDATION_HISTORY.md`, `KNOWN_ISSUES.md`의 11월 6일 항목 참고.

## 10. 2026-11-13 현행화 추가 근거 및 미병합 수정본

- **G1 확인:** [GitHub `main` `15b0e07`](https://github.com/hamian84/AIFSHeavyRain/commit/15b0e076f897a77cdd7f5fd6d6ea8ee966997b60), PR #5 병합과 31개 파일 변경. 현재 Step04/07/08 운영 모듈명은 이 커밋의 저장소 파일을 기준으로 함.
- **R-006 원본 실패 DAIO:** `AIFSHeavyRain_daio.zip`, SHA256 `b8d72f2227417e6d7a7fc012e68941fde816d2e2e60bbc99d690fc0e7cec7b84` (사용자 제공 원본 ZIP 바이트). `2026111112/step07/diagnostics/grounding_failures.json`, `step06/pass2_input_package.json`, `step05/diagnostics/REQ_CAND002_005.json`, `step04/codex_cli/pass1_result.json`로 원인 조사. **공개 저장소에 ZIP 원본을 올리지 않음.**
- **C1 수정 후 운영 확인:** 2026-11-13 사용자 메시지에서 "수정한 내용이 문제없이 수행되는 걸 확인했어"라고 보고. 정확한 재수행 init·로그·Step08~10 산출물은 제공되지 않았으며, 사용자 보고를 R1 직접 실행 검증으로 승격하지 않음.
- **수정본 제공물:** `AIFSHR_STEP07_MAJORITY_GROUNDING_FIX_20261112.zip` (이전 응답에서 제공; 수정 코드 6개 + `MODIFICATION_REPORT.md`). 당시 산출물 SHA256 `3f9dbc7ce455059b5c77463e169e87815ab430b65d6795e7454a59ff636cb9e9`. 이 ZIP 제공이 곧 GitHub `main` 반영을 의미하지는 않음.
- **현행 저장소 경계:** 검토 시점 `main=15b0e07`, 최근 수정본은 사용자 운영 적용 확인 단계이지만 Git 저장소에는 아직 미커밋/미병합 상태. 문서 커밋에서도 이 구분을 유지해야 함.

## 11. 2026-11-15 Step04·08 수정본 및 사용자 시험 보고 근거

- **G-008 공개 Git 기준:** [`8afd3c3` / PR #6 병합](https://github.com/hamian84/AIFSHeavyRain/commit/8afd3c329d4fa1358adeb9e6d2035bb371e8732e). 2026-11-15 조회 시점의 `main` HEAD. 이 커밋의 Step04 정규화 버전은 `1.0.0`, Step08 최초 AI 요청에는 수정된 물리량별 `observable_grounding_contract`가 아직 연결되지 않았다. 즉 이번 Step04·08 수정본은 **공개 Git 미병합**.
- **R-007 수정 전 오류 자료:** 사용자 제공 `daio(4).zip`, SHA256 `df6264bf21cf9009c4240ce766ccc6e27018f9f436e103b56662d9db551e89fe`. 내부 `2026111312/step04/codex_cli/failure_summary.json`의 `HYPOTHESIS_CHECK_ROLE_CONFLICT` 기록을 확인. 실행 자료 전체 ZIP은 Git 업로드 금지.
- **C-008 Step08 실패 로그:** 사용자 제공 `2026111312` Step08 `OBSERVABLE_IDENTITY_INVALID`, `CAND_002` 재생성 두 차례 후 실패. 상세자료 존재와 실제 사용 판독의 차이가 원인 판단의 출발점이며, 실패 AI 서술 원문 전체는 이 기록에 없음.
- **수정본 제공 근거:** Step04 `AIFSHR_STEP04_VALIDATION_OPTIMIZATION_20261114.zip`은 이전 수정·시험 기록에 근거하며 이 문서 갱신 시 ZIP 바이트를 다시 확보하지 못했다. Step08 `AIFSHR_STEP08_GITHUB_MAIN_MODIFIED_20261114.zip`, SHA256 `75c9e742ee7bec3b618e944e61022320d26f7bb6422b9219ad66fa19fb5f0dc0`은 해당 바이너리 파일이 이 대화에 존재해 확인했다.
- **C-009 사용자 시험 보고:** 2026-11-15 사용자 발화 "앞서 step04, 08을 수정한 코드로 테스트도 완료했어". **C1 등급**으로 기록. 재실행 성공 로그 및 최종 출력의 R1 독립 검증, 실제 운영 파일의 체크섬 대조, Git 반영 완료의 G1 증거로 승격하지 않음.
- **별도 Step07 자료:** `daio(5).zip`, SHA256 `3c21a2b007324f9e54f59a785952dadc14f6bdc24c7315735bfc6ebfa9323db4`. `2026111400/CAND_008/CHK_CAND008_04` 위치 서술과 `relative_sector` 충돌을 확인한 실패 기록이며, Step04·08 수정의 효과를 뒷받침하는 근거는 아님.

## 신규 근거 2026-11-18

원본: hamian84/AIFSHeavyRain main commit 9c93f0bf525878fe35509d149e5383cf3174b195.
변경: func/step05/synoptic_products.py, func/shared/synoptic_policy.py, Step04 스키마/프롬프트, Step05 카탈로그, Step08/09/10 소스 및 게시 스키마.
시험: tests/test_synoptic_integration.py (합성 7건 통과).
미확인: 실제 GRIB, 모델 응답, 전단계 운영 검증, 브라우저 및 관측 기반 예측성능.

## 2026-11-26 Step04 검증 계약 개선 근거

- **G1:** [기준 `main=c619c10`](https://github.com/hamian84/AIFSHeavyRain/commit/c619c10cf9c96a048f1abbe6cfdedf60f7cdcaa6). 이번 변경은 작업 브랜치의 변경사항이며 main 병합 여부는 이후 Git 이력으로 확인한다.
- **R1(수정 전 자료):** `daio_2026112512.zip`, SHA256 `8d30fa79c06af9d387ac00d0d698160b09ca6a3e1643381598c7f8bf4095ca95`. 이전 예측시간 오류의 산출물로, 두 번째 정량 계약 오류나 성공 재수행 결과로 간주하지 않는다.
- **C1:** 사용자 제공 정량 계약 실패 로그(2026-11-26 01:51:54~02:01:52 UTC), 재수행 완료 보고 및 작업 브랜치 `git diff --stat`/`--check` 출력. 전체 내부 로그나 실패 AI 원문은 미확보.
- **수정본:** `AIFSHR_STEP04_QUANTITATIVE_CONTRACT_FIX_20261126.zip`, SHA256 `15f25c866728bcf39b3c06af03e63c0cc49bc37ad2083fecffba3d73efdeff0a`. 5개 운영 파일 및 수정 보고서. 이번 문서 작성 시 ZIP 바이트의 SHA256과 내부 5개 운영 파일의 Git blob SHA-1을 대조했다. 문법·격리 검증은 수정본 보고서에 기록한다. ZIP 및 실행자료는 Git에 포함하지 않는다.
- **W1:** [운영 페이지](https://aifsheavyrain.duckdns.org/latest/), 2026-11-26 조회, 초기 2026112512/생성 11:42 KST. 브라우저 연동으로 본문 확인: 표출 1·비표출 0, 동해중부 강수, 상세 확인 6건, 정량 비교 및 종관 배경 표출. 동일 init 재게시로 바뀔 수 있는 화면이며 원본 JSON/이미지 검증 또는 예측성능 증거가 아니다.
