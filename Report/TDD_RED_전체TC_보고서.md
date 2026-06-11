# TDD RED 보고서 — 전체 TC (TC-1·2·3)

> **아카이브:** Dual-Track 적용 **전** 경로 기록. 현재 SSOT: [FUNCTION_CONTRACT §4](../docs/FUNCTION_CONTRACT.md#4-테스트-스펙-성공-기준--계약)  
> **Phase:** RED (전체 TC)  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §4](../docs/FUNCTION_CONTRACT.md#4-테스트-스펙-성공-기준--계약) · [PRD §3](../docs/PRD.md#3-성공-기준) · [README](../README.md)

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **TC ID** | TC-2a~2d, TC-1a~1d, TC-3a~3c (총 11건) |
| **성공 기준** | #1 변환 비율 · #2 입력 검증 · #3 OCP·회귀 |
| **대상 함수** | `validate_input`, `convert_length`, `format_output`, `register_unit` |
| **입력 (grid)** | 계약별 `raw`/`unit`/`value`/`registry`/`expr` 등 |
| **기대 결과** | fail 케이스: `status: fail` + `failed_lines`; pass 케이스: `status: pass` + `conversions`/`output` |

---

## 2. 세션 맥락

| 순서 | 산출물 | 상태 |
|------|--------|------|
| 1 | PRD · FUNCTION_CONTRACT · Harness | 선행 완료 |
| 2 | TC-2a RED (`test_tc_2a_missing_colon_rejected`) | 완료 (이전 세션) |
| 3 | `/red-test-plan` → TC-2b 선정 | 완료 |
| 4 | `/tdd-red` → TC-2b RED | 완료 |
| 5 | **전체 TC RED** (TC-2c~2d, 1a~1d, 3a~3c) | **본 보고서** |
| 6 | PRD·README 대비 갭 분석 | 완료 |
| 7 | GREEN | **미진행** |

---

## 3. 변경 사항

**수정 파일 (tests/ only):**

| 파일 | 추가 테스트 |
|------|-------------|
| `tests/test_validation.py` | TC-2b (기존), TC-2c, TC-2d |
| `tests/test_conversion.py` | TC-1a, TC-1b, TC-1c, TC-1d |
| `tests/test_regression.py` | TC-3a, TC-3b, TC-3c |

**src/ 미변경** — 4개 모듈(`validation`, `conversion`, `formatting`, `registration`)은 `pass` 스켈레톤 유지.

**TC-3c 참고:** 등록 후 미등록 단위 검증은 `furlong:1`로 대체 (`cubit`은 등록 후 통과해야 함).

---

## 4. pytest 실행 결과

```bash
python -m pytest tests/ -v
```

```
11 failed, 4 passed
```

| 구분 | 결과 | 비고 |
|------|------|------|
| TC-1a~1d | FAILED | `TypeError: convert_length() missing …` |
| TC-2a~2d | FAILED | `TypeError: validate_input() missing …` |
| TC-3a~3c | FAILED | `TypeError: register_unit() missing …` |
| `test_config.py` 4건 | **PASSED** | §4 TC 밖, `load_config` 이미 GREEN |

| 판정 | RED **성공** (11/11 TC) |
|------|-------------------------|

---

## 5. 계약 체크

- [x] FUNCTION_CONTRACT §4 TC 11건 전부 `test_tc_*` 존재
- [x] `tests/` 만 수정 (RED 단계)
- [x] AAA 구조 · GREEN 기준 assert
- [x] assert 완화·skip·xfail 없음
- [ ] GREEN 미진행 — 사용자 지시 대기

---

## 6. 발견 이슈

| # | 이슈 | 다음 조치 |
|---|------|-----------|
| 1 | `src/` 4모듈 시그니처가 grid 계약과 불일치 | GREEN 시 `grid: dict` → `{status, failed_lines, …}` 통일 |
| 2 | TC-3c가 TC-1c·1d 회귀 미포함 | GREEN 후 3c 보강 검토 |
| 3 | json/csv 출력 TC·구현 없음 | README 추가 요구, PRD상 부가 기능 |
| 4 | `register_unit` 실패 TC 없음 | F3 파싱 오류 TC는 선택 추가 |
| 5 | `config.py`만 GREEN 완료 | CLI는 변환 본체 GREEN 후 동작 |

---

## 7. PRD·README 대비 갭 요약

| 영역 | RED | GREEN | 비고 |
|------|-----|-------|------|
| 성공 기준 #1 (TC-1) | ✓ | ✗ | |
| 성공 기준 #2 (TC-2) | ✓ | ✗ | |
| 성공 기준 #3 (TC-3) | ✓ | ✗ | |
| 설정 외부화 (JSON/YAML) | — | ✓ | `test_config.py` PASSED |
| 동적 단위 등록 | TC-3 간접 | ✗ | |
| table 출력 | TC-1d | ✗ | |
| json/csv 출력 | ✗ | ✗ | 부가 기능 |

**권장 GREEN 순서:** TC-2 → TC-1 → TC-3

---

## 8. Mom Test 연결

| Mom Test 증거 | 성공 기준 | TC |
|---------------|-----------|-----|
| 김민수 "재확인 2번" | #1 비율 확정 | TC-1a~1d |
| 박지영 "오타 → 재환산" | #2 진입 차단 | TC-2a~2d |
| 이준호 "팀장 재확인" | #3 회귀 자동화 | TC-3a~3c |

---

## 9. 다음 단계

| Phase | 작업 |
|-------|------|
| **GREEN** | `src/validation.py` — TC-2a~2d 통과 |
| **GREEN** | `src/conversion.py`, `src/formatting.py` — TC-1a~1d |
| **GREEN** | `src/registration.py` — TC-3a~3c |
| **REFACTOR** | 전체 TC PASSED 후 OCP·SRP 정리 |
| **선택** | json/csv TC, TC-3c 회귀 보강 |
