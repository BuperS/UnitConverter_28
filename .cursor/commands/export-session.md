# Export Session — Report + Transcript

> **범위:** 현재 Cursor 채팅 세션을 `Report/`·`Prompt/`에 Markdown으로보낸다.  
> **참조:** `.cursorrules` · 기존 [`Report/`](../Report/) · [`Prompt/`](../Prompt/) 형식

---

## 1. Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: EXPORT
```

---

## 2. 입력 (선택)

사용자가 인자를 주면 반영한다. 없으면 **현재 세션·최근 TDD 작업**에서 추론.

| 인자 예 | 용도 |
|---------|------|
| `TC-2a` | 보고서 제목·파일명에 TC ID |
| `RED` / `GREEN` / `REFACTOR` | Phase 태그 |
| `TDD` / `MomTest` | 세션 유형 |

예: `/export-session TC-2a RED`

---

## 3. 생성할 파일 (정확히 2개)

| # | 경로 | 역할 |
|---|------|------|
| 1 | `Report/{유형}_{주제}_보고서.md` | 구조화된 **결과 보고서** |
| 2 | `Prompt/{유형}_{주제}_Transcript.md` | Turn 단위 **대화 기록** |

**파일명 규칙**

- 유형: `TDD`, `MomTest`, `Session` 등 (세션 성격)
- 주제: `RED_TC-2a`, `함수계약`, `GREEN_TC-1a` 등 (영문·한글·하이픈 허용)
- 예: `Report/TDD_RED_TC-2a_보고서.md`, `Prompt/TDD_함수계약_세션_Transcript.md`
- **동일 주제 파일이 있으면** 날짜 suffix 추가: `_2025-06-11`

**이 커맨드에서 만들지 않는 것:** `src/`, `tests/`, `docs/` 수정, git commit

---

## 4. Report 보고서 템플릿

```markdown
# {제목} — {TC 또는 주제}

> **Phase:** {RED|GREEN|REFACTOR|EXPORT|…}
> **일자:** {YYYY-MM-DD}
> **참조:** [FUNCTION_CONTRACT](…) · [PRD](…) · 관련 커맨드

---

## 1. 개요
| 항목 | 내용 |
|------|------|
| **TC ID** | … |
| **성공 기준** | #1 / #2 / #3 |
| **대상** | 함수·모듈 |
| **입력 (grid)** | … |
| **기대 결과** | status / failed_lines / 변환값 |

## 2. 세션 맥락
선행 산출물 표 (문서·Harness·커맨드·이전 Phase)

## 3. 변경 사항
수정 파일·추가 테스트·핵심 코드 스니펫

## 4. pytest / 실행 결과
명령 + 출력 (FAILED/PASSED)

## 5. 계약 체크
- [ ] grid → {status, failed_lines}
- [ ] Phase 규칙 준수
- [ ] …

## 6. 발견 이슈
| # | 이슈 | 다음 조치 |

## 7. 다음 단계
GREEN / 다음 RED / REFACTOR

## 8. Mom Test 연결 (해당 시)
증거 ↔ TC 매핑
```

TDD가 아닌 세션이면 §1·§4를 해당 작업(문서화·리뷰·Harness)에 맞게 치환한다.

---

## 5. Transcript 템플릿

```markdown
# {세션 제목} Transcript

> **Export 일자:** {YYYY-MM-DD}
> **세션 ID:** {agent-transcript uuid — 있으면 링크}
> **프로젝트:** UnitConverter_28

---

## Turn N — {주제}

**[사용자]**
{요청 요약 또는 핵심 인용}

**[에이전트]**
{응답·산출물·결정 요약}

(세션의 모든 Turn을 시간순으로 반복)

---

## 세션 산출물 목록
| 경로 | 유형 |

## 미완료 · 다음 액션
| 항목 | 상태 |
```

- 도구 호출·장문 로그는 생략하고 **의사결정·파일·pytest 결과**만 남긴다.
- `[REDACTED]`·시스템 리마인더는 포함하지 않는다.

---

## 6. 실행 절차

1. 현재 채팅 히스토리를 Turn 순으로 정리한다.
2. 최근 Phase(TDD)·TC·pytest 결과를 Report에 반영한다.
3. `Report/…_보고서.md` 작성.
4. `Prompt/…_Transcript.md` 작성.
5. 아래 **보고 형식**으로 사용자에게 경로만 알린다.

---

## 7. 보고 형식

```markdown
Phase: EXPORT

## 생성 파일
- Report/{파일명}
- Prompt/{파일명}

## 요약
- 세션: {한 줄}
- 최근 Phase: {RED TC-2a 등}
- pytest: {FAILED|PASSED|해당 없음}

## 다음
세션 계속 시 동일 Transcript 파일에 append하지 말고, 새 export 시 날짜 suffix 사용.
```

---

## 8. 금지

| 금지 | 이유 |
|------|------|
| Report·Transcript **외 파일** 수정 | export 전용 |
| 대화 내용 **축약·왜곡** (없던 TC·PASSED 기록) | 기록 무결성 |
| git commit / push | 사용자 요청 시만 (`.cursorrules`) |
| Transcript에 API 키·비밀값 | 보안 |

---

## 9. 체크리스트

- [ ] Phase: EXPORT 첫 줄
- [ ] Report 1개 + Transcript 1개 생성
- [ ] 파일명 규칙 준수
- [ ] pytest 결과·TC ID·변경 파일 경로 포함
- [ ] Mom Test / PRD / FUNCTION_CONTRACT 링크 (해당 시)
