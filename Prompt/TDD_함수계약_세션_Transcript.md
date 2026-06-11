# TDD · 함수 계약 세션 Transcript

> **Export 일자:** 2025-06-11  
> **세션 ID:** [cc82dc9e-9918-4a9b-bfb5-b0f591cc516c](cc82dc9e-9918-4a9b-bfb5-b0f591cc516c)  
> **프로젝트:** UnitConverter_28  
> **아카이브:** Dual-Track 적용 전 경로. 현재 SSOT: `docs/FUNCTION_CONTRACT.md` §4

---

## Turn 1 — 함수 계약 리뷰 (Ask 모드)

**[사용자]**  
함수 계약을 만들어야 해. '무엇을 입력하면 무엇이 나오는가'를 먼저 정의하고 싶어. `docs/PRD.md`의 R-G-I-O와 성공 기준 3개가 함수 계약과 일치하는지 리뷰만 해. 빠지거나 어긋난 항목만 표로. 파일 수정 금지.

**[에이전트]**  
F1~F5 함수 계약(입력→출력) 정의 후, PRD R-G-I-O·성공 기준 대비 **불일치·누락 12건** 표로 보고.  
핵심 갭: 음수 Input 누락, 출력 정밀도, CLI 채널 모호, 회귀 불변식, `UnitConverter.py` 음수 미검증.

---

## Turn 2 — PRD·계약 문서화

**[사용자]**  
진행

**[에이전트]**  
- `docs/FUNCTION_CONTRACT.md` 신규 (F1~F5, TC-1/2/3, CLI)  
- `docs/PRD.md` R-G-I-O·성공 기준·Command 보완  
- `README.md` 함수 계약 링크 추가  
- 이전 12건 불일치 처리 요약

---

## Turn 3 — pytest Harness 골격

**[사용자]**  
최소 Harness만 만들어줘. 본문은 비워. (`pyproject.toml`, `src/`, `tests/`)

**[에이전트]**  
- `pyproject.toml` — pytest만  
- `src/*.py` — 시그니처만 (`validate_input`, `convert_length`, …)  
- `tests/test_*.py` — import 줄만  
- `format_output` 시그니처를 F5 계약에 맞게 수정

---

## Turn 4 — `.cursorrules`

**[사용자]**  
루트에 `.cursorrules` 초안 40~60줄. 도메인 UnitConvers, grid API, TDD, AI 규칙.

**[에이전트]**  
`.cursorrules` 42줄 생성 (도메인·함수 계약·TDD·AI·금지).

---

## Turn 5 — `.cursorrules` 갭 리뷰

**[사용자]**  
`.cursorrules` 빠진 규칙 표로만. 체크: 10선, 마법상수 SSOT, incomplete, RED 금지.

**[에이전트]**  
4항목별 **빠진 규칙 16건** 표 (10선 블록 없음, SSOT 미명시, incomplete TC 규칙 부족, RED 경로 미열거 등).

---

## Turn 6 — `/tdd-red` 커맨드

**[사용자]**  
`.cursor/commands/tdd-red.md` 생성. Phase·AAA·pytest 예시·보고·금지.

**[에이전트]**  
`tdd-red.md` 137줄. RED 전용 커맨드 (TC 1건, `tests/`만).

---

## Turn 7 — RED 실행 (TC-2a)

**[사용자]**  
`/tdd-red`

**[에이전트]**  
```
Phase: RED (TC-2a)
```

- `tests/test_validation.py`에 `test_tc_2a_missing_colon_rejected` 추가  
- pytest 실행:

```
FAILED — TypeError: validate_input() missing 1 required positional argument: 'registry'
```

- RED 성공 판정, GREEN 지시 대기

---

## Turn 8 — 보고서·Transcript Export

**[사용자]**  
Report 폴더에 보고서 생성하고, Prompt 폴더에 Transcript도 Export 해줘

**[에이전트]**  
- `Report/TDD_RED_TC-2a_보고서.md`  
- `Prompt/TDD_함수계약_세션_Transcript.md` (본 문서)

---

## 세션 산출물 목록

| 경로 | 유형 |
|------|------|
| `docs/FUNCTION_CONTRACT.md` | 함수 계약·TC 스펙 |
| `docs/PRD.md` | R-G-I-O 보완 |
| `pyproject.toml` | pytest Harness |
| `src/*.py` | 시그니처 스켈레톤 |
| `tests/test_*.py` | TC-2a RED 포함 |
| `.cursorrules` | AI·TDD 규칙 |
| `.cursor/commands/tdd-red.md` | RED 커맨드 |
| `Report/TDD_RED_TC-2a_보고서.md` | RED 보고서 |
| `Prompt/TDD_함수계약_세션_Transcript.md` | 세션 Transcript |

---

## 미완료 · 다음 액션

| 항목 | 상태 |
|------|------|
| GREEN (TC-2a) | 대기 |
| TC-2b ~ 2d RED | 대기 |
| TC-1, TC-3 | 대기 |
| `.cursorrules` 10선·SSOT 보완 | 미착수 |
