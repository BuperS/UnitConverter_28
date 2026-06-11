# UnitConverter_28 — ARRR 실습 체크리스트

> **일자:** {YYYY-MM-DD} · **페어/담당:** {이름}

---

## A — Arrange

| # | 항목 | 완료 |
|---|------|:----:|
| A1 | `/red-test-plan` — 다음 TC 선정 | ☐ |
| A2 | FUNCTION_CONTRACT §4 assert 확인 | ☐ |
| A3 | `/red-skeleton` — AAA 골격 | ☐ |

## R — Red

| # | 항목 | 완료 |
|---|------|:----:|
| R1 | Phase: `RED (TC-__)` 첫 줄 선언 | ☐ |
| R2 | `tests/`만 수정 (`src/` 금지) | ☐ |
| R3 | pytest **FAILED** 확인 | ☐ |
| R4 | assert 완화·skip·xfail 없음 | ☐ |

## G — Green

| # | 항목 | 완료 |
|---|------|:----:|
| G1 | Phase: `GREEN (TC-__)` 선언 | ☐ |
| G2 | `src/` 최소 구현만 | ☐ |
| G3 | 대상 TC **PASSED** | ☐ |
| G4 | grid → `{status, failed_lines}` | ☐ |
| G5 | `/golden-master` (TC-1 해당 시) | ☐ |

## R — Refactor

| # | 항목 | 완료 |
|---|------|:----:|
| RF1 | `/refactor-smell` — P1 냄새 확인 | ☐ |
| RF2 | `/refactor-safe` — 1건만 | ☐ |
| RF3 | `pytest tests/` 전체 PASSED | ☐ |
| RF4 | tests/ 미수정 | ☐ |

## R — Report

| # | 항목 | 완료 |
|---|------|:----:|
| RP1 | `/export-session` — Report 생성 | ☐ |
| RP2 | Transcript Export | ☐ |
| RP3 | Mom Test ↔ TC 매핑 기록 | ☐ |

---

## 성공 기준 (PRD)

| # | 기준 | TC | 완료 |
|---|------|-----|:----:|
| 1 | 변환 비율 TC | TC-1* | ☐ |
| 2 | 입력 검증 TC | TC-2* | ☐ |
| 3 | OCP 회귀 TC | TC-3* | ☐ |

---

## TC 진행판

| TC | RED | GREEN | Golden | 비고 |
|----|:---:|:-----:|:------:|------|
| TC-2a | ☐ | ☐ | — | |
| TC-2b | ☐ | ☐ | — | |
| TC-2c | ☐ | ☐ | — | |
| TC-2d | ☐ | ☐ | — | |
| TC-1a | ☐ | ☐ | ☐ | |
| TC-1b | ☐ | ☐ | — | |
| TC-1c | ☐ | ☐ | — | |
| TC-1d | ☐ | ☐ | ☐ | |
| TC-3a | ☐ | ☐ | — | |
| TC-3b | ☐ | ☐ | — | |
| TC-3c | ☐ | ☐ | — | |
| U-CLI-01 | ☐ | ☐ | ☐ | Track A |
| U-CLI-02 | ☐ | ☐ | — | Track A |
| U-REG-01 | ☐ | ☐ | — | Track A |

---

## 금지 확인

- ☐ RED에서 `src/` 수정 안 함
- ☐ GREEN에서 assert 수정 안 함
- ☐ git commit 사용자 요청만
- ☐ ㎡↔평·PyQt 등 표면 문제 미착수
