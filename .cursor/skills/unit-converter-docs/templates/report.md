# {제목} — {TC 또는 주제}

> **Phase:** {RED|GREEN|REFACTOR|PLAN|EXPORT|…}  
> **일자:** {YYYY-MM-DD}  
> **참조:** [FUNCTION_CONTRACT](../../docs/FUNCTION_CONTRACT.md) · [PRD](../../docs/PRD.md) · {커맨드}

---

## 1. 개요

| 항목 | 내용 |
|------|------|
| **TC ID** | {TC-2a} |
| **성공 기준** | #{1|2|3} |
| **대상** | {함수·모듈} |
| **입력 (grid)** | `{...}` |
| **기대 결과** | {status / failed_lines / conversions} |

---

## 2. 세션 맥락

| 순서 | 산출물 | 상태 |
|------|--------|------|
| 1 | … | 완료 / 진행 / 대기 |

---

## 3. 변경 사항

**수정 파일:** `{경로}`

```{언어}
{핵심 스니펫}
```

---

## 4. pytest / 실행 결과

```bash
python -m pytest {대상} -v
```

```
{FAILED|PASSED|출력 요약}
```

---

## 5. 계약 체크

- [ ] grid → `{status, failed_lines}`
- [ ] Phase 규칙 준수
- [ ] assert 완화·skip·xfail 없음

---

## 6. 발견 이슈

| # | 이슈 | 다음 조치 |
|---|------|-----------|

---

## 7. 다음 단계

| Phase | 커맨드 |
|-------|--------|
| … | `/…` |

---

## 8. Mom Test 연결

| 증거 | TC 대응 |
|------|---------|
| … | … |
