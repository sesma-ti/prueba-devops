import os

from flask import Flask
from psycopg_pool import ConnectionPool

app = Flask(__name__)
pool = ConnectionPool(
    kwargs={
        "host": os.environ["DB_HOST"],
        "user": "postgres",
        "password": os.environ["DB_PASSWORD"],
    },
    min_size=1,
    max_size=5,
    open=True,
)

@app.get("/")
def index():
    with pool.connection() as conn:
        version = conn.execute("SELECT version()").fetchone()[0]
    return f"Conectado a: {version}"

@app.get("/health")
def health():
    return "ok"

@app.get("/user")
def health():
    return "get all users"

app.run(host="0.0.0.0", port=5000)