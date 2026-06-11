## Unit Converter (Python)
![unit-converter](./unit-converter.jpg)

### Overview
- 사용자가 입력한 길이(`단위:값`)를 기반으로, 해당 값을 다른 모든 단위로 변환해 출력하는 프로그램.
- 새로운 단위를 추가할 때 기존 코드의 변경이 최소화되도록 설계한다.
- 각 단위 변환 로직은 테스트 코드로 검증한다.

### Mom Test & PRD
실습 전 **The Mom Test** 인터뷰로 사용자 문제를 정의하고, 그 결과를 PRD에 반영한다.

| 문서 | 설명 |
|------|------|
| [docs/PRD.md](./docs/PRD.md) | Mom Test 기반 주제·성공 기준·범위 |
| [docs/FUNCTION_CONTRACT.md](./docs/FUNCTION_CONTRACT.md) | 입력→출력 함수 계약·TC 스펙 |
| [Report/](./Report/) | 인터뷰 보고서 (박지영·김민수·이준호) |
| [Prompt/](./Prompt/) | Mom Test 인터뷰·시뮬레이션 프롬프트 |

**진짜 문제 (요약):** 익숙하지 않은 단위로 표기된 값을 현장에서 바로 확신하지 못해, 검색·수동 계산·재확인 루프에 시간을 쓰고 실수·지연·포기가 발생한다.

**이번 실습 범위:** 위 pain 중 **길이 환산(meter/feet/yard)을 코드·테스트로 신뢰할 수 있게 만드는 것**. 현장 앱·㎡↔평·브랜ded UI는 **하지 않음** ([PRD 표면 문제](./docs/PRD.md#4-표면-문제--이번-프로젝트에서-하지-않을-것) 참고).

### Dual-Track TDD

| Track | Layer | Test ID | 테스트 경로 | 설명 |
|-------|-------|---------|-------------|------|
| **B — Logic** | entity | TC-1·2·3 | `tests/entity/` | 변환·검증·등록·설정 (F1~F5) |
| **A — CLI** | boundary | U-* | `tests/boundary/` | CLI 오케스트레이션 (F1→F2→F5) |

```bash
python -m pytest tests/entity/ -v    # Track B
python -m pytest tests/boundary/ -v  # Track A
```

### 프로젝트 구조
```
UnitConverter_28/
├── UnitConverter.py           # CLI 진입점 → boundary.cli
├── src/
│   ├── entity/                # Track B — validation, conversion, …
│   └── boundary/              # Track A — cli 오케스트레이션
├── tests/
│   ├── entity/                # TC-1·2·3
│   ├── boundary/              # U-CLI-01·02, U-REG-01
│   ├── golden/                # Golden Master 기준 파일
│   └── _approval.py
├── docs/
│   ├── PRD.md
│   └── FUNCTION_CONTRACT.md
├── Report/
├── Prompt/
└── README.md
```

### 가상환경 설정 및 실행
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
venv\Scripts\activate

# 가상환경 활성화 (macOS/Linux)
source venv/bin/activate

# 실행
python UnitConverter.py

# 가상환경 비활성화
deactivate
```

### 기본 요구사항
1. 사용자 입력 예시:
   ```
   meter:2.5
   ```
   → 출력:
   ```
   2.5 meter = 8.2 feet
   2.5 meter = 2.7 yard
   ...
   ```

2. 현재 지원 단위:
   - meter
   - feet
   - yard

3. 새로운 단위가 추가될 때도 기존 코드의 변경이 최소화되도록 할 것.

4. 각 단위 간 변환이 정확히 계산되도록 테스트 코드를 작성할 것.

### 비즈니스 로직
- `1 meter = 3.28084 feet`
- `1 meter = 1.09361 yard`
- feet/yard 간의 비율은 meter 기반으로 계산.

### 품질 요구사항
- OCP를 만족하는 설계
- SRP를 만족하는 클래스 구성
- 입력 값 검증 (음수, 잘못된 형식, 없는 단위)

### 추가 요구사항
- **설정 외부화**
   - 변환 비율을 외부 설정 파일(JSON/YAML)에서 로드
- **동적으로 단위와 비율을 등록할 수 있도록 한다**
   - 사용자 입력으로 `1 cubit = 0.4572 meter`를 등록하고 사용 가능
- **출력 포맷 선택 기능**
   - JSON / CSV / 표 형태 출력

### 성공 기준 (PRD)
| # | 기준 |
|---|------|
| 1 | 변환 비율 TC 통과 — 동일 입력에 항상 같은 결과 |
| 2 | 입력 검증 TC 통과 — 잘못된 형식·음수·없는 단위 거부 |
| 3 | 신규 단위 추가 시 기존 TC 전부 통과 (OCP) |

상세: [docs/PRD.md](./docs/PRD.md)

## 생성형AI를 활용한 Activities (6 시간)

0. **Mom Test & PRD 작성 (실습 전 또는 0.5시간)**
   - 페르소나 인터뷰 (과거 사실·시간·실수 중심)
   - 표면 문제 vs 진짜 문제 분리
   - [docs/PRD.md](./docs/PRD.md) 작성·확정
1. 문제 코드 및 기본 요구사항 분석 (0.5시간)
   - 기본 코드구조, 로직 이해
   - PRD와 README 요구사항 매핑
2. 기본 요구사항 및 품질 요구사항 구현 (2시간)
   - OCP를 만족하는 인터페이스 구현
   - SRP를 만족하도록 클래스 구현
   - 입력값 검증을 위한 구현
3. TC 구현 (0.5시간)
   - Track B: `tests/entity/` — TC-1·2·3
   - Track A: `tests/boundary/` — U-CLI·U-REG
4. 추가 요구사항 구현 (2시간)
   - 3개 요구사항 구현 및 TC 작성
5. 회고 및 발표 (1시간)
   - 실습 목표와 달성도
   - Mom Test 결과와 구현 범위의 일치·불일치
   - AI를 어떻게 활용했나? 도움이 된 순간과 한계는?
   - TC를 추가해보면서 개선에 미친 영향, TC 작성 팁
   - 클린코드와 리팩토링에서 느낀 장점과 어려운점
