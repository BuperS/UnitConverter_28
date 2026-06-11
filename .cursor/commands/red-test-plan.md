# RED Test Plan — 다음 TC 선정

> **슬래시:** `/red-test-plan` (인자·질문 없이 즉시 실행)  
> **범위:** 계획 **출력만**. `tests/`·`src/`·`docs/` 수정 금지.  
> **SSOT:** `.cursorrules` · `docs/PRD.md` · `docs/FUNCTION_CONTRACT.md` §4

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: PLAN (RED)
```

---

## 2. 자동 추론 (추가 입력·질문 금지)

사용자에게 TC를 묻지 않는다. 아래 순서로 **다음 RED 1건**을 스스로 정한다.

1. `tests/entity/test_validation.py`, `test_conversion.py`, `test_regression.py`를 읽어 `test_tc_*` 존재 여부 확인.
2. `docs/FUNCTION_CONTRACT.md` §4 TC 목록과 대조 — **아직 테스트 함수가 없는 첫 TC** 선택.
3. 동률 시 우선순위: **TC-2a→2b→2c→2d → TC-1a→1b→1c→1d → TC-3a→3b→3c**.
4. 모든 TC에 테스트가 있으면: **가장 최근 RED의 GREEN 미완료 TC** 또는 `TC-2b`(기본)를 GREEN 대기로 표기.

---

## 3. 출력 형식 (채팅에만 — 파일 생성 없음)

```markdown
Phase: PLAN (RED)

## 다음 RED
| 항목 | 값 |
|------|-----|
| **TC ID** | TC-2b |
| **성공 기준** | #2 |
| **대상 함수** | validate_input |
| **테스트 파일** | tests/entity/test_validation.py |
| **grid (Arrange)** | `{"raw": "meter:abc", "registry": DEFAULT_REGISTRY}` |
| **Assert 목표** | `status: fail`, `failed_lines`에 숫자 오류 |

## FUNCTION_CONTRACT 발췌
| ID | 입력 | assert |
|----|------|--------|
| … | … | … |

## 선행 상태
| TC | 테스트 존재 | 최근 pytest |
|----|-------------|-------------|
| TC-2a | ✓ | FAILED (예상) |
| TC-2b | ✗ | — |

## AAA 스케치
- **Arrange:** DEFAULT_REGISTRY + grid
- **Act:** `validate_input(grid)`
- **Assert:** status, failed_lines, 메시지 키워드

## 다음 커맨드
`/red-skeleton` → `/tdd-red`와 동일 RED 실행 시 tests/ 작성
```

---

## 4. TC ↔ 파일 · 함수 매핑 (고정)

| TC | 파일 (Track B) | 함수 |
|----|----------------|------|
| TC-1* | `tests/entity/test_conversion.py` | `convert_length`, `format_output` |
| TC-2* | `tests/entity/test_validation.py` | `validate_input` |
| TC-3* | `tests/entity/test_regression.py` | `register_unit`, `convert_length` |
| U-* | `tests/boundary/test_u_*.py` | `boundary/cli` (Track A) |

---

## 5. 금지

| 금지 | 이유 |
|------|------|
| 사용자에게 TC·파일 **질문** | 슬래시만으로 동작 |
| `tests/`·`src/` 수정 | PLAN은 읽기 전용 |
| pytest 실행 | `red-skeleton`·`tdd-red` 담당 |
| git commit / push | `.cursorrules` |

---

## 6. 체크리스트

- [ ] Phase: PLAN (RED) 첫 줄
- [ ] FUNCTION_CONTRACT §4 인용 포함
- [ ] 다음 TC 1건만 선정
- [ ] AAA 스케치·다음 커맨드 안내
