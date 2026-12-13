<!-- ▼▼▼ 작성 가이드 시작: 본문을 다 쓰면 여기부터 '작성 가이드 끝' 구분선까지 지우세요 ▼▼▼ -->

## 작성 가이드: 0003 SQL 실행 환경

2026-12-13에 정한 "SQL은 DuckDB 대신 PostgreSQL에서 실행한다"는 결정을 기록하는 문서다. 관련 이슈는 #2.

- 배경에는 처음에 DuckDB로 적었던 사정과 다시 보게 된 계기를 쓴다.
- 이유에는 공고에서 직접 본 것을 근거로 쓴다. "공고가 PostgreSQL을 요구해서"는 확인한 사실과 다르니 피한다.
- 포기한 것에는 DuckDB에서 잃는 것과 그걸 어떻게 메우는지를 쓴다.
- 선택지와 결정 칸은 이슈 #2 내용으로 채워 두었다. 실제로 고민한 것과 다르면 고친다.

배경과 이유에 쓸 수 있는 재료 (사실 확인은 했지만 문장은 직접 쓴다)

- 처음 plan.md 6장에는 DuckDB로 적혀 있었다. 다른 DB와 비교한 기록은 없었다.
- 검색으로 본 국내 금융권 분석직 공고는 대부분 DB 이름 없이 "SQL"만 적었다. 공고 수를 센 것은 아니다.
  - 현대카드 데이터 분석 공고: "SQL 가능자". 출처: [사람인](https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=44849883)
  - 하나은행 데이터분석 공고(2021): SQL, HiveQL, SAS. 출처: [잡코리아](http://orasfile.jobkorea.co.kr/orasphoto/public/hanabank3/notice20210313.html)
  - 토스: 사내에서 Impala로 SQL을 쓰고, 채용 과정에 쿼리 테스트가 있다. 출처: [토스 Data Analyst (Compliance)](https://www.dreamworkhq.com/job/17a51238-e1f2-4801-b1c2-9d910e2263da)
  - 앤톡(핀테크): DBMS 요건에 PostgreSQL. 출처: [원티드](https://www.wanted.co.kr/wd/228879)
  - Oracle, PostgreSQL은 증권사 DB 엔지니어처럼 분석직이 아닌 공고에서 주로 보였다.
  - DuckDB를 요구한 공고는 찾지 못했다.
- 조인, 집계, 윈도 함수 같은 분석 SQL은 DuckDB와 PostgreSQL에서 문법이 거의 같다.
- DuckDB는 설치 없이 CSV를 바로 조회한다. PostgreSQL은 서버를 띄우고 테이블을 만든 뒤 적재해야 한다. 이 차이는 Docker Compose(#4)로 메운다.
- Supabase는 클라우드 PostgreSQL이라 계정이 필요하고, 무료 등급 용량 제한은 확인 필요.
- 내가 직접 찾아본 공고가 있으면 그걸 먼저 쓴다.

<!-- ▲▲▲ 작성 가이드 끝 ▲▲▲ -->

--------------------------------------------------------------------------------

# 0003. SQL 실행 환경: PostgreSQL

- 날짜: 2026-12-13
- 상태: 확정
- 관련 이슈: #2

## 배경

## 선택지

- A. DuckDB: 서버 없이 CSV 바로 조회
- B. PostgreSQL: Docker로 로컬에 띄움
- C. Supabase: 클라우드에서 운영하는 PostgreSQL

## 결정

B. PostgreSQL을 Docker Compose로 로컬에 띄워 사용 (#4)

## 이유

## 포기한 것과 보완
