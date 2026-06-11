# TDD GREEN · Golden Master 보고서 — 전체 TC

> **Phase:** GREEN (전체 TC) + GOLDEN (TC-1 보강)  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §4](../docs/FUNCTION_CONTRACT.md#4-테스트-스펙-성공-기준--계약) · [PRD §3](../docs/PRD.md#3-성공-기준) · MagicSquare_1004 Approval 패턴

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **TC ID** | TC-2a~2d, TC-1a~1d, TC-3a~3c (11건) + config 4건 |
| **성공 기준** | #1 변환 비율 · #2 입력 검증 · #3 OCP·회귀 |
| **대상** | `validation`, `conversion`, `formatting`, `registration` |
| **선행** | [TDD_RED_전체TC_보고서.md](./TDD_RED_전체TC_보고서.md) — RED 11건 FAILED |

---

## 2. 세션 맥락

| 순서 | Phase | 결과 |
|------|-------|------|
| 1 | RED 전체 TC | 11 failed (TypeError) |
| 2 | **GREEN 전체 TC** | **15 passed** |
| 3 | Golden 점검 (MagicSquare 참고) | 인라인 assert만 — approval 인프라 없음 |
| 4 | **Golden 보강** | approval harness + golden 파일 + Report |
| 5 | pytest 전체 | **15 passed**, golden matched |

---

## 3. GREEN 변경 사항 (`src/`)

| 모듈 | 구현 요약 |
|------|-----------|
| `entity/validation.py` | grid → `:`/숫자/음수/미등록 단위 검증 |
| `entity/conversion.py` | meter 기준 환산 → registry 전 단위 `conversions` |
| `entity/formatting.py` | table 포맷, 소수 1자리 반올림 |
| `entity/registration.py` | `1 cubit = 0.4572 meter` 파싱 → registry 병합 |
| `boundary/cli.py` | CLI F1→F2→F5 오케스트레이션 (Track A) |

시그니처 통일: `def fn(grid: dict) -> dict`

---

## 4. Golden 보강 변경 사항 (`tests/`)

| 파일 | 내용 |
|------|------|
| `tests/_approval.py` | `assert_matches_golden`, `format_conversions` |
| `tests/golden/tc_1a_meter_1_conversions.approved.txt` | meter:1 변환 dict |
| `tests/golden/tc_1d_meter_2_5_table.approved.txt` | table 전체 3줄 |
| `tests/entity/test_conversion.py` | Golden 주석 + approval 연결 |
| `tests/boundary/` | U-CLI-01·02, U-REG-01 (Track A) |
| `Report/TDD_GOLDEN_TC-1_보고서.md` | Golden 상세 |

**TC-1d golden (SSOT):**

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

## 5. pytest 실행 결과

```bash
python -m pytest tests/ -v
```

```
18 passed (Track B 15 + Track A 3)
```

| 그룹 | TC | 결과 |
|------|-----|------|
| TC-2 | 2a~2d | PASSED |
| TC-1 | 1a~1d | PASSED (golden matched) |
| TC-3 | 3a~3c | PASSED |
| config | 4건 | PASSED |

---

## 6. 계약 체크

- [x] grid → `{status, failed_lines, ...}`
- [x] GREEN: `src/`만, tests assert 불변
- [x] Golden: TC-1 SSOT 고정, approval 파일 비교
- [x] `incomplete` 미반환
- [ ] REFACTOR 미진행

---

## 7. 발견 이슈 · 미완료

| # | 이슈 | 상태 |
|---|------|------|
| 1 | json/csv 출력 TC·구현 없음 | 미착수 (부가 기능) |
| 2 | `register_unit` 실패 TC 없음 | 미착수 |
| 3 | TC-3c TC-1c·1d 회귀 미포함 | 선택 보강 |
| 4 | CLI 수동 검증 | 미실행 |

---

## 8. Mom Test 연결

| 증거 | 성공 기준 | TC | 상태 |
|------|-----------|-----|------|
| 김민수 재확인 2번 | #1 비율·table | TC-1 + Golden | PASSED |
| 박지영 오타→재환산 | #2 검증 | TC-2 | PASSED |
| 이준호 팀장 재확인 | #3 회귀 | TC-3 | PASSED |

---

## 9. 다음 단계

| Phase | 작업 |
|-------|------|
| **REFACTOR** | `/refactor-smell` → `/refactor-safe` |
| **CLI** | `python UnitConverter.py` 수동 검증 |
| **선택** | json/csv TC, TC-3c 회귀 보강 |
