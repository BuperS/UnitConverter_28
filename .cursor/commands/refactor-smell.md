# Refactor Smell — 코드 냄새 진단

> **슬래시:** `/refactor-smell` (인자·질문 없이 즉시 실행)  
> **범위:** `src/`·`tests/` **읽기만**. 수정·pytest 실행·commit 금지.  
> **SSOT:** `.cursorrules` (SRP·OCP) · `docs/PRD.md` · `docs/FUNCTION_CONTRACT.md` §5

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: REFACTOR-SMELL
```

---

## 2. 자동 추론 (추가 입력·질문 금지)

1. `src/*.py` 전체를 읽는다.
2. `tests/` 통과 여부는 **가정하지 않는다** — 냄새는 구조 기준으로만 나열.
3. 우선 검사 모듈 (`src/entity/`): `validation.py` → `conversion.py` → `registration.py` → `config.py` → `formatting.py` · Track A: `boundary/cli.py`.
4. `UnitConverter.py`가 `src/` 밖에 로직을 중복하면 **별도 냄새**로 표기.

---

## 3. 진단 체크리스트 (SRP·OCP)

| # | 냄새 | 징후 | UnitConvers 기대 |
|---|------|------|------------------|
| 1 | **God function** | 한 함수에 검증+변환+포맷 | 모듈 분리 |
| 2 | **마법 상수 산재** | `3.28084`가 여러 파일 | registry·SSOT 1곳 |
| 3 | **시그니처 불일치** | `(raw, registry)` vs `grid` | grid 계약 통일 |
| 4 | **OCP 위반** | 단위 추가 시 if/elif 연쇄 수정 | registry + register_unit |
| 5 | **중복 환산** | feet↔yard 직접 비율 | meter 경유만 |
| 6 | **incomplete 잔존** | GREEN 후 `pass`·`None` | status dict |
| 7 | **CLI 혼입** | `input()`/`print()`가 src 핵심에 | `UnitConverter.py`만 |
| 8 | **테스트 결합** | src가 pytest 전용 분기 | 제거 대상 |

---

## 4. 출력 형식 (표만 — 수정 없음)

```markdown
Phase: REFACTOR-SMELL

## 요약
- 검사 파일: N개
- 냄새: {높음|M중|낮음} {건수}

## 냄새 목록
| 우선순위 | 파일 | 냄새 | 근거 (줄·패턴) | REFACTOR 제안 |
|----------|------|------|----------------|---------------|
| P1 | src/entity/validation.py | 시그니처 불일치 | … | grid 단일 인자 |

## OCP·SRP 점수 (주관)
| 원칙 | 현재 | 목표 |
|------|------|------|
| SRP | ⚠️ | Validate/Convert/Format 분리 |
| OCP | ⚠️ | registry 확장 |

## 다음
`/refactor-safe` — P1부터 1건만
```

---

## 5. 금지

| 금지 | 이유 |
|------|------|
| 코드·테스트 **수정** | smell은 진단만 |
| pytest 실행 | safe에서 수행 |
| 사용자 **질문** | 슬래시만 동작 |
| 냄새 없이 **칭찬만** | 구체적 근거 필수 |

---

## 6. 체크리스트

- [ ] Phase: REFACTOR-SMELL 첫 줄
- [ ] src 전 모듈 검사
- [ ] 표 형식 출력
- [ ] `/refactor-safe` 연결
