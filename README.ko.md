# Deep Modules

얕은 모듈을 찾고, 정말 바뀌는 곳에만 seam을 두고, 인터페이스로 테스트합니다. 모든 판정에 근거를 붙입니다.

Deep Modules는 코드 설계용 에이전트 스킬 두 개입니다.

- `deep-modules`: 모듈을 판단할 때 쓰는 용어 한 벌과 점검 네 가지를 줍니다.
- `architecture-survey`: 코드베이스를 훑습니다. 손볼 만한 리팩터링 후보 몇 개를 오프라인 HTML 보고서로 보여 줍니다. 사용자가 하나를 고르면 설계 결정을 하나씩 같이 정합니다.

[English](README.md) | 한국어

## 용어 세 개

- **모듈(module)**: 인터페이스와 구현이 있는 모든 것입니다. 함수, 클래스, 패키지가 다 모듈입니다.
- **깊은 모듈(deep module)**: 작은 인터페이스 뒤에 많은 동작을 감춘 모듈입니다. 반대로 인터페이스가 구현만큼 복잡하면 얕은 모듈입니다.
- **seam**: 그 자리를 고치지 않고 동작을 바꿀 수 있는 곳입니다. 인터페이스가 놓이는 위치입니다.

## 막아 주는 문제

- 이름이나 파일 크기만 보고 모듈을 "얕다"고 판정하는 일. 파일 경로도 호출처도 대지 않습니다.
- 어댑터가 하나뿐인데 인터페이스나 포트를 새로 만드는 일.
- 테스트하려고 모듈을 잘게 쪼개는 일. 버그는 조각 사이의 호출로 옮겨 갑니다.
- 인터페이스를 건너뛰어 안쪽을 검사하는 테스트. 리팩터링할 때마다 깨집니다.
- 할 만한 것은 셋인데 이론상 가능한 리팩터링 열두 개를 늘어놓는 일.
- 인터넷에서 스크립트를 불러오거나 저장소 안에 남는 보고서.

## 무엇을 얻는가

| 기능 | 작동 방식 | 얻는 것 |
|---|---|---|
| 용어 한 벌 | 모듈·인터페이스·깊이·seam·어댑터·leverage·locality를 정확히 그 말로만 씁니다 | 설계 대화와 코드 이름이 어긋나지 않습니다 |
| 점검 네 가지 | 삭제 테스트, 인터페이스가 곧 테스트 면, 어댑터 수 세기, 인터페이스 줄이기 | 호출하는 쪽과 테스트가 얻는 것으로 설계를 판단합니다 |
| 근거 장부 | 판정마다 확인된 사실·추론·미확인을 나눕니다 | 지어낸 판정과 숨은 추측이 없습니다 |
| 근거 기반 강도 | `Strong`에는 변경 이력, 삭제 테스트 통과, 테스트 경로가 모두 필요합니다 | 무엇부터 할지 고를 때 믿을 수 있습니다 |
| 오프라인 보고서 | 임시 폴더에 HTML 파일 하나를 씁니다. CSS와 SVG는 파일 안에 있고 CDN은 쓰지 않습니다 | 어디서나 열리고 저장소는 그대로입니다 |
| 한 번에 한 질문 | 먼저 정해야 할 결정부터 묻습니다. 사실은 코드에서 직접 찾습니다. 추천은 근거가 있을 때만 합니다 | 모양은 사용자가 정하고, 읽는 일은 에이전트가 합니다 |
| 바꿔 끼우기 | 새 테스트가 망가진 동작에서 실패하는지 먼저 확인한 뒤에 옛 테스트를 지웁니다 | 테스트 범위가 몰래 줄지 않습니다 |

삭제 테스트는 "이 모듈을 지우면 어떻게 되나"를 따지는 점검입니다. 복잡함이 사라지면 그냥 거쳐 가는 모듈입니다. 같은 복잡함이 호출처 두 곳 이상에 다시 생기면 제 몫을 하는 모듈입니다.

## 작업 흐름

`architecture-survey`는 **Scope → Explore → Test → Report → Pick → Walk** 순서로 진행합니다.

1. 사용자가 말한 영역을 훑습니다. 말하지 않았으면 git 이력에서 자주 바뀐 곳을 먼저 봅니다.
2. 코드를 읽으며 걸리는 곳을 적습니다. `GLOSSARY.md`와 `docs/adr/`가 있으면 함께 읽습니다.
3. 의심 가는 모듈마다 삭제 테스트를 하고 의존성 종류를 나눕니다.
4. 후보마다 전후 그림과 근거를 담은 오프라인 HTML 보고서를 씁니다.
5. 어느 후보를 볼지 묻습니다.
6. 설계 결정을 한 번에 한 질문씩 정합니다. 끝에 고른 모양과 남은 미확인을 요약합니다.

## 설치

[skills CLI](https://skills.sh)로 설치합니다.

```sh
npx skills add robfold/deep-modules
```

또는 저장소를 복제하고 두 스킬을 사용자 스킬 폴더에 복사합니다.

```sh
git clone https://github.com/robfold/deep-modules.git
cd deep-modules
mkdir -p ~/.agents/skills
cp -R skills/deep-modules skills/architecture-survey ~/.agents/skills/
```

두 스킬을 함께 설치합니다. `architecture-survey`는 `deep-modules`의 용어와 참고 문서를 씁니다. Claude Code는 `~/.claude/skills/`, Codex는 `~/.codex/skills/`에 복사합니다.

## 쓰는 법

코드베이스를 훑습니다. 사용자가 직접 불러야 실행됩니다.

```text
$architecture-survey 결제 코드 위주로 봐 줘. 아무것도 바꾸기 전에 후보부터 보여 줘.
```

설계 하나를 판단합니다. 에이전트가 필요할 때 스스로 불러올 수도 있습니다.

```text
$deep-modules OrderService가 얕은 모듈이야? 근거가 되는 호출처와 테스트를 보여 줘.
```

## 경계

- 훑는 동안에는 리팩터링하지 않습니다. 코드는 사용자가 모양을 고른 뒤에 바꿉니다.
- 동의 없이 저장소에 쓰지 않습니다. 보고서는 임시 폴더에 씁니다. 용어집과 결정 기록 수정은 제안만 합니다.
- `GLOSSARY.md`와 결정 기록이 없어도 됩니다. 있으면 씁니다.
- 보고서에 외부 스크립트, 글꼴, CDN을 넣지 않습니다.
- 어색한 모듈을 전부 깊게 만들어야 한다고 말하지 않습니다. 후보가 없다는 보고서도 올바른 결과입니다.

## 출처

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)에 있는 `codebase-design`과 `improve-codebase-architecture` 스킬을 다시 설계했습니다. 용어, 삭제 테스트, 어댑터 규칙, design-it-twice 방식은 그의 아이디어입니다. 글은 새로 썼습니다. 근거 장부, 근거 기반 강도, 오프라인 보고서, 대화 안의 결정 진행, 새 테스트가 실패하는지 확인한 뒤 옛 테스트를 지우는 규칙도 새로 더했습니다.

## 근거 자료

- John Ousterhout, *A Philosophy of Software Design* (Yaknyam Press, 2판, 2021): 깊은 모듈과 "design it twice".
- Michael Feathers, *Working Effectively with Legacy Code* (Prentice Hall, 2004): seam.
- Alistair Cockburn, [Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture/): 포트와 어댑터.
- Matt Pocock, [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT).

## 라이선스

MIT. Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
