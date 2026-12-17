from fastapi import FastAPI

import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"), interpolate=False)

app = FastAPI()

@app.get("/health")
def verificar_api() -> dict[str, str]:
    return {"status": "API is healthy"}

@app.get("/health/db")
def verificar_banco() -> dict[str, str]:
    with psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname="korezy",
        user="korezy_app",
        password=os.environ["KOREZY_DB_PASSWORD"],
        connect_timeout=3,
    ) as conexao:
        conexao.execute("SELECT 1")

    return {"database": "Database connection is healthy"}