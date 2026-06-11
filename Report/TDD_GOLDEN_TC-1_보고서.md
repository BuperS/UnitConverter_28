# TDD Golden Master 보고서 — TC-1

> **Phase:** GOLDEN (TC-1a~1d)  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §4 TC-1](../docs/FUNCTION_CONTRACT.md#tc-1--변환-비율-성공-기준-1) · [PRD §3 #1](../docs/PRD.md#3-성공-기준) · MagicSquare_1004 Approval 패턴

---

## 1. Golden 기준

| TC | 키 | 기준값 | 저장 위치 |
|----|-----|--------|-----------|
| TC-1a | feet | 3.28084 ±1e-5 | 인라인 assert + golden 파일 |
| TC-1a | yard | 1.09361 ±1e-5 | 인라인 assert + golden 파일 |
| TC-1b | meter | ≈1.0 (feet 3.28084 입력) | 인라인 assert |
| TC-1c | 재현성 | 동일 `conversions` | 인라인 assert |
| TC-1d | table | 3줄 전체 출력 | `tests/golden/tc_1d_meter_2_5_table.approved.txt` |

**TC-1d golden 내용 (SSOT):**

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

## 2. 변경 사항

| 파일 | 내용 |
|------|------|
| `tests/_approval.py` | `assert_matches_golden`, `format_conversions` (신규) |
| `tests/golden/tc_1a_meter_1_conversions.approved.txt` | meter:1 변환 dict 기준 (신규) |
| `tests/golden/tc_1d_meter_2_5_table.approved.txt` | table 전체 출력 기준 (신규) |
| `tests/entity/test_conversion.py` | Golden Master 주석·approval 연결 |

---

## 3. pytest 실행

```bash
python -m pytest tests/entity/test_conversion.py -v -k "tc_1"
```

**결과:** 4 passed — golden **matched**

**기준 갱신 (필요 시):**

```bash
# Windows PowerShell
$env:UPDATE_GOLDEN="1"; python -m pytest tests/entity/test_conversion.py -v -k "tc_1"
```

---

## 4. 계약 체크

- [x] SSOT 수치 (PRD · FUNCTION_CONTRACT · README) 고정
- [x] TC-1 계열만 대상
- [x] assert 완화 없음 (부분 문자열 → 전체 출력 golden)
- [x] `src/` 미변경

---

## 5. Mom Test

김민수 "재확인 2번" → Golden Master로 비율·table 출력 1회 확정.  
구현 변경 시 `UPDATE_GOLDEN` 없이 pytest 실패 → 회귀 자동 감지.
