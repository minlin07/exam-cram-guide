# Exam Cram Guide · v1.0.0

시험 직전, 처음 배우는 학생이 전체 개념을 빠르게 읽고 마지막 세 쪽으로 재확인할 수 있는 PDF를 제작하는 Agent Skill. 기존 `exam-study-guide`의 전체 참고서와는 별도 스킬이다. 실제 15쪽 벼락치기 참고서의 디자인과 정렬을 기반으로 일반화했으며 원본 강의 내용은 포함하지 않는다.

## 구성 (14–17쪽, 기본 15쪽)

| 구분 | 페이지 수 |
|---|---:|
| 표지 | 1 |
| 전체 흐름·학습 안내 | 1 |
| 개념 스피드 1회독 | 9–12 (기본 10) |
| 시험 직전 키워드 | 3 고정 |

예상 문제, 정답, 해설 문제집, 별도 부록은 제외한다. 키워드 암기표는 관계·정의·차이·순서를 함께 제공한다. 유인물과 전사본이 있으면 대조하고, 완성 참고서만 있으면 그 범위에서 작업한다.

## 설치

압축을 풀어 스킬 폴더 전체를 Agent Skills를 지원하는 에이전트의 스킬 디렉터리에 복사한다. 예: Codex의 사용자 스킬 경로 `~/.agents/skills/` (환경별 설치 규칙 확인).

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills"
Copy-Item -Recurse -Force ./exam-cram-guide "$HOME/.agents/skills/"
```

새 세션에서 `$exam-cram-guide`로 호출한다. 설치 자체는 이 패키지가 자동으로 실행하지 않는다.

사용 예: “첨부한 완전확장판을 바탕으로 $exam-cram-guide를 사용해서 벼락치기 PDF를 만들어. 시험 범위의 핵심 용어와 교수님 사례를 살리고, 15쪽 기본 구성을 적용해.”

## 렌더링

Python 3.10+ 및 WeasyPrint의 시스템 의존성(Pango, 폰트 등)이 필요하다. 한국어 글꼴은 나눔고딕 또는 Noto Sans CJK KR을 별도 설치한다. 폰트 파일은 배포하지 않는다. `examples/sample.json`은 가상 디자인 시연용이며 실제 시험 교재가 아니다.

```sh
python -m pip install -r requirements.txt
python scripts/render.py examples/sample.json preview.pdf --html preview.html
python scripts/check_pdf.py preview.pdf
```

새 교재는 JSON 예제를 복사하고 내용을 전부 교체한다. `concepts` 9–12개, `reviews` 3개, `route.groups`는 개념 페이지의 1부터 시작하는 연속 인덱스. 렌더러가 실제 인쇄 페이지 번호로 변환한다. `**키워드**`는 강조, `theme`은 a/b/c/d 중 하나. 리뷰 `dense: true`는 마지막 세 쪽에서만 약간 더 조밀한 글자 크기를 사용한다. 본문은 임의의 HTML을 입력하지 않는다. 출력 페이지 수가 계획과 다르면 렌더러가 실패 상태로 종료한다. 실패한 PDF는 제출하지 않는다.

자동 검수는 PDF 구조만 확인한다. 실제 페이지 렌더링과 원문 대조는 필수. 14–17쪽에 맞추려다 중요한 정보가 누락될 경우 최종 답변에 명시한다.

## 파일

- `SKILL.md`: 에이전트 지침과 제작 순서
- `references/editorial.md`: 출처 대조, 우선순위, 페이지 예산
- `references/design-and-layout.md`: 디자인 및 가독성 기준
- `assets/cram.css`: 실제 A4 스타일
- `scripts/render.py`: JSON → PDF, 페이지 초과 검사
- `scripts/check_pdf.py`: 구조·페이지·북마크 검수
- `examples/sample.json`: 15쪽 가상 예제

## GitHub

원본 강의·전사·개인정보를 포함하지 않고 패키지 자체만 저장소에 등록할 수 있다. 예: `git init -b main`, `git add .`, `git commit -m "Add exam cram guide v1.0.0"`, 이후 본인 인증된 GitHub CLI에서 `gh repo create exam-cram-guide --private --source=. --remote=origin --push`.
