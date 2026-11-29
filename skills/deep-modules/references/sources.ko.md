# 출처 (한국어)

영어 정본은 [sources.md](sources.md)다.

## 실제 사례

어떤 규칙은 실제로 있었던 일에서 나왔다.

| 규칙 | 있었던 일 |
|---|---|
| 동작 하나에 주인 하나 ([checks.md](checks.md)의 locality, shotgun surgery) | 공개한 스킬 하나가 두 곳에 있었다. 하나는 공개 저장소에, 하나는 비공개 설치 도구 안의 손으로 관리하는 복사본이었다. 저장소를 고쳐도 복사본을 따로 고치기 전에는 에이전트에 닿지 않았다. 동작 하나를 두 곳이 들고 있었다. 그래서 한 번 바꿀 때 두 번 고쳐야 했고, 한쪽을 빠뜨리기 쉬웠다. |

나머지 규칙은 이유를 적고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 파일 경로 없이 판정하지 않는다 | 에이전트는 어떤 모듈이든 매끄럽게 "얕다"고 말할 수 있다. 경로, 호출처, 테스트가 있어야 그 말을 확인할 수 있다. |
| 어댑터가 둘이어야 seam이다 | 어댑터가 하나뿐인 포트는 간접 단계를 하나 더한다. 읽는 사람 모두가 그 값을 치른다. 기다리던 두 번째 어댑터는 끝내 오지 않는 경우가 많다. |
| 테스트는 호출하는 쪽이 넘는 seam을 넘는다 | 인터페이스를 건너뛰는 테스트는 리팩터링할 때마다 깨진다. 그러면서도 호출하는 쪽이 기대는 동작은 놓친다. |
| 옛 테스트를 지우기 전에 새 테스트가 실패해야 한다 | 한 번도 실패하지 않은 테스트는 아무것도 증명하지 않는다. 그 테스트만 믿고 옛 테스트를 지우면 범위가 몰래 준다. |
| 리팩터링하기 전에 설명한다 | 모양은 사용자가 정한다. 결정 전에 쓴 코드는 검토를 이미 들인 비용 다툼으로 바꾼다. |

## 읽은 자료

이 스킬을 쓰려고 O'Reilly Learning에서 아래 절을 읽었다. 세 책은 사람이 코드를 고치는 이야기다. 이것을 코딩 에이전트에 적용한 것은 이 스킬의 해석이다. 저자들은 그렇게 주장하지 않았다.

| 자료 | 읽은 절 | 이 스킬에 반영한 곳 |
|---|---|---|
| Michael Feathers, *Working Effectively with Legacy Code* (Pearson, 2004) | 4장 "The Seam Model"의 "A Huge Sheet of Text", "Seams"(seam과 enabling point의 정의), "Seam Types"의 "Preprocessing Seams", "Link Seams"와 그 사용 팁, "Object Seams" | [vocabulary.md](vocabulary.md)의 **seam**과 **enabling point** 정의, seam 종류. "The source code should be the same in both production and test"는 전환 지점만 달라야 한다는 규칙이 되었다. link seam 팁과 object seam을 먼저 고르는 기준은 [deepening.md](deepening.md)에 있다. |
| Martin Fowler(Kent Beck 공저), *Refactoring* 2판 (Addison-Wesley, 2018) | 3장 "Bad Smells in Code"의 첫 절, "Divergent Change", "Shotgun Surgery", "Feature Envy", "Lazy Element", "Speculative Generality", "Message Chains", "Middle Man" | [checks.md](checks.md)의 냄새 표. "In our experience, no set of metrics rivals informed human intuition"은 깊이를 줄 수 비율로 재지 않는다는 규칙의 근거다. "Speculative generality can be spotted when the only users of a function or class are test cases"는 어댑터 규칙의 근거다. 큰 클래스도 "as an intermediate step to reorganization"이면 괜찮다는 말은 [deepening.md](deepening.md)의 "Merge first, then extract"가 되었다. |
| Eric Evans, *Domain-Driven Design* (Addison-Wesley, 2003) | 10장 "Supple Design"의 첫 절, "Intention-Revealing Interfaces", "Side-Effect-Free Functions", "Assertions", "Conceptual Contours", "Standalone Classes" | 구현을 읽어야 쓸 수 있다면 캡슐화의 가치가 사라진다는 문장은 [vocabulary.md](vocabulary.md)의 인터페이스 정의가 되었다. 상태를 바꾸지 않는 함수, 작고 따로 떨어진 명령, 사전 조건을 준비하고 사후 조건을 확인하는 테스트는 [checks.md](checks.md)와 [deepening.md](deepening.md) 4절에 있다. "Half of a uranium atom is not uranium"은 개념을 통째로 둔다는 규칙이 되었다. 모든 의존성을 의심한다는 문장은 [SKILL.md](../SKILL.md)의 규칙이 되었다. |

## 원본

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)(`bbadaa6`)의 `codebase-design` 스킬을 다시 설계했다.

- 그대로 둔 것: 용어, 삭제 테스트, "인터페이스가 곧 테스트 면", 어댑터 하나 규칙, 의존성 종류 넷, design-it-twice 방식.
- 바꾼 것: 판정마다 confirmed, inferred, unknown 꼬리표를 달고 끝에 읽어 준다. enabling point와 seam 종류는 Feathers에서 가져왔다. 냄새 표는 냄새마다 점검 하나를 잇는다. 옛 테스트를 지우기 전에 새 테스트가 실패해야 한다. 글은 새로 썼다.
- 원본은 깊은 모듈과 "design it twice"를 John Ousterhout의 *A Philosophy of Software Design*에서, 포트와 어댑터를 Alistair Cockburn의 hexagonal architecture에서 가져왔다고 밝힌다. 이번 판을 쓰며 두 자료는 읽지 않았다. Ousterhout의 책은 O'Reilly Learning에 없다.

## 함께 쓰는 스킬

- 이 저장소의 [architecture-survey](../../architecture-survey/SKILL.md): 코드베이스를 훑어 깊게 만들 후보를 찾는다. 이 스킬의 낱말과 점검을 쓴다.
- [shared-language](https://github.com/robfold/shared-language): 프로젝트의 도메인 용어를 `GLOSSARY.md`에 둔다. 모듈 이름이 도메인을 따르게 한다.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): 되돌리기 비싼 seam이나 경계 선택을 기록한다.
