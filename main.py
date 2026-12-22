import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

load_dotenv()
app = FastAPI(title="Random Quote")


def query_one(sql):
    try:
        # Параметры PGHOST, PGDATABASE, PGUSER и PGPASSWORD читает psycopg.
        with psycopg.connect(connect_timeout=2) as connection:
            return connection.execute(sql).fetchone()
    except psycopg.Error as error:
        raise HTTPException(503, "Database unavailable") from error


@app.get("/")
def quote():
    row = query_one("SELECT quote, author FROM quotes ORDER BY random() LIMIT 1")
    if row is None:
        raise HTTPException(404, "No quotes yet")
    return {"quote": row[0], "author": row[1]}


@app.get("/health")
def health():
    if query_one("SELECT 1 FROM quotes LIMIT 1") is None:
        raise HTTPException(503, "No quotes yet")
    return {"status": "ok", "postgres": "connected"}
