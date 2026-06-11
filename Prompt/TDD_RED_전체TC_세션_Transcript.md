# TDD RED — 전체 TC 세션 Transcript

> **Export 일자:** 2026-06-11  
> **프로젝트:** UnitConverter_28  
> **아카이브:** Dual-Track 적용 전 경로. 현재 SSOT: `docs/FUNCTION_CONTRACT.md` §4

---

## Turn 1 — `/red-test-plan`

**[사용자]**  
`/red-test-plan`

**[에이전트]**  
Phase: PLAN (RED). `tests/`·`src/` 읽기 전용 분석.  
다음 RED: **TC-2b** (`meter:abc` → `status: fail`, `Invalid number`). TC-2a 테스트 존재, TC-2b 없음.  
다음 커맨드: `/red-skeleton` 또는 `/tdd-red`.

---

## Turn 2 — `/tdd-red` (TC-2b)

**[사용자]**  
`/tdd-red`

**[에이전트]**  
Phase: RED (TC-2b). `tests/test_validation.py`에 `test_tc_2b_invalid_number_rejected` 추가.  
pytest: **FAILED** — `TypeError: validate_input() missing 1 required positional argument: 'registry'`.  
`src/validation.py` 스켈레톤이 grid 계약 미준수.

---

## Turn 3 — 전체 TC RED

**[사용자]**  
모든 TC에 대해 RED (`/red-test-plan` → `/tdd-red` 순서) 진행

**[에이전트]**  
Phase: RED (전체 TC). TC-2a·2b 기존, 나머지 9건 추가:

| 파일 | 추가 TC |
|------|---------|
| `test_validation.py` | TC-2c, TC-2d |
| `test_conversion.py` | TC-1a~1d |
| `test_regression.py` | TC-3a~3c |

pytest `tests/`: **11 failed, 4 passed** (config 4건 PASSED).  
11 TC 전부 RED 완료.

---

## Turn 4 — RED 완료·PRD·README 갭 분석

**[사용자]**  
모든 TC RED 마무리 여부 확인. `docs/PRD.md`, `README.md` 대비 누락·미충족 요구사항 확인.

**[에이전트]**  
**RED 완료:** §4 TC 11건 전부 존재, 전부 FAILED (TypeError).  

**갭 요약:**
- GREEN 미진행: validation, conversion, formatting, registration (`pass` 스켈레톤)
- `config.py` + `test_config.py`만 GREEN (설정 외부화)
- json/csv 출력 TC·구현 없음 (README 추가, PRD 부가)
- `register_unit` 실패 TC 없음
- TC-3c: TC-1c·1d 회귀 미포함 (`furlong:1`로 미등록 검증)
- CLI(`UnitConverter.py`)는 배선 완료, 본체 GREEN 전까지 실행 불가

권장 GREEN 순서: TC-2 → TC-1 → TC-3.

---

## Turn 5 — `/export-session`

**[사용자]**  
`/export-session`

**[에이전트]**  
Phase: EXPORT. Report·Transcript 생성.

---

## ARRR Phase 이력

| Phase | TC | 결과 |
|-------|-----|------|
| PLAN (RED) | TC-2b 선정 | — |
| RED | TC-2b | FAILED |
| RED | TC-2c, 2d, 1a~1d, 3a~3c | FAILED |
| — | 갭 분석 | RED 완료 확인 |
| EXPORT | 전체 세션 | 본 Transcript |

---

## 세션 산출물 목록

| 경로 | 유형 |
|------|------|
| `tests/test_validation.py` | TC-2a~2d (4건) |
| `tests/test_conversion.py` | TC-1a~1d (4건) |
| `tests/test_regression.py` | TC-3a~3c (3건) |
| `Report/TDD_RED_전체TC_보고서.md` | 결과 보고서 |
| `Prompt/TDD_RED_전체TC_세션_Transcript.md` | 본 Transcript |

---

## 미완료 · 다음 액션

| 항목 | 상태 |
|------|------|
| GREEN `validation.py` (TC-2) | 대기 |
| GREEN `conversion.py` + `formatting.py` (TC-1) | 대기 |
| GREEN `registration.py` (TC-3) | 대기 |
| REFACTOR (OCP·SRP) | GREEN 후 |
| json/csv TC (선택) | 미착수 |
