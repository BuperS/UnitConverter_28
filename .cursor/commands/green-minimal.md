# GREEN Minimal — 최소 구현

> **슬래시:** `/green-minimal` (인자·질문 없이 즉시 실행)  
> **범위:** `src/`만 수정. **RED를 통과하는 최소 코드**만. `tests/`·assert 변경 금지.  
> **SSOT:** `.cursorrules` · `docs/FUNCTION_CONTRACT.md` · 최근 FAILED RED TC

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: GREEN (TC-{id})
```

---

## 2. 자동 추론 (추가 입력·질문 금지)

1. `tests/`에서 `test_tc_*` 함수를 grep — **가장 최근 추가·FAILED 상태인 TC**를 GREEN 대상으로 선택.
2. 판별: 해당 테스트를 `pytest` 실행 — `FAILED`면 GREEN 진행, `PASSED`면 "이미 GREEN" 보고 후 종료.
3. 동률 시 TC ID 알파벳순 **마지막 FAILED** (보통 최신 RED).
4. 대상 모듈 (Track B `src/entity/`): TC-2→`validation.py`, TC-1→`conversion.py`/`formatting.py`, TC-3→`registration.py`/`conversion.py`. U-*→`boundary/cli.py`.

---

## 3. GREEN 원칙

| 원칙 | 내용 |
|------|------|
| **최소** | RED 1건 통과에 필요한 분기만 추가 |
| **계약** | `grid` 입력 → `{status, failed_lines, ...}` |
| **시그니처** | `def fn(grid: dict) -> dict:` — 스켈레톤 `(raw, registry)`면 **grid 단일 인자로 정렬** |
| **incomplete** | GREEN 후 `incomplete` 반환 금지 — pass/fail만 |
| **범위** | 리팩터·다른 TC 선구현·OCP 구조화는 **REFACTOR로 미룸** |

**fail 응답 패턴:**

```python
return {
    "status": "fail",
    "failed_lines": ["Invalid format. Use unit:value (ex: meter:2.5)"],
}
```

**pass 응답 패턴:**

```python
return {
    "status": "pass",
    "failed_lines": [],
    "unit": unit,
    "value": value,
    # 또는 conversions, output 등 TC가 요구하는 부가 키
}
```

---

## 4. pytest 실행 (필수)

```bash
python -m pytest tests/{파일}::test_tc_{id}_{slug} -v
```

**GREEN 완료:** 대상 TC `PASSED`. 실패 시 `src/`만 추가 수정 (assert 변경 금지).

**회귀 (해당 TC 통과 후):**

```bash
python -m pytest tests/ -v
```

---

## 5. 보고 형식

```markdown
Phase: GREEN (TC-2a)

## 변경
- 파일: src/entity/validation.py
- 요약: grid 수신, `:` 없으면 fail + Invalid format

## 실행
python -m pytest tests/entity/test_validation.py::test_tc_2a_missing_colon_rejected -v

## 결과
PASSED

## 계약 체크
- [x] grid → {status, failed_lines}
- [x] tests/ 미수정
- [x] 최소 구현만

## 다음
`/refactor-smell` 또는 다음 `/red-test-plan`
```

---

## 6. 금지

| 금지 | 이유 |
|------|------|
| `tests/` assert 수정·완화 | RED 계약 고정 |
| 범위 밖 리팩터·새 모듈 대량 추가 | REFACTOR |
| 다른 TC까지 한꺼번에 구현 | 1 TC = 1 GREEN |
| 사용자 **질문** | 슬래시만 동작 |
| git commit / push | 요청 시만 |

---

## 7. 체크리스트

- [ ] Phase: GREEN (TC-{id}) 첫 줄
- [ ] 대상 TC pytest PASSED
- [ ] `src/`만 변경
- [ ] incomplete 미반환
