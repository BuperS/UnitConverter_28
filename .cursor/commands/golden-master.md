# Golden Master — 기준 출력 고정

> **슬래시:** `/golden-master` (인자·질문 없이 즉시 실행)  
> **범위:** `tests/`에 **기준값 assert** 추가 또는 문서화. `src/`는 GREEN이 이미 통과한 상태에서만 읽기.  
> **SSOT:** `docs/FUNCTION_CONTRACT.md` §4 · `docs/PRD.md` 성공 기준 #1 · README 예시

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: GOLDEN (TC-{id})
```

---

## 2. 자동 추론 (추가 입력·질문 금지)

1. TC-1 계열(TC-1a·1b·1c·1d) 중 **pytest PASSED인 것**이 있으면 → 그 TC에 Golden Master 보강.
2. 없으면 → **TC-1a**를 대상으로 계획만 출력 (RED/GREEN 선행 필요 시 명시).
3. Golden Master는 **변환 비율·표시 형식** 고정용 — TC-2(검증)·TC-3(회귀)에는 적용하지 않는다.

---

## 3. Golden Master 규칙 (SSOT)

| 구분 | 값 | 출처 |
|------|-----|------|
| 내부 비율 | `1m → 3.28084ft`, `1m → 1.09361yd` | PRD 도메인 Rule |
| 허용 오차 | `1e-5` | FUNCTION_CONTRACT TC-1a |
| table 표시 | 소수 **1자리** — `8.2 feet`, `2.7 yard` | README · TC-1d |
| 환산 경로 | feet↔yard **meter 경유** | PRD |

**Golden assert 예 (TC-1a):**

```python
# Assert — Golden Master (내부값)
assert result["status"] == "pass"
conv = result["conversions"]
assert conv["feet"] == pytest.approx(3.28084, abs=1e-5)
assert conv["yard"] == pytest.approx(1.09361, abs=1e-5)
```

**Golden assert 예 (TC-1d — table):**

```python
assert "8.2 feet" in result["output"]
assert "2.7 yard" in result["output"]
```

---

## 4. 작업 모드

| 상태 | 행동 |
|------|------|
| TC-1a GREEN **미완** | 채팅에 Golden assert **스니펫만** 출력. `tests/` 수정 금지. |
| TC-1a GREEN **완료** | `tests/entity/test_conversion.py`에 Golden assert **추가** (기존 assert 유지·강화). |
| 이미 Golden assert 존재 | "완료" 보고, 수정 없음. |

---

## 5. pytest 실행 (TC 존재 시)

```bash
python -m pytest tests/entity/test_conversion.py -v -k "tc_1"
```

---

## 6. 보고 형식

```markdown
Phase: GOLDEN (TC-1a)

## Golden 기준
| 키 | 기준값 |
|----|--------|
| feet | 3.28084 ±1e-5 |
| yard | 1.09361 ±1e-5 |

## 변경
- 파일: tests/entity/test_conversion.py (또는 없음 — 스니펫만)

## 실행
python -m pytest tests/entity/test_conversion.py -v -k tc_1a

## 결과
PASSED / 선행 GREEN 필요

## Mom Test
김민수 "재확인 2번" → Golden Master로 비율 1회 확정
```

---

## 7. 금지

| 금지 | 이유 |
|------|------|
| Golden 값 **임의 변경**·완화 | SSOT 고정 |
| TC-2·TC-3에 Golden table 강제 | 범위 밖 |
| `src/` 대량 리팩터 | `refactor-safe` |
| 사용자 **질문** | 슬래시만 동작 |

---

## 8. 체크리스트

- [ ] Phase: GOLDEN 첫 줄
- [ ] SSOT 수치 인용
- [ ] TC-1 계열만 대상
- [ ] assert 완화 없음
