"""1부 원본 CSV를 PostgreSQL raw 스키마에 적재한다.

사용법: docker compose up -d 후 python scripts/load_csv.py
"""

import os
import sys
from pathlib import Path

import pandas as pd
import psycopg
from dotenv import load_dotenv
from psycopg import sql

REPO_ROOT = Path(__file__).resolve().parents[1]
LOCAL_DIR = REPO_ROOT / "data" / "raw" / "part1"
# COPY FROM은 DB 서버가 파일을 읽으므로 컨테이너 쪽 경로를 쓴다 (compose.yaml 볼륨).
SERVER_DIR = "/data/raw/part1"

SCHEMA = "raw"
TABLES = [
    ("application_train", "application_train.csv"),
    ("bureau", "bureau.csv"),
]

INT4_MIN, INT4_MAX = -(2**31), 2**31 - 1


def pg_type(series: pd.Series) -> str:
    """pandas dtype을 PostgreSQL 타입으로 바꾼다."""
    if pd.api.types.is_integer_dtype(series):
        if series.min() >= INT4_MIN and series.max() <= INT4_MAX:
            return "INTEGER"
        return "BIGINT"
    # 결측이 있는 정수 열도 여기로 온다. CSV 값이 "1.0" 형태라 INTEGER로는 COPY가 실패한다.
    if pd.api.types.is_float_dtype(series):
        return "DOUBLE PRECISION"
    return "TEXT"


def connect() -> psycopg.Connection:
    """.env의 접속 정보로 PostgreSQL에 연결한다."""
    load_dotenv(REPO_ROOT / ".env")
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ["POSTGRES_DB"],
    )


def load_table(conn: psycopg.Connection, table: str, filename: str) -> None:
    """CSV 하나를 raw.<table>로 적재하고 행 수를 검증한다."""
    path = LOCAL_DIR / filename
    if not path.exists():
        sys.exit(f"파일이 없음: {path}. data/README.md 참고")

    # 일부만 읽으면 뒤쪽에만 있는 결측이나 소수를 놓쳐 타입이 틀릴 수 있어 전체를 읽는다.
    df = pd.read_csv(path)
    # 소문자로 바꿔 SQL에서 따옴표 없이 쓸 수 있게 한다.
    columns = [(col.lower(), pg_type(df[col])) for col in df.columns]

    target = sql.Identifier(SCHEMA, table)
    column_defs = sql.SQL(", ").join(
        sql.SQL("{} {}").format(sql.Identifier(name), sql.SQL(typ))
        for name, typ in columns
    )
    column_list = sql.SQL(", ").join(sql.Identifier(name) for name, _ in columns)

    with conn.cursor() as cur:
        # 다시 실행해도 같은 결과가 나오도록 매번 새로 만든다.
        cur.execute(sql.SQL("DROP TABLE IF EXISTS {}").format(target))
        cur.execute(sql.SQL("CREATE TABLE {} ({})").format(target, column_defs))
        cur.execute(
            sql.SQL(
                "COPY {} ({}) FROM {} WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')"
            ).format(target, column_list, sql.Literal(f"{SERVER_DIR}/{filename}"))
        )
        cur.execute(sql.SQL("SELECT count(*) FROM {}").format(target))
        db_rows = cur.fetchone()[0]

    if db_rows != len(df):
        raise RuntimeError(f"{table}: CSV {len(df):,}행, 테이블 {db_rows:,}행으로 다름")

    type_counts = pd.Series([typ for _, typ in columns]).value_counts().to_dict()
    print(f"{SCHEMA}.{table}: {db_rows:,}행, 열 타입 {type_counts}")


def main() -> None:
    """raw 스키마를 만들고 TABLES의 CSV를 차례로 적재한다."""
    # 두 테이블을 한 트랜잭션으로 묶어 하나라도 실패하면 모두 롤백한다.
    with connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                sql.SQL("CREATE SCHEMA IF NOT EXISTS {}").format(sql.Identifier(SCHEMA))
            )
        for table, filename in TABLES:
            load_table(conn, table, filename)


if __name__ == "__main__":
    main()
