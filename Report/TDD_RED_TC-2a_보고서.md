# TDD RED 보고서 — TC-2a

> **아카이브:** Dual-Track 적용 **전** 경로 기록. 현재: `tests/entity/test_validation.py`, `src/entity/validation.py`  
> **Phase:** RED (TC-2a)  
> **일자:** 2025-06-11  
> **참조:** [FUNCTION_CONTRACT §4 TC-2](../docs/FUNCTION_CONTRACT.md#tc-2--입력-검증-성공-기준-2) · [tdd-red 커맨드](../.cursor/commands/tdd-red.md)

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **TC ID** | TC-2a |
| **성공 기준** | #2 입력 검증 — 잘못된 형식 거부 |
| **대상 함수** | F1 `validate_input` (`src/validation.py`) |
| **입력 (grid)** | `{"raw": "meter", "registry": DEFAULT_REGISTRY}` |
| **기대 결과** | `status: fail`, `failed_lines`에 `Invalid format` 포함 |

---

## 2. 세션 맥락 (선행 작업)

| 순서 | 산출물 | 상태 |
|------|--------|------|
| 1 | PRD ↔ 함수 계약 리뷰 (불일치 12건) | 완료 |
| 2 | `docs/FUNCTION_CONTRACT.md` · PRD 보완 | 완료 |
| 3 | pytest Harness (`src/`, `tests/`, `pyproject.toml`) | 완료 |
| 4 | `.cursorrules` · `.cursor/commands/tdd-red.md` | 완료 |
| 5 | **TC-2a RED** | **본 보고서** |

---

## 3. RED 변경 사항

**수정 파일:** `tests/test_validation.py` (only)

**추가 테스트:** `test_tc_2a_missing_colon_rejected`

```python
# Arrange — grid 조립
grid = {"raw": "meter", "registry": DEFAULT_REGISTRY}

# Act
result = validate_input(grid)

# Assert
assert result["status"] == "fail"
assert result["failed_lines"]
assert any("Invalid format" in line for line in result["failed_lines"])
```

---

## 4. pytest 실행 결과

```bash
python -m pytest tests/test_validation.py::test_tc_2a_missing_colon_rejected -v
```

```
FAILED — TypeError: validate_input() missing 1 required positional argument: 'registry'
```

| 판정 | RED **성공** |
|------|-------------|
| 이유 | 테스트가 FAILED. 스켈레톤 시그니처 `(raw, registry)` ↔ grid 계약 불일치 |

---

## 5. 계약 체크

- [x] `tests/` 만 수정 (`src/` 미변경)
- [x] assert 완화·skip·xfail 없음
- [x] AAA 구조 (Arrange / Act / Assert)
- [x] FUNCTION_CONTRACT TC-2a와 테스트명 일치
- [ ] GREEN 미진행 — 사용자 지시 대기

---

## 6. 발견 이슈

| # | 이슈 | GREEN 시 조치 |
|---|------|---------------|
| 1 | `validate_input` 시그니처가 grid 계약과 불일치 | `grid: dict` 단일 인자 + `{status, failed_lines}` 반환으로 변경 |
| 2 | 스켈레톤 `pass` → `None` 반환 가능성 | `:` 없으면 `status: fail` + 형식 오류 메시지 |

---

## 7. 다음 단계

| Phase | 작업 |
|-------|------|
| **GREEN** | `src/validation.py` — grid 입력, `:` 없을 때 `fail` + `Invalid format...` |
| **RED** | TC-2b → TC-2c → TC-2d 순차 추가 |
| **REFACTOR** | GREEN·TC-2 전체 통과 후 |

---

## 8. Mom Test 연결

| Mom Test 증거 | TC-2a 대응 |
|---------------|------------|
| 박지영 "오타 → 재환산" | `meter`(`:` 없음) **진입 차단** — 형식 오류를 TC로 고정 |
