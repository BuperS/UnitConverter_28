# Refactor Safe — 안전 리팩터

> **슬래시:** `/refactor-safe` (인자·질문 없이 즉시 실행)  
> **범위:** `src/`만 수정. **동작·assert 불변**. `tests/` 수정 금지.  
> **SSOT:** `.cursorrules` · `refactor-smell` P1 항목 · GREEN 통과 전제

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: REFACTOR (safe)
```

---

## 2. 자동 추론 (추가 입력·질문 금지)

1. `refactor-smell`과 동일 기준으로 `src/`를 읽고 **P1 냄새 1건**만 선택.
2. P1이 없으면: **마법 상수 → `src/constants.py` 또는 registry 기본값 추출**을 기본 P1으로 수행 (이미 분리돼 있으면 "리팩터 불필요" 보고).
3. **선행 조건:** 대상 모듈 관련 `tests/`에 assert가 있으면 GREEN 통과 후에만 수정. 미통과 시 리팩터 **중단**하고 `/green-minimal` 안내.
4. 한 번에 **냄새 1건·파일 1~2개**만.

---

## 3. Safe Refactor 규칙

| 규칙 | 내용 |
|------|------|
| **불변** | public grid→dict 계약, 오류 메시지 문구, 수치 결과 |
| **허용** | 함수 추출, 상수 이동, 이름 정리, dead code 제거 |
| **금지** | assert 맞추기, 테스트 수정, 기능 추가, TC-3 전용 로직 선행 |
| **검증** | 리팩터 전후 `python -m pytest tests/ -v` **전부 PASSED** |

**상수 추출 예 (SSOT):**

```python
# src/constants.py
METER_TO_FEET = 3.28084
METER_TO_YARD = 1.09361
TOLERANCE = 1e-5
DISPLAY_DECIMALS = 1
```

---

## 4. pytest 실행 (필수)

```bash
python -m pytest tests/ -v
```

**REFACTOR 완료:** 전체 PASSED. 1건이라도 FAILED면 **즉시 revert** 또는 최소 수정으로 복구.

---

## 5. 보고 형식

```markdown
Phase: REFACTOR (safe)

## 대상 냄새
P1: 마법 상수 산재 → constants.py 추출

## 변경
- 추가: src/constants.py
- 수정: src/entity/conversion.py (import만)

## 실행
python -m pytest tests/ -v

## 결과
{N passed} — 전체 PASSED

## 계약 체크
- [x] tests/ 미수정
- [x] grid→dict 불변
- [x] 냄새 1건만

## 다음
`/refactor-smell` 재실행 또는 `/red-test-plan`
```

---

## 6. 금지

| 금지 | 이유 |
|------|------|
| `tests/` 수정 | REFACTOR 불변 |
| 냄새 **여러 건** 동시 | 1건씩 |
| pytest FAILED 상태에서 계속 | revert |
| 사용자 **질문** | 슬래시만 동작 |
| git commit / push | 요청 시만 |

---

## 7. 체크리스트

- [ ] Phase: REFACTOR (safe) 첫 줄
- [ ] P1 냄새 1건
- [ ] pytest 전체 PASSED
- [ ] tests/ 미변경
