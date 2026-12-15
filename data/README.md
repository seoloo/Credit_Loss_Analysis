<!-- ▼▼▼ 작성 가이드 시작: 본문을 다 쓰면 여기부터 '작성 가이드 끝' 구분선까지 지우세요 ▼▼▼ -->

## 작성 가이드: 데이터 안내

이 레포를 처음 받은 사람이 데이터를 똑같이 준비할 수 있게 하는 문서다. 데이터를 내려받은 날 바로 쓴다.

- 출처 페이지 주소, 내려받은 날짜, 파일 이름을 쓴다.
- 로그인이나 대회 참가 동의가 필요하면 그 사실을 쓴다.
- 이용 조건(재배포 가능 여부)을 확인했으면 한 줄로 적는다.

좋은 예

| 폴더 | 출처 | 받는 법 |
|---|---|---|
| `raw/part1/` | Kaggle Home Credit Default Risk 대회 페이지 | 대회 규칙에 동의한 뒤 Data 탭에서 전체 내려받기. 2027-01-05에 받음. 압축을 풀어 CSV 10개를 이 폴더에 둠 |

고칠 예: Kaggle에서 다운로드

<!-- ▲▲▲ 작성 가이드 끝 ▲▲▲ -->

--------------------------------------------------------------------------------

# 데이터

원본 데이터는 이용 조건 때문에 레포에 포함하지 않음. 아래 방법으로 내려받아 이 폴더에 두면 노트북 · 쿼리가 그대로 실행됨.

| 폴더 | 내용 | 출처 | 내려받는 방법 |
|---|---|---|---|
| `raw/part1/` | 1부 대출 데이터 | (데이터 선택 후 기입) | (기입 예정) |
| `raw/part2/` | 2부 신용공여 · 증시자금 통계 | 금융투자협회 종합통계(FreeSIS) | (기입 예정) |
| `processed/` | 정리한 중간 결과 | 이 레포의 쿼리 · 노트북으로 생성 | - |

`raw/`, `processed/`와 데이터 파일(csv, xlsx, parquet)은 `.gitignore`로 커밋에서 제외됨.

## 로컬 DB 실행

필요 사항: Docker Desktop

1. 접속 정보 파일을 만들고 비밀번호를 변경
    `Copy-Item .env.example .env`
2. DB 실행
    `docker compose up -d`
3. 상태 확인. STATUS에 healthy가 보이면 준비 완료
    `docker ps`
4. 접속 확인.
    `docker exec -it credit-loss-db psql -U manager -d credit_loss -c "select version();"`

- DBeaver나 Python에서는 localhost:5432, 사용자와 DB 이름은 .env 값으로 접속
- Docker 종료: `docker compose down`. 적재한 테이블은 pgdata 볼륨에 남음
- 가상화 종료: `wsl --shutdown`
- 테이블까지 지우고 처음부터: `docker compose down -v`
- `raw/` 폴더는 컨테이너 안 `/data/raw`에 읽기 전용으로 연결됨. csv 적재(`COPY`)에 사용
