# TDD RED — 함수 계약 전용

> **범위:** `tests/`만 수정. `docs/FUNCTION_CONTRACT.md` TC 1건을 RED로 추가한다.  
> **참조:** `.cursorrules` · `docs/FUNCTION_CONTRACT.md` §4

---

## 1. Phase 선언 (필수)

응답·보고 **첫 줄**에 아래 형식으로 선언한다.

```
Phase: RED (TC-{번호}{소문자})
```

예: `Phase: RED (TC-2c)`

- 한 번에 **TC 1건만** RED한다.
- GREEN·REFACTOR 전환은 사용자 지시 후에만.

---

## 2. AAA 절차

| 단계 | 할 일 | 위치 |
|------|--------|------|
| **Arrange** | `grid` 입력 조립 — 계약에 맞는 키만 사용 (`raw`, `registry`, `unit`, `value` 등) | 테스트 상단 또는 함수 내 |
| **Act** | 대상 함수 1회 호출 (`validate_input`, `convert_length`, …) | `# Act` 주석 아래 1줄 |
| **Assert** | 결과 dict의 `status`·`failed_lines`(및 계약 부가 키)를 **엄격히** 검증 | `# Assert` 주석 아래 |

**함수 계약 (공통):**

```
grid  →  { "status": "pass" | "fail" | "incomplete", "failed_lines": [...], ... }
```

**RED에서 기대하는 실패:**

- 스켈레톤(`pass` 본문) → `incomplete` 또는 `AssertionError` → **둘 다 RED 성공**
- 구현 후 목표: `status == "pass"` (fail 케이스 TC는 `"fail"` assert)
- RED assert는 **최종 GREEN 기준**으로 작성한다 (완화하지 않는다)

**TC ↔ 파일 매핑:**

| TC | 파일 (Track B) |
|----|----------------|
| TC-1* | `tests/entity/test_conversion.py` |
| TC-2* | `tests/entity/test_validation.py` |
| TC-3* | `tests/entity/test_regression.py` |
| U-* | `tests/boundary/test_u_*.py` |

---

## 3. pytest 예시 (TC-2c — 음수 거부)

```python
import pytest

from entity.validation import validate_input

DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}


def test_tc_2c_negative_value_rejected():
    # Arrange
    grid = {"raw": "meter:-1", "registry": DEFAULT_REGISTRY}

    # Act
    result = validate_input(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"], "fail 시 failed_lines는 비어 있으면 안 됨"
    assert any("Negative" in line for line in result["failed_lines"])
```

**실행:**

```bash
python -m pytest tests/entity/test_validation.py::test_tc_2c_negative_value_rejected -v
```

**RED 완료 조건:** `FAILED` + `AssertionError` (또는 `status` 불일치). `PASSED`면 assert가 약하거나 `src/`가 이미 구현된 상태 → RED 실패.

---

## 4. 보고 형식

RED 작업 후 아래 템플릿으로 보고한다.

```markdown
Phase: RED (TC-2c)

## 변경
- 파일: tests/entity/test_validation.py
- 추가: test_tc_2c_negative_value_rejected

## 실행
python -m pytest tests/entity/test_validation.py::test_tc_2c_negative_value_rejected -v

## 결과
FAILED — AssertionError: assert 'incomplete' == 'fail'
(또는 assert result["status"] == "fail" 실패)

## 계약 체크
- [x] grid → {status, failed_lines} assert
- [x] tests/ 만 수정
- [x] assert 완화·skip·xfail 없음

## 다음
GREEN 지시 대기 — TC-2c 통과용 최소 구현은 src/entity/validation.py
```

---

## 5. 금지 (RED)

| 금지 | 이유 |
|------|------|
| `src/` **어떤 파일도** 수정·추가·삭제 | GREEN 전용 |
| `UnitConverter.py`, `docs/`, `pyproject.toml`, `.cursorrules` 수정 | RED 범위 밖 |
| assert **완화** (`==` → `in`, 오차 확대, 조건 제거) | 우회 |
| `@pytest.mark.skip`, `xfail`, `pytest.raises`로 RED 대체 | 우회 |
| `conftest`/fixture에 **비즈니스 로직** 구현 | 구현은 GREEN |
| TC **여러 건** 한 번에 추가 | 1 TC = 1 RED |
| `src/`를 채워 GREEN을 **가장** | TDD 위반 |
| `no tests collected`를 RED 완료로 보고 | assert 실패가 있어야 함 |

---

## 6. 체크리스트 (완료 전)

- [ ] Phase 첫 줄 선언
- [ ] FUNCTION_CONTRACT §4 TC ID와 테스트 함수명 일치
- [ ] Arrange / Act / Assert 주석 또는 구조 분리
- [ ] `python -m pytest` 실행 결과 **FAILED** 확인
- [ ] 금지 항목 위반 없음
