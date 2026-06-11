# RED Skeleton — AAA 테스트 골격

> **슬래시:** `/red-skeleton` (인자·질문 없이 즉시 실행)  
> **범위:** `tests/`만 수정. **Assert 본문까지** 작성. `src/` 수정 금지.  
> **SSOT:** `.cursorrules` · `docs/FUNCTION_CONTRACT.md` §4 · `red-test-plan` 로직

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: RED-SKELETON (TC-{id})
```

`{id}`는 §2 자동 추론 결과.

---

## 2. 자동 추론 (추가 입력·질문 금지)

`red-test-plan`과 동일 규칙으로 **다음 TC 1건**을 정한다.

- 해당 `test_tc_{id}_*` 함수가 **이미 있고 assert가 채워져 있으면** → 수정하지 않고 "이미 RED 완료" 보고 후 종료.
- 없으면 → AAA 골격 + **최종 GREEN 기준 assert**를 새로 작성.

---

## 3. AAA 절차 (필수 구조)

```python
def test_tc_{id}_{slug}():
    # Arrange
    grid = { ... }

    # Act
    result = {함수}(grid)

    # Assert
    assert result["status"] == "fail"  # 또는 pass 케이스
    assert result["failed_lines"], "..."
    assert any("..." in line for line in result["failed_lines"])
```

**함수 계약:**

```
grid → { "status": "pass"|"fail"|"incomplete", "failed_lines": [...] }
```

**DEFAULT_REGISTRY** (Arrange 공통):

```python
DEFAULT_REGISTRY = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}
```

---

## 4. TC별 Assert 키워드 (SSOT)

| TC | grid.raw / 입력 | status | failed_lines 키워드 |
|----|-----------------|--------|---------------------|
| TC-2a | `meter` | fail | `Invalid format` |
| TC-2b | `meter:abc` | fail | `Invalid number` |
| TC-2c | `meter:-1` | fail | `Negative` |
| TC-2d | `cubit:1` | fail | `Unknown unit` |
| TC-1a | unit `meter`, value `1` | pass | `conversions` feet≈3.28084 |
| TC-1b | feet 3.28084 | pass | meter≈1.0 |
| TC-1c | 동일 2회 | pass | 결과 동일 |
| TC-1d | meter 2.5 + format table | pass | `8.2 feet`, `2.7 yard` |
| TC-3a | cubit 등록 후 meter:1 | pass | TC-1a와 동일 |
| TC-3b | cubit:1 | pass | meter≈0.4572 |
| TC-3c | — | — | 전체 suite (별도) |

---

## 5. pytest 실행 (필수)

```bash
python -m pytest tests/{파일}::test_tc_{id}_{slug} -v
```

**RED 완료:** `FAILED` (AssertionError 또는 TypeError). `PASSED`면 RED 실패로 보고.

---

## 6. 보고 형식

```markdown
Phase: RED-SKELETON (TC-2b)

## 변경
- 파일: tests/entity/test_validation.py
- 추가/수정: test_tc_2b_invalid_number_rejected

## 실행
python -m pytest … -v

## 결과
FAILED — …

## 계약 체크
- [x] AAA 주석
- [x] tests/ 만 수정
- [x] assert 완화·skip·xfail 없음

## 다음
`/green-minimal` 또는 사용자 GREEN 지시
```

---

## 7. 금지

| 금지 | 이유 |
|------|------|
| `src/` 수정 | GREEN 전용 |
| assert **완화**·skip·xfail | `.cursorrules` |
| TC **2건 이상** 한 번에 | 1 TC = 1 RED |
| 사용자 **질문** | 슬래시만 동작 |
| `no tests collected`를 성공으로 보고 | FAILED 필요 |

---

## 8. 체크리스트

- [ ] Phase 첫 줄 + TC ID
- [ ] Arrange / Act / Assert 분리
- [ ] pytest FAILED 확인
- [ ] 금지 항목 없음
