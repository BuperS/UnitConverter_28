---
name: unit-converter-tdd
description: >-
  UnitConverter_28 ARRR TDD 실습. RED→GREEN→REFACTOR 사이클, 함수 계약 grid→status,
  TC-1/2/3 매핑. /red-test-plan, /red-skeleton, /green-minimal, /golden-master,
  /refactor-smell, /refactor-safe, /tdd-red, /export-session 사용 시 적용.
---

# UnitConverter TDD — ARRR 실습 Skill

## ARRR 사이클

| 단계 | 커맨드 | Phase | 수정 범위 |
|------|--------|-------|-----------|
| **A**rrange | `/red-test-plan` | PLAN (RED) | 읽기만 |
| **A**rrange | `/red-skeleton` | RED-SKELETON | `tests/` |
| **R**ed | `/tdd-red` | RED | `tests/` |
| **G**reen | `/green-minimal` | GREEN | `src/` |
| **G**olden | `/golden-master` | GOLDEN | `tests/` (TC-1) |
| **R**efactor | `/refactor-smell` | REFACTOR-SMELL | 읽기만 |
| **R**efactor | `/refactor-safe` | REFACTOR (safe) | `src/` |
| **R**eport | `/export-session` | EXPORT | `Report/`·`Prompt/` |

**규칙:** 슬래시 커맨드는 **인자·질문 없이** 즉시 실행. SSOT: `.cursorrules`, `docs/PRD.md`, `docs/FUNCTION_CONTRACT.md`.

## 함수 계약 (필수)

```
grid → { "status": "pass"|"fail"|"incomplete", "failed_lines": [...], ... }
```

- **RED:** `tests/`만, assert는 GREEN 최종 기준, FAILED 확인.
- **GREEN:** `src/`만, 최소 구현, 대상 TC PASSED.
- **REFACTOR:** 동작·assert 불변, `pytest tests/` 전체 PASSED.

## TC 로드맵 (자동 추론 순서)

```
TC-2a → 2b → 2c → 2d → TC-1a → 1b → 1c → 1d → TC-3a → 3b → 3c
```

| TC | 파일 (Track B) | 성공 기준 |
|----|----------------|-----------|
| TC-1* | `tests/entity/test_conversion.py` | #1 비율 |
| TC-2* | `tests/entity/test_validation.py` | #2 검증 |
| TC-3* | `tests/entity/test_regression.py` | #3 OCP |
| U-* | `tests/boundary/test_u_*.py` | CLI 오케스트레이션 |

## Dual-Track

| Track | Layer | 구현 | 테스트 |
|-------|-------|------|--------|
| **B — Logic** | entity | `src/entity/` | `tests/entity/` |
| **A — CLI** | boundary | `src/boundary/cli.py` | `tests/boundary/` |

## 모듈 매핑 (Track B — entity)

| 모듈 | 함수 |
|------|------|
| `src/entity/validation.py` | `validate_input` |
| `src/entity/conversion.py` | `convert_length` |
| `src/entity/registration.py` | `register_unit` |
| `src/entity/config.py` | `load_config` |
| `src/entity/formatting.py` | `format_output` |
| `src/boundary/cli.py` | `run_conversion`, `build_registry`, `main` |

## 응답 규칙

- **한국어**
- TDD Phase **첫 줄 선언**
- assert 완화·skip·xfail **금지**
- git commit은 사용자 요청 시만

## 실습 흐름 (권장)

```
/red-test-plan → /red-skeleton → /green-minimal → /golden-master (TC-1 시)
→ /refactor-smell → /refactor-safe → /export-session
```

TC-2 완료 전까지 Golden Master는 스니펫만. Mom Test pain은 TC로 대체 — 수동 검증 금지.
