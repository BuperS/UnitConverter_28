# PRD — UnitConverter_28

## Mom Test 결과

- **페르소나:** 박지영(41, 부동산 중개보조·㎡↔평), 김민수(34, IT 기획·inch↔cm), 이준호(28, 제조 품질·inch↔mm) — 3명 공통: **익숙한 단위 ≠ 표기 단위**, 현장에서 **검색·수동 계산·재확인** 반복
- **진짜 문제 (한 문장):** 익숙하지 않은 단위로 표기된 값을 **현장에서 바로 확신하고 판단·설명하지 못해**, 검색·수동 계산·재확인 루프에 시간을 쓰고 **실수·지연·포기**가 발생한다.
- **Mom Test 증거 3줄:**
  1. "스마트폰 켜서 네이버 접속, 제곱미터 - 평 간 단위 환산 검색, 제곱미터 값 입력 후 평 단위 확인" (박지영)
  2. "27 inch to cm 검색 → 68.58cm … **재확인 2번**" (김민수·가상)
  3. "계산기 0.5×25.4 → 캘리퍼 12.6mm → **팀장 전화**" (이준호·가상)

> 상세 인터뷰: [`Report/`](../Report/)

---

## 1. 주제 (한 문장)

**길이 값이 meter/feet/yard 등 서로 다른 단위로 표기될 때, 사람이 매번 재확인·수동 계산에 의존하는 불확실성을 줄이기 위해, 변환 규칙을 코드와 테스트로 고정해 두는 것.**

현장 앱·브랜딩·㎡↔평은 이번 주제가 아님. README 실습 범위는 **길이 환산의 신뢰·검증** 축만 다룬다.

---

## 2. R-G-I-O

> 입력·출력·TC 상세: [`docs/FUNCTION_CONTRACT.md`](./FUNCTION_CONTRACT.md)

| | 내용 |
|---|------|
| **Role** | UnitConverter_28 **개발자** — Mom Test pain을 알고 **CLI 길이 변환기** 구현; OCP/SRP/TDD는 **구현·검증 수단** ([함수 계약 §5](./FUNCTION_CONTRACT.md#5-role설계-제약-런타임-계약-밖)) |
| **Goal** | `단위:값` 한 번 입력으로 **meter/feet/yard(기본) + 확장 단위(F3/F4)** 간 변환을 **정확·재현 가능**하게 출력 — 수동 재확인 루프를 **코드·TC로 대체** |
| **Input** | **(필수)** `meter:2.5` — `unit`은 registry에 등록, `value ≥ 0` (음수 거부). **(추가)** `--config` JSON/YAML, 등록 프롬프트 `1 cubit = 0.4572 meter`, `--format table\|json\|csv` (기본 `table`) |
| **Output** | **(핵심)** registry 전 단위 변환 — table 형식, **표시 소수 1자리** (README 예시). **(추가)** json/csv. **(오류)** 형식·음수·미등록 단위 시 명확한 메시지 1건, 변환 없음 |

---

## 3. 성공 기준

| # | 기준 | Mom Test 증거 연결 | TC (함수 계약) |
|---|------|-------------------|----------------|
| 1 | **변환 비율 TC 통과** — 내부값 `1m→3.28084ft`, `1m→1.09361yd`; table 표시 1자리; **동일 입력 동일 결과** | 김민수 "재확인 2번" → 비율 **한 번에 확정** | [TC-1](./FUNCTION_CONTRACT.md#tc-1--변환-비율-성공-기준-1) |
| 2 | **입력 검증 TC 통과** — 형식·음수·미등록 단위 **거부** | 박지영 "오타 → 재환산" → **진입 차단** | [TC-2](./FUNCTION_CONTRACT.md#tc-2--입력-검증-성공-기준-2) |
| 3 | **신규 단위 추가 후 기존 TC 전부 통과** — 기존 단위 변환 결과 **불변** + OCP | 이준호 "팀장·협력사 재확인" → **회귀 TC 자동화** | [TC-3](./FUNCTION_CONTRACT.md#tc-3--ocp회귀-성공-기준-3) |

---

## 4. 표면 문제 — 이번 프로젝트에서 하지 않을 것

| 표면 문제 (금지) | 이유 |
|------------------|------|
| "부동산 ㎡↔평 **전용 앱**" | 박지영 pain — README **meter/feet/yard**와 단위·맥락 불일치 |
| "**브랜ded UI·사이니지·PyQt**" | 검증 전 솔루션 가설 (앱 미사용·브랜딩 미검증) |
| "현장 **휴대·고객 대기**까지 해결" | Mom Test pain은 **CLI·6h 실습** 범위 밖 |
| "**JSON/CSV가 핵심 가치**" | 출력 포맷은 추가 요구일 뿐, 진짜 문제(확신·재확인·실수) 대체 아님 |
| "Mom Test = **TDD/OCP 자체가 목표**" | TDD/OCP는 세션 수단; 목표는 **검증 가능한 길이 환산** |

---

## 5. 8계층 — 이번 세션 범위

### Rule (규칙)

- **Mom Test Rule:** 문제 정의는 **과거 행동·시간·실수**; "~프로그램 만든다"는 **표면 문제**
- **도메인 Rule:** `1 meter = 3.28084 feet`, `1 meter = 1.09361 yard`; feet↔yard는 **meter 경유**
- **품질 Rule:** OCP(단위 추가 시 기존 코드 변경 최소), SRP(클래스 역할 분리), **음수·형식·없는 단위 거부**

### Command (명령)

- 실행: `python UnitConverter.py [--config PATH] [--format table|json|csv]`
- **필수 입력:** `meter:2.5` → registry 전 단위 table 출력 (표시 소수 1자리)
- **추가:** `--config`, 등록 프롬프트, `--format` — [함수 계약 §3](./FUNCTION_CONTRACT.md#3-cli-오케스트레이션)

### Skill (능력)

| Skill | Layer | 모듈 |
|-------|-------|------|
| **ValidateInputSkill** (F1) | entity | `entity/validation.py` |
| **ConvertLengthSkill** (F2) | entity | `entity/conversion.py` |
| **RegisterUnitSkill** (F3) | entity | `entity/registration.py` |
| **LoadConfigSkill** (F4) | entity | `entity/config.py` |
| **FormatOutputSkill** (F5) | entity | `entity/formatting.py` |
| **CLI 오케스트레이션** | boundary | `boundary/cli.py` |

### Test Loop (테스트 루프)

```
[Red]      실패 TC 작성 (변환 비율 / 입력 검증 / 신규 단위)
[Green]    최소 구현으로 통과
[Refactor] OCP·SRP 맞게 분리 → TC 재실행
```

#### Dual-Track TDD

| Track | Layer | Test ID | 테스트 | 구현 |
|-------|-------|---------|--------|------|
| **B — Logic** | entity | TC-1·2·3 | `tests/entity/` | `src/entity/` (F1~F5) |
| **A — CLI** | boundary | U-* | `tests/boundary/` | `src/boundary/cli.py` |

- **루프 트리거:** 단위 추가·비율 변경·입력 규칙 변경 시 **전체 TC 재실행** (`pytest tests/`)
- **Mom Test 연결:** "재확인 2번·재환산·팀장 확인" → **TC 1회 실행 = 확인 1회 자동화**

---

## 6. README 요구사항 매핑

| README 요구 | PRD 연결 |
|-------------|----------|
| meter/feet/yard 변환 | Command · ConvertLengthSkill |
| OCP / SRP | Rule · Test Loop (회귀) |
| 입력값 검증 | ValidateInputSkill · 성공 기준 #2 |
| TC 작성 | Test Loop |
| 설정 외부화 (JSON/YAML) | LoadConfigSkill |
| 동적 단위 등록 | RegisterUnitSkill · 성공 기준 #3 |
| JSON/CSV/표 출력 | Command (추가) — table=핵심, json/csv=부가 ([함수 계약 F5](./FUNCTION_CONTRACT.md#f5-formatoutputconversions-format--str)) |

---

## 7. 한 줄 정리

Mom Test pain은 **현장·확신·시간**; 이번 세션은 그중 **"길이 환산을 믿을 수 있게 만드는 Rule + Command + Skill + Test Loop"**만 범위로 잡는다.
