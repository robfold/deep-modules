# 출처 (한국어)

영어 정본은 [sources.md](sources.md)다.

## 실제 사례

어떤 규칙은 실제로 있었던 일에서 나왔다.

| 규칙 | 있었던 일 |
|---|---|
| 함께 바뀌는 복사본은 후보다 | 공개한 스킬 하나가 두 곳에 있었다. 하나는 공개 저장소에, 하나는 비공개 설치 도구 안의 손으로 관리하는 복사본이었다. 저장소를 고쳐도 복사본을 따로 고치기 전에는 에이전트에 닿지 않았다. 두 파일은 같은 이유로 함께 바뀌었다. 그런데 어느 파일에도 다른 파일을 가리키는 표시가 없었다. 짝을 보여 준 것은 이력이었고 코드는 아니었다. |

나머지 규칙은 이유를 적고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 변경이 영역을 고른다 | 아무도 건드리지 않는 코드는 겉모습이 어떻든 비용이 적다. 겉모습으로 순위를 매기면 사용자의 시간을 쓰지 않는 코드에 쓴다. |
| 강도 꼬리표는 근거를 따른다 | "Strong"은 사용자가 무엇부터 할지 정한다. 이력, 삭제 테스트, 테스트 경로가 없는 꼬리표는 배지를 단 추측이다. |
| 동의 없이 저장소에 아무것도 넣지 않는다 | 훑기는 사용자에게 묻는 일이다. 저장소에 들어간 보고서, 용어집 수정, 결정 기록은 아무도 묻지 않은 답이다. |
| 보고서는 바깥에서 아무것도 불러오지 않는다 | 보고서는 오프라인에서 열려야 한다. 사용자 컴퓨터에서 남의 코드를 돌려서도 안 된다. |
| 강한 후보 셋이 약한 후보 열둘보다 낫다 | 사용자는 후보 하나를 고른다. 약한 후보는 선택을 흐리고 읽는 시간을 쓴다. |

## 읽은 자료

이 스킬을 쓰려고 O'Reilly Learning에서 아래 절을 읽었다. 이 책은 사람이 버전 관리 데이터로 코드베이스를 분석하는 이야기다. 이것을 코딩 에이전트의 훑기에 적용한 것은 이 스킬의 해석이다. 저자는 그렇게 주장하지 않았다.

| 자료 | 읽은 절 | 이 스킬에 반영한 곳 |
|---|---|---|
| Adam Tornhill, *Software Design X-Rays* (Pragmatic Bookshelf, 2018) | 2장 "Identify Code with High Interest Rates"의 "Measure Interest Rates", "Prioritize Technical Debt with Hotspots"("Use Hotspots to Improve, Not Judge" 포함), "Evaluate Hotspots with Complexity Trends", "Use X-Rays to Get Deep Insights into Code"("Use the Setup Heuristic" 포함), "Escape the Technical-Debt Trap"("Work with Untouchable Code" 포함) | 2단계와 [hotspots.md](hotspots.md): `git log`로 잰 변경 빈도, 복잡도 대용으로 쓰는 줄 수, 자주 바뀌는 복잡한 코드라는 핫스팟 정의, 함수 단위 X-ray, 절댓값보다 추세, 테스트부터 읽기, 손대지 않는 코드의 한계. 품질 낮은 코드는 손댈 때만 문제라는 문장은 [SKILL.md](../SKILL.md)의 첫 실패가 되었다. "고치려고 보지 탓하려고 보지 않는다"는 규칙이 되었다. |
| Adam Tornhill, *Software Design X-Rays* (Pragmatic Bookshelf, 2018) | 3장 "Coupling in Time: A Heuristic for the Concept of Surprise"의 "Uncover Expensive Change Patterns", "Detect Cochanging Files"("There Is No Such Thing as Just Test Code" 포함), "The Dirty Secret of Copy-Paste", "The Power of Language-Neutral Analyses" | [hotspots.md](hotspots.md)의 change coupling과 책이 제시한 출발 기준(함께 바뀐 커밋 20개, 어느 한 파일 커밋의 절반). "Surprise is one of the most expensive things you can put into a software architecture"는 "뜻밖의 짝이 신호다" 규칙이 되었다. 복사본이 함께 바뀔 때만 문제라는 내용은 복사본 규칙이 되었다. 테스트 코드도 코드라는 내용은 "테스트도 코드다" 규칙이 되었다. |

## 원본

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)(`bbadaa6`)의 `improve-codebase-architecture` 스킬을 다시 설계했다.

- 그대로 둔 것: 훑기, 그림이 있는 HTML 보고서, 사용자가 후보 고르기, 결정 진행의 순서. 삭제 테스트로 거르기. 용어집과 결정 기록 제안.
- 바꾼 것: 범위는 이력의 핫스팟과 change coupling에서 정한다. 강도 꼬리표에는 근거가 필요하다. 보고서는 완전히 오프라인이다(원본은 Tailwind와 Mermaid를 CDN에서 불러왔다). 결정 진행은 대화 안에서 하고 다른 인터뷰 스킬이 필요 없다. 요약에 꼬리표를 달고 읽어 준다. 글은 새로 썼다.

## 함께 쓰는 스킬

- 이 저장소의 [seam-check](../../seam-check/SKILL.md): 이 훑기가 쓰는 용어, 점검, 의존성 종류, design-it-twice 방식.
- [one-word-one-thing](https://github.com/robfold/one-word-one-thing): `GLOSSARY.md`를 관리한다. 훑기는 이 파일을 읽고 수정을 제안한다.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): 후보를 왜 버렸는지, seam을 왜 골랐는지 기록한다.
