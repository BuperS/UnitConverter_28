# 함수 계약 — UnitConverter_28

> **목적:** "무엇을 입력하면 무엇이 나오는가"를 먼저 정의한다.  
> PRD R-G-I-O·성공 기준과의 대응: [PRD §2·§3](./PRD.md#2-r-g-i-o)

---

## 1. 기본 레지스트리

| 단위 | meter 대비 비율 |
|------|-----------------|
| meter | 1 (기준축) |
| feet | 3.28084 meter당 feet |
| yard | 1.09361 meter당 yard |

- feet ↔ yard 변환은 **항상 meter 경유**.
- F3·F4로 단위가 추가되면 레지스트리에 병합된다. 기본 3단위는 F4 미사용 시 내장값을 쓴다.

---

## 2. 함수 계약

> **구현 (Dual-Track):** F1~F5 → `src/entity/` (Track B) · CLI 파이프라인 → `src/boundary/cli.py` (Track A).  
> **grid 계약:** 모든 entity 함수는 `grid: dict` → `{status, failed_lines, ...}`.

| 함수 | 모듈 | Track |
|------|------|-------|
| F1 `validate_input` | `entity/validation.py` | B |
| F2 `convert_length` | `entity/conversion.py` | B |
| F3 `register_unit` | `entity/registration.py` | B |
| F4 `load_config` | `entity/config.py` | B |
| F5 `format_output` | `entity/formatting.py` | B |
| 상수 SSOT | `entity/constants.py` | B |
| CLI `run_conversion` 등 | `boundary/cli.py` | A |

### F1. `validateInput(raw: str, registry) → Result`

| | |
|---|---|
| **입력** | 사용자 원문 문자열 (예: `meter:2.5`) + 현재 단위 레지스트리 |
| **성공** | `(unit: str, value: float)` — `value ≥ 0`, `unit`은 registry에 존재 |
| **실패** | 오류 메시지 1건 출력 후 변환 없음 |

| 실패 조건 | 출력 메시지 (예) |
|-----------|------------------|
| `:` 없음 | `Invalid format. Use unit:value (ex: meter:2.5)` |
| 숫자 파싱 실패 | `Invalid number: {value_str}` |
| **음수** (`value < 0`) | `Negative value not allowed: {value}` |
| 미등록 단위 | `Unknown unit: {unit}` |

---

### F2. `convertLength(unit: str, value: float, registry) → Conversions`

| | |
|---|---|
| **입력** | F1 성공 결과 + 레지스트리 |
| **성공** | `{ target_unit: converted_value, ... }` — **registry의 모든 단위** |
| **환산** | 입력값 → meter → 각 target 단위 |

**내부 계산:** `float` 전체 정밀도. TC는 §4 기준으로 assert.

---

### F3. `registerUnit(expr: str, registry) → Registry`

| | |
|---|---|
| **입력** | `1 cubit = 0.4572 meter` 형태 (공백 허용, 기준단위는 `meter`) |
| **성공** | 갱신된 registry; 이후 F2에서 cubit 포함 |
| **실패** | 파싱·비율·기준단위 오류 메시지 |

**회귀 불변식 (성공 기준 #3):** F3 적용 전후, 기존 단위(meter/feet/yard)에 대한 F2 결과는 **동일**해야 한다.

---

### F4. `loadConfig(path: str) → Registry`

| | |
|---|---|
| **입력** | JSON 또는 YAML 파일 경로 |
| **성공** | 파일 비율이 반영된 registry (기본 단위와 병합·덮어쓰기 규칙은 구현 시 1곳에 고정) |
| **실패** | 파일 없음·파싱 오류 메시지 |

---

### F5. `formatOutput(conversions, format) → str`

| | |
|---|---|
| **입력** | F2 결과 + `format ∈ {table, json, csv}` |
| **성공** | 포맷별 문자열 |

| format | 규칙 |
|--------|------|
| **table** (기본·핵심) | `{source_value} {source_unit} = {rounded} {target_unit}` 한 줄씩; **표시 소수 1자리** (README 예시) |
| json / csv | table과 **동일 반올림** (`DISPLAY_DECIMALS`); assert는 [§4 F5-extra](#f5-extra--출력-포맷-jsoncsv-추가-경로) |

**table 예시 (`meter:2.5`):**

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

## 3. CLI 오케스트레이션

```
python UnitConverter.py [--config PATH] [--format table|json|csv]
```

| 단계 | 입력 채널 | 함수 · 모듈 |
|------|-----------|-------------|
| (선택) 시작 | `--config PATH` | F4 — `entity/config.py` |
| (선택) 시작 | 프롬프트: `Register unit (Enter to skip):` → `1 cubit = 0.4572 meter` | F3 — `entity/registration.py` |
| (선택) 시작 | `--format` (기본 `table`) | F5 — `entity/formatting.py` |
| **필수** | 프롬프트: `Insert value for converting (ex: meter:2.5):` | F1→F2→F5 — `boundary/cli.run_conversion` |

- **핵심 경로:** `단위:값` 1회 → table 출력.
- config·등록·json/csv는 **추가 경로**이며 Mom Test pain(확신·재확인)의 1차 해결축이 아니다.

---

## 4. 테스트 스펙 (성공 기준 ↔ 계약)

### Dual-Track 매핑

| Track | Layer | Test ID | 테스트 경로 | 대상 |
|-------|-------|---------|-------------|------|
| **B — Logic** | entity | TC-1·2·3 | `tests/entity/` | F1~F5 단위 계약 |
| **A — CLI** | boundary | U-* | `tests/boundary/` | CLI 오케스트레이션 |

| TC | 파일 (Track B) | 함수 |
|----|----------------|------|
| TC-1* | `tests/entity/test_conversion.py` | `convert_length`, `format_output` (table) |
| TC-2* | `tests/entity/test_validation.py` | `validate_input` |
| TC-3* | `tests/entity/test_regression.py` | `register_unit`, `convert_length` |
| F4 | `tests/entity/test_config.py` | `load_config` |
| F5-extra | `tests/entity/test_formatting_extra.py` | `format_output` (json, csv) |
| F3-extra | `tests/entity/test_registration_extra.py` | `register_unit` (실패 expr) |

| U-ID | 파일 (Track A) | 시나리오 |
|------|----------------|----------|
| U-CLI-01 | `tests/boundary/test_u_cli_01.py` | 유효 입력 → table golden 출력 |
| U-CLI-02 | `tests/boundary/test_u_cli_02.py` | 형식 오류 → fail |
| U-CLI-03 | `tests/boundary/test_u_cli_03.py` | 유효 입력 → json 출력 (반올림) |
| U-REG-01 | `tests/boundary/test_u_cli_02.py` | 빈 등록 → 기본 registry |

**Golden Master:** `tests/golden/*.approved.txt` · `tests/_approval.py`

```bash
python -m pytest tests/entity/ -v    # Track B
python -m pytest tests/boundary/ -v  # Track A
```

### TC-1 — 변환 비율 (성공 기준 #1)

| ID | 입력 | assert |
|----|------|--------|
| TC-1a | `meter:1` → F2 내부값 | feet ≈ `3.28084`, yard ≈ `1.09361` (허용 오차 `1e-5`) |
| TC-1b | `feet:3.28084` → meter | ≈ `1.0` |
| TC-1c | 동일 입력 2회 | F2 결과 **완전 동일** (재현성) |
| TC-1d | `meter:2.5` → F5 table | `8.2 feet`, `2.7 yard` 포함 (표시 1자리) |

### F5-extra — 출력 포맷 json·csv (추가 경로)

> table과 **동일 반올림** (`DISPLAY_DECIMALS` = 1자리). [PRD §4](./PRD.md#4-표면-문제--이번-프로젝트에서-하지-않을-것) 부가 요구.

| ID | 입력 | assert |
|----|------|--------|
| F5-extra-json | `meter:2.5` → F5 `format=json` | `status: pass`; JSON `source_unit`=`meter`, `source_value`=`2.5`; `conversions.feet`=`8.2`, `conversions.yard`=`2.7` |
| F5-extra-csv | `meter:2.5` → F5 `format=csv` | `status: pass`; 헤더 `source_unit,source_value,target_unit,converted_value`; `meter,2.5,feet,8.2`·`meter,2.5,yard,2.7` 행 포함 |

### TC-2 — 입력 검증 (성공 기준 #2)

| ID | 입력 | assert |
|----|------|--------|
| TC-2a | `meter` (`:` 없음) | F1 실패, 형식 오류 메시지 |
| TC-2b | `meter:abc` | F1 실패, 숫자 오류 메시지 |
| TC-2c | `meter:-1` | F1 실패, 음수 오류 메시지 |
| TC-2d | `cubit:1` (미등록) | F1 실패, unknown unit 메시지 |

### TC-3 — OCP·회귀 (성공 기준 #3)

| ID | 시나리오 | assert |
|----|----------|--------|
| TC-3a | F3로 cubit 등록 후 `meter:1` | TC-1a와 **동일** (기존 단위 불변) |
| TC-3b | cubit 등록 후 `cubit:1` | meter ≈ `0.4572` |
| TC-3c | 단위 추가 후 | **TC-1·TC-2 전체** 재실행 통과 |

> OCP(기존 코드 변경 최소)는 **구조·리뷰**로 검증; 런타임 I/O 계약 밖. TC-3c가 회귀를 자동화한다.

### F3-extra — 단위 등록 실패 (추가 경로)

| ID | 입력 | assert |
|----|------|--------|
| F3-extra | F3 `expr` = `not a valid registration` | `status: fail`; `failed_lines`에 `Invalid registration` 포함; registry **불변** |

### U-CLI — boundary 오케스트레이션 (Track A)

| ID | 시나리오 | assert |
|----|----------|--------|
| U-CLI-01 | `run_conversion("meter:2.5", registry, "table")` | `status: pass`; golden table 출력 일치 |
| U-CLI-02 | `run_conversion("meter", registry, "table")` | `status: fail`; 형식 오류 |
| U-CLI-03 | `run_conversion("meter:2.5", registry, `"json")` | `status: pass`; JSON `conversions.feet`=`8.2`, `conversions.yard`=`2.7` |
| U-REG-01 | `build_registry(register_expr="")` | 기본 3단위 registry 유지 |

---

## 5. Role·설계 제약 (런타임 계약 밖)

| 항목 | 검증 방법 |
|------|-----------|
| OCP | 신규 단위 = registry·F3 확장; TC-3c |
| SRP | **entity**(F1~F5 Logic) · **boundary**(CLI) 레이어 분리 |
| TDD | [PRD Test Loop](./PRD.md#test-loop-테스트-루프) |

---

## 6. 문서 매핑

| 문서 | 역할 |
|------|------|
| [PRD.md](./PRD.md) | Why·범위·R-G-I-O·성공 기준 |
| 본 문서 | What — 입력·출력·TC assert |
| [README.md](../README.md) | 실습·실행·예시 |
