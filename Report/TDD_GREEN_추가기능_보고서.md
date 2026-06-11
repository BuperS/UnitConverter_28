# TDD GREEN 보고서 — json/csv·등록 실패·U-CLI-03

> **Phase:** GREEN (추가 기능)  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §F5·§3](../docs/FUNCTION_CONTRACT.md) · [PRD §4](../docs/PRD.md#4-표면-문제--이번-프로젝트에서-하지-않을-것)

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **TC ID** | F5 json/csv · F3 실패 · U-CLI-03 |
| **성공 기준** | #1 (표시 반올림) · #3 (등록 실패 계약) |
| **대상** | `entity/formatting.py`, `entity/registration.py`, `boundary/cli.py` |
| **입력 (grid)** | `format ∈ {json,csv}`, `register_unit` 잘못된 expr, CLI `meter:2.5` + `--format json` |
| **기대 결과** | `status: pass` + 반올림된 출력 / `status: fail` + `Invalid registration` |

REFACTOR 완료(18 passed) 이후 REFACTOR 보고서 §7 미완료 항목을 TDD로 보강한 배치.

---

## 2. 세션 맥락

| 선행 산출물 | 상태 |
|-------------|------|
| RED→GREEN→GOLDEN→REFACTOR (TC-1·2·3, U-CLI-01·02) | ✅ 18 passed |
| `entity/constants.py` SSOT | ✅ |
| `Report/TDD_REFACTOR_전체_보고서.md` | 미완료 항목(json/csv 등) 명시 |

---

## 3. 변경 사항

| 파일 | 변경 |
|------|------|
| `tests/entity/test_formatting_extra.py` | **신규** — json/csv 반올림 assert |
| `tests/entity/test_registration_extra.py` | **신규** — 잘못된 등록 expr → fail |
| `tests/boundary/test_u_cli_03.py` | **신규** — `run_conversion(..., "json")` |
| `src/entity/formatting.py` | `_rounded_conversions()` 추출, json·csv 분기 구현 |

**핵심:** json/csv는 table과 동일하게 `DISPLAY_DECIMALS`(1자리) 반올림 적용.

```python
# formatting.py — json payload 예
{"source_unit": "meter", "source_value": 2.5,
 "conversions": {"meter": 2.5, "feet": 8.2, "yard": 2.7}}
```

`register_unit` 실패 TC는 기존 구현(`REGISTER_UNIT_PATTERN` 미매치)으로 즉시 GREEN.

---

## 4. pytest / 실행 결과

```bash
python -m pytest tests/ -v
```

```
22 passed in 0.10s
```

**CLI 수동 검증:**

```powershell
@("", "meter:2.5") | python UnitConverter.py
```

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

## 5. 계약 체크

- [x] grid → `{status, failed_lines, ...}`
- [x] RED: tests만 추가 → GREEN: `formatting.py` 최소 구현
- [x] TC-1·2·3·U-CLI-01·02 assert 불변
- [x] json/csv 반올림 = table과 동일 규칙
- [ ] `FUNCTION_CONTRACT.md` §4에 신규 TC ID formal 등록 (선택)

---

## 6. 발견 이슈

| # | 이슈 | 다음 조치 |
|---|------|-----------|
| — | 없음 | — |

---

## 7. 다음 단계

- 발표용 체크리스트·회고 (`/export-session` 완료)
- `FUNCTION_CONTRACT` §4에 F5-extra·U-CLI-03 행 추가 (문서 동기화 시)
- git commit은 사용자 요청 시

---

## 8. Mom Test 연결

| 증거 | 성공 기준 | TC |
|------|-----------|-----|
| 김민수 재확인 | #1 비율·표시 | json/csv도 8.2/2.7 고정 |
| 이준호 팀장 재확인 | #3 회귀 | 등록 실패 시 기존 registry 불변 |
