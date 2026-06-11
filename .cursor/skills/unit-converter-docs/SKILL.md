---
name: unit-converter-docs
description: >-
  UnitConverter_28 실습 문서화. Report·Transcript·체크리스트 생성, /export-session 연동.
  Mom Test·PRD·FUNCTION_CONTRACT 링크. 세션 Export·회고·발표 준비 시 적용.
---

# UnitConverter Docs Skill

## SSOT

| 문서 | 역할 |
|------|------|
| `docs/PRD.md` | Why·R-G-I-O·성공 기준 |
| `docs/FUNCTION_CONTRACT.md` | What·TC assert |
| `.cursorrules` | TDD·API·AI 규칙 |
| `.cursor/commands/export-session.md` | Export 절차 |

## 템플릿 (3종)

| 템플릿 | 경로 | 용도 |
|--------|------|------|
| Report | `templates/report.md` | `Report/*_보고서.md` |
| Transcript | `templates/transcript.md` | `Prompt/*_Transcript.md` |
| Checklist | `templates/checklist.md` | 실습 자기점검·발표 |

`/export-session` 실행 시 위 템플릿을 채워 **정확히 2개 파일** 생성:

- `Report/{유형}_{주제}_보고서.md`
- `Prompt/{유형}_{주제}_Transcript.md`

동일 주제 존재 시 `_YYYY-MM-DD` suffix.

## 파일명 규칙

```
Report/TDD_RED_TC-2a_보고서.md
Report/TDD_GREEN_TC-2a_보고서.md
Prompt/TDD_ARRR_세션_Transcript.md
Prompt/TDD_ARRR_체크리스트.md   ← 수동 복사 시
```

## Report 필수 섹션

1. 개요 (TC·성공 기준·grid)
2. 세션 맥락
3. 변경 사항
4. pytest 결과
5. 계약 체크
6. 발견 이슈
7. 다음 단계 (+ 커맨드)
8. Mom Test 연결

## Transcript 규칙

- Turn 단위 `[사용자]` / `[에이전트]`
- ARRR Phase 이력 표 포함
- 도구 로그·비밀값 제외

## Checklist 사용

- 실습 시작: `templates/checklist.md`를 `Prompt/`에 복사해 TC 진행판 갱신
- 세션 종료: RP1~RP3 완료 후 발표

## 응답 규칙

- **한국어**
- Export 시 `Phase: EXPORT` 첫 줄
- Report·Transcript **외 파일 수정 금지** (export-session과 동일)
- git commit 사용자 요청 시만

## Mom Test 매핑 (고정)

| 증거 | 성공 기준 | TC |
|------|-----------|-----|
| 김민수 재확인 2번 | #1 비율 | TC-1 |
| 박지영 오타→재환산 | #2 검증 | TC-2 |
| 이준호 팀장 재확인 | #3 회귀 | TC-3 |

## 연동 커맨드

```
/export-session
/red-test-plan   → PLAN 섹션
/tdd-red           → RED Report
/green-minimal     → GREEN Report
/refactor-safe     → REFACTOR Report
```
