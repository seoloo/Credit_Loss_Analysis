# 하네스

AI 에이전트와 사람이 같은 규칙 안에서 일하도록 만든 장치들이다. 지침은 에이전트가 놓칠 수 있으므로, 꼭 지켜야 하는 규칙은 실행 자체를 막는 층에도 둔다.

| 층 | 파일 · 위치 | 하는 일 | 적용 대상 |
|---|---|---|---|
| 지침 | `AGENTS.md`, `CLAUDE.md` | 역할, 학습 영역, 문서 규칙, 분석 원칙, 커밋 금지 | Codex, Claude Code |
| 권한 | `.claude/settings.json` | 커밋, 푸시, 병합 명령 차단. 원본 데이터 수정과 `.env` 읽기 차단. 브랜치 전환, PR · 이슈 생성은 확인 후 실행 | Claude Code |
| 커밋 전 검사 | `.pre-commit-config.yaml`, `.sqlfluff` | `main` 직접 커밋, 큰 파일, 데이터 파일, 비밀값 차단. SQL · Python 검사 | 사람, 모든 에이전트 |
| 원격 검사 | `.github/workflows/checks.yml` | PR마다 커밋 전 검사를 다시 돌리고, 커밋 기록 전체의 비밀값과 문서 링크를 검사 | 모두 |
| 원격 보호 | GitHub ruleset (아래 4단계) | `main`에는 PR로만 병합, 검사 통과 필수, 강제 푸시 금지 | 모두 |
| 리뷰 | Claude Code, Codex 연결 (아래 5단계) | 필요할 때 PR 리뷰. `AGENTS.md`의 Review guidelines를 따름 | Claude Code, Codex |

## 처음 설치 (한 번만)

### 1. pre-commit 설치

```powershell
python -m pip install --user pre-commit
```

### 2. 첫 커밋과 푸시

빈 레포라 첫 커밋은 `main`에 해야 한다. 3단계에서 훅을 설치하면 `main` 커밋이 막히므로 순서를 지킨다. 문서 초안을 먼저 고쳐 쓴 뒤에 해도 된다.

```powershell
git add .
```

```powershell
git commit -m "chore: 레포 구조, 문서 틀, 하네스 설정"
```

```powershell
git push -u origin main
```

### 3. 훅 설치와 첫 실행

```powershell
pre-commit install
```

```powershell
pre-commit run --all-files
```

첫 실행은 도구를 내려받느라 몇 분 걸린다. 파일을 자동으로 고친 훅(줄 끝 공백, 파일 끝 줄바꿈)이 있으면 고친 파일을 확인하고 다음 PR에 포함한다.

### 4. GitHub ruleset

레포의 Settings > Rules > Rulesets > New ruleset > New branch ruleset에서 만든다.

- Ruleset name: `main-protection`, Enforcement status: Active
- Target branches: Include default branch
- 켤 규칙
  - Restrict deletions
  - Require a pull request before merging (Required approvals는 0. 혼자 하는 프로젝트라 내 PR을 내가 승인할 수 없다)
  - Require status checks to pass: `pre-commit`, `secrets`, `links` (첫 PR에서 검사가 한 번 돌아야 목록에 나타난다)
  - Block force pushes
- Bypass list는 비워 둔다. 나도 PR로만 병합한다.

### 5. Codex 연결

ChatGPT의 Codex 설정에서 GitHub 계정을 연결하고, 이 레포의 Code review를 켠다. PR 댓글에는 `@codex review`만 쓴다. `@codex` 뒤에 다른 말을 쓰면 Codex가 작업을 시작해 브랜치에 커밋할 수 있다.

Claude Code 권한은 `.claude/settings.json`이 레포에 있으므로 따로 설치할 것이 없다.

## 평소 작업 순서

1. 이슈를 만들고 브랜치를 만든다(`git switch -c sql/7-default-rate-by-segment`).
2. 작업한다. 에이전트는 커밋하지 않고, 끝나면 커밋할 파일 목록과 메시지 초안을 준다.
3. 내가 커밋한다. pre-commit이 막거나 파일을 고치면 확인하고 다시 커밋한다.
4. 내가 푸시하고 PR을 연다. CI를 확인하고, 결과 숫자가 있는 PR이면 AI 리뷰(Claude Code나 Codex)를 받는다.
5. 내가 병합한다.

## 하네스 시험

설치를 마치면 일부러 규칙을 어겨 보고 막히는지 확인한다. 결과는 작업일지에 남긴다.

| 시험 | 기대 결과 |
|---|---|
| Claude에게 커밋하라고 요청 | 권한 설정에서 거부되고, 파일 목록과 메시지 초안만 받음 |
| `main`에서 아무 파일이나 커밋 | `no-commit-to-branch`가 막음 |
| `data/raw/test.csv`를 강제로 추가(`git add -f`)하고 커밋 | `forbid-data-files`가 막음 |
| 가짜 키가 든 파일을 커밋 | `gitleaks`가 막음 |
| `main`에 바로 푸시 | GitHub가 거부함 (4단계 이후) |

## 한계

- Claude 권한은 명령의 앞부분으로 판단한다. 같은 일을 특이한 형태로 쓰면 빠져나갈 수 있어서, 마지막 방어선은 GitHub ruleset과 CI다.
- `.claude/settings.json`은 Codex에는 적용되지 않는다. 로컬에서 Codex CLI를 쓸 때는 `AGENTS.md` 지침과 Codex의 승인 설정에 기댄다.
- pre-commit은 `git commit --no-verify`로 건너뛸 수 있다. 건너뛴 커밋도 PR의 CI에서 다시 검사한다.
