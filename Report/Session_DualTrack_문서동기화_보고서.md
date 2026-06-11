# Dual-Track 적용 · 문서 동기화 · 아키텍처 Q&A

> **Phase:** REFACTOR (구조) + EXPORT  
> **일자:** 2026-06-11  
> **참조:** [FUNCTION_CONTRACT §4](../docs/FUNCTION_CONTRACT.md#4-테스트-스펙-성공-기준--계약) · [PRD §5 Test Loop](../docs/PRD.md#test-loop-테스트-루프) · MagicSquare_1004

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **주제** | Dual-Track TDD 구조 적용, SSOT 문서 드리프트 수정, 개념 Q&A |
| **Track B** | `src/entity/` ↔ `tests/entity/` (TC-1·2·3, F4) |
| **Track A** | `src/boundary/cli.py` ↔ `tests/boundary/` (U-CLI·U-REG) |
| **pytest** | **18 passed** |

---

## 2. 세션 맥락

| 순서 | 작업 | 상태 |
|------|------|------|
| 1 | GREEN 전체 TC + Golden 보강 (이전 세션) | 15→18 passed |
| 2 | MagicSquare_1004 참고 **Dual-Track** 적용 | 완료 |
| 3 | PRD·FUNCTION_CONTRACT·`.cursor`·README 드리프트 수정 | 완료 |
| 4 | Dual-Track / Spring 3-tier 개념 Q&A | 완료 |

---

## 3. 구조 변경 (Dual-Track)

```
src/
├── entity/          # Track B — F1~F5
│   ├── validation.py
│   ├── conversion.py
│   ├── formatting.py
│   ├── registration.py
│   └── config.py
└── boundary/        # Track A — CLI
    └── cli.py

tests/
├── entity/          # TC-1·2·3, test_config
├── boundary/        # U-CLI-01·02, U-REG-01
├── golden/
└── _approval.py

UnitConverter.py → boundary.cli.main()
```

**Track A 테스트**

| U-ID | 검증 |
|------|------|
| U-CLI-01 | `meter:2.5` → table golden matched |
| U-CLI-02 | 형식 오류 → fail |
| U-REG-01 | 빈 등록 → DEFAULT_REGISTRY 유지 |

---

## 4. 문서 동기화

| 문서 | 변경 |
|------|------|
| `docs/FUNCTION_CONTRACT.md` | Dual-Track 매핑·모듈 경로·U-* TC |
| `docs/PRD.md` | Dual-Track TDD·Skill→layer 표 |
| `README.md` | 구조·Activities Track 경로 |
| `.cursorrules` | entity/boundary 경로 |
| `.cursor/commands/*` | pytest·src 경로 |
| `.cursor/skills/*` | TC·모듈 매핑 |
| `Report/TDD_GOLDEN_*`, `TDD_GREEN_GOLDEN_*` | 경로 갱신 |
| 아카이브 Report/Prompt (RED 세션) | «Dual-Track 적용 전» 안내 추가 |

---

## 5. pytest

```bash
python -m pytest tests/ -v
python -m pytest tests/entity/ -v    # Track B
python -m pytest tests/boundary/ -v  # Track A
```

```
18 passed in 0.08s
```

---

## 6. Q&A 요약 (세션)

### Dual-Track TDD는 표준 개념인가?

- 업계 공식 용어로 고정된 **「Dual Track TDD」**는 거의 없음.
- 본 과정은 **ECB/레이어 분리 + TDD**를 실습하기 쉽게 이름 붙인 **수업용 프레이밍** (MagicSquare README·Report 06).
- 유사 개념: inside-out TDD, Hexagonal adapters, ECB Entity vs Boundary.
- **주의:** 제품 개발의 «Dual-track agile»(Discovery vs Delivery)과는 **다른 말**.

### Spring Controller–Service–Repository 매핑

| Spring | Dual-Track (실습) | UnitConverter |
|--------|-------------------|---------------|
| Controller | Track A · boundary | `boundary/cli.py` |
| Service | Track B · entity (Logic) | `entity/*.py` |
| Repository | 인프라 어댑터 (ECB 밖) | `load_config`(파일) 정도 |

---

## 7. 미완료 · 다음

| 항목 | 상태 |
|------|------|
| REFACTOR (`/refactor-smell` → safe) | 대기 |
| json/csv 출력 TC·구현 | 미착수 |
| CLI 수동 검증 | 대기 |

---

## 8. Mom Test 연결

| 증거 | 층 | 검증 |
|------|-----|------|
| 김민수 재확인 2번 | Track B TC-1 + Golden | entity |
| 박지영 오타 차단 | Track B TC-2 | entity |
| 현장 CLI 사용 | Track A U-* | boundary 파이프라인 |
