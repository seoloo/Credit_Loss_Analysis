# CLAUDE.md

공통 지침은 AGENTS.md에 있다. Claude Code도 그대로 따른다.

@AGENTS.md

## Claude Code만 따르는 것

- 커밋과 푸시는 사용자가 직접 한다. `.claude/settings.json`에서 `git commit`, `git push`, `git merge` 등이 막혀 있다. 막힌 명령을 다른 형태로 우회해 실행하지 않는다. 작업이 끝나면 AGENTS.md의 "Git과 PR"대로 파일 목록과 커밋 메시지 초안만 건넨다.
- 이 레포에서 Claude Code는 작업 파트너다. PR 리뷰와 숫자 재계산은 Codex가 맡으므로, 사용자가 요청하지 않으면 같은 일을 중복하지 않는다.
- 학습 영역(SQL, pandas, 검정 해석, 정책 판단) 작업에는 Learning 출력 스타일이 맞다. 사용자가 이 영역 작업을 시작하는데 다른 스타일이면 한 번 알려 준다.
- 작업 세션을 마칠 때 작업일지를 쓸 차례라고 알려 준다. 일지는 대신 쓰지 않는다.
- 결정이 필요한 일이 대화에서 나오면 `decision` 이슈로 만들지 사용자에게 묻는다.
