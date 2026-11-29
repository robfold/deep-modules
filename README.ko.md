# deep-modules

[English](README.md) · 한국어

코드 설계용 스킬 두 개입니다. `deep-modules`는 모듈을 판단할 때 쓰는 용어 한 벌과 점검 네 가지를 줍니다. 판정마다 근거를 붙입니다. `architecture-survey`는 모듈을 깊게 만들면 다음 변경이 싸지는 곳 몇 군데를 찾습니다. 그곳을 오프라인 보고서로 보여 주고, 사용자가 고른 후보의 설계 결정을 함께 정합니다.

- **판정에 근거를 붙입니다.** "얕다"고 할 때는 파일 경로, 호출처, 테스트를 댑니다. 줄마다 확인함, 추론함, 미확인 꼬리표를 답니다.
- **seam은 정말 바뀌는 곳에만 둡니다.** 어댑터가 둘이어야 seam입니다. 어댑터가 하나면 가상의 seam이고, 그 자리에는 포트를 만들지 않습니다.
- **테스트는 호출하는 쪽이 넘는 seam을 넘습니다.** 새 인터페이스 테스트가 망가진 동작에서 먼저 실패해야 합니다. 그 뒤에야 대신하는 옛 테스트를 지웁니다.
- **이력이 영역을 고릅니다.** 훑기는 `git log`에서 핫스팟과 함께 바뀌는 파일 짝으로 순위를 매깁니다. 코드가 보기 싫은 정도로 매기지 않습니다.
- **동의 없이 저장소에 아무것도 넣지 않습니다.** 보고서는 임시 폴더에 쓰고 바깥에서 아무것도 불러오지 않습니다. 용어집과 결정 기록 수정은 제안만 합니다.
- **후보가 없는 보고서도 올바른 결과입니다.** 강한 후보 셋이 약한 후보 열둘보다 낫습니다.

## 생김새

```
architecture-survey   (사용자가 직접 부름)
  핫스팟과 함께 바뀌는 짝으로 범위 정하기
  → 코드 읽기 → 삭제 테스트 → 오프라인 HTML 보고서
  → 사용자가 하나 고름 → 결정 진행 → 요약 읽어 주기
        │
        └─ deep-modules 사용: 용어, 점검, 의존성 종류, design it twice
```

| 참고 문서 | 정하는 것 |
|---|---|
| [vocabulary.md](skills/deep-modules/references/vocabulary.md) | 정확한 낱말, enabling point(전환 지점), seam 종류 |
| [checks.md](skills/deep-modules/references/checks.md) | 점검 네 가지, 얕은 모듈을 가리키는 냄새, 테스트하기 좋은 모양 |
| [deepening.md](skills/deep-modules/references/deepening.md) | 의존성 종류, seam 규칙, 합치기, 테스트 바꿔 끼우기 |
| [design-it-twice.md](skills/deep-modules/references/design-it-twice.md) | 하나를 고르기 전에 서로 크게 다른 인터페이스 비교하기 |
| [hotspots.md](skills/architecture-survey/references/hotspots.md) | `git log`로 보는 변경 빈도, 핫스팟, 함께 바뀌는 짝, 뜻밖의 짝 |
| [html-report.md](skills/architecture-survey/references/html-report.md) | 오프라인 보고서의 위치, 후보 카드, 열기 전 점검 |
| [decision-walk.md](skills/architecture-survey/references/decision-walk.md) | 한 번에 한 질문, 끝 요약, 용어집과 결정 기록 |

스킬 폴더마다 `SKILL.ko.md`가 있습니다. 같은 스킬을 사람이 읽도록 한국어로 옮긴 파일입니다. 에이전트는 `SKILL.md`를 읽습니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/deep-modules
/plugin install deep-modules@deep-modules
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/deep-modules
```

또는 [`skills/deep-modules/`](skills/deep-modules/)와 [`skills/architecture-survey/`](skills/architecture-survey/)를 에이전트의 스킬 폴더에 복사합니다. Claude Code는 `~/.claude/skills/`입니다. 두 스킬을 함께 설치합니다. 훑기는 `deep-modules`의 용어와 참고 문서를 씁니다.

## 쓰는 법

코드베이스를 훑습니다. 사용자가 직접 불러야 실행됩니다. Claude Code는 `/architecture-survey`, Codex는 `$architecture-survey`입니다.

```text
/architecture-survey 결제 코드 위주로 봐 줘. 아무것도 바꾸기 전에 후보부터 보여 줘.
```

훑기는 이렇게 진행합니다.

1. 사용자가 말한 영역을 훑습니다. 말하지 않았으면 이력의 핫스팟과 함께 바뀌는 짝으로 범위를 정합니다.
2. 코드를 읽고 의심 가는 곳마다 삭제 테스트를 합니다. 후보마다 근거로 꼬리표를 답니다.
3. 오프라인 HTML 보고서를 임시 폴더에 쓰고, 어느 후보를 볼지 묻습니다.
4. 설계 결정을 한 번에 한 질문씩 정합니다. 코드를 바꾸기 전에 요약을 읽어 줍니다.

모듈 하나를 판단합니다. 에이전트가 필요할 때 스스로 불러올 수도 있습니다. Codex는 `$deep-modules`입니다.

```text
OrderService가 얕은 모듈이야? 근거가 되는 호출처와 테스트를 보여 줘.
```

## 출처

규칙은 책 네 권과 대조했습니다.

- Michael Feathers, *Working Effectively with Legacy Code*
- Martin Fowler, *Refactoring* 2판
- Eric Evans, *Domain-Driven Design*
- Adam Tornhill, *Software Design X-Rays*

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)(`codebase-design`, `improve-codebase-architecture`)를 다시 설계했습니다. 글은 새로 썼습니다. 읽은 절, 실제로 있었던 일에서 나온 규칙, 미리 정한 규칙은 [deep-modules 출처](skills/deep-modules/references/sources.ko.md)와 [architecture-survey 출처](skills/architecture-survey/references/sources.ko.md)에 있습니다.

## 라이선스

[MIT](LICENSE). Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
