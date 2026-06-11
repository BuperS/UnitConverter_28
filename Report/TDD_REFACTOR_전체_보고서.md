# TDD REFACTOR 보고서 — smell → safe (전체)

> **Phase:** REFACTOR (safe)  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §5](../docs/FUNCTION_CONTRACT.md#5-role설계-제약-런타임-계약-밖) · [PRD Test Loop](../docs/PRD.md#test-loop-테스트-루프)

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **작업** | `/refactor-smell` 진단 → P1·P2 `/refactor-safe` 전건 처리 |
| **원칙** | grid 계약·오류 메시지·수치 결과 **불변** |
| **pytest** | **18 passed** |

---

## 2. REFACTOR-SMELL 요약

| 우선순위 | 냄새 | 상태 |
|----------|------|------|
| P1 | 마법 상수 산재 (`config.py`) | ✅ `entity/constants.py` |
| P2 | `round(..., 1)` 리터럴 | ✅ `DISPLAY_DECIMALS` |
| P2 | `validation.py` fail dict 반복 | ✅ `_fail()` 헬퍼 |
| P2 | `registration.py` 인라인 regex | ✅ `REGISTER_UNIT_PATTERN` |
| P2 | 테스트 `DEFAULT_REGISTRY` 중복 | ✅ `entity.constants` import |

**양호 유지:** SRP(entity/boundary) · OCP(registry) · meter 경유 · CLI boundary 한정

---

## 3. 변경 사항

| 파일 | 변경 |
|------|------|
| `src/entity/constants.py` | **신규** — `METER_TO_FEET`, `METER_TO_YARD`, `DISPLAY_DECIMALS`, `DEFAULT_REGISTRY` |
| `src/entity/config.py` | constants에서 `DEFAULT_REGISTRY` import |
| `src/entity/formatting.py` | `DISPLAY_DECIMALS` 사용 |
| `src/entity/validation.py` | `_fail()` 헬퍼 추출 |
| `src/entity/registration.py` | `REGISTER_UNIT_PATTERN` 컴파일 상수 |
| `tests/entity/test_*.py` | `DEFAULT_REGISTRY` → `entity.constants` (assert 불변) |
| `docs/FUNCTION_CONTRACT.md` | `constants.py` 모듈 매핑 추가 |

---

## 4. pytest

```bash
python -m pytest tests/ -v
```

```
18 passed in 0.09s
```

---

## 5. 계약 체크

- [x] grid → `{status, failed_lines}` 불변
- [x] TC-1·2·3·U-* assert 불변
- [x] Golden matched 유지
- [x] 오류 메시지 문구 불변

---

## 6. ARRR 사이클 완료 상태

| Phase | 범위 | 상태 |
|-------|------|------|
| RED | TC-1·2·3 (11건) | ✅ |
| GREEN | entity + boundary | ✅ |
| GOLDEN | TC-1 approval | ✅ |
| REFACTOR | smell → safe | ✅ |

---

## 7. 미완료 (범위 밖)

| 항목 | 비고 |
|------|------|
| json/csv 출력 | README 추가 요구 |
| `register_unit` 실패 TC | 선택 |
| CLI 수동 검증 | `python UnitConverter.py` |

---

## 8. Mom Test

비율·검증·회귀는 TC로 고정; REFACTOR는 **구조만** 정리해 재확인 비용을 줄임.
