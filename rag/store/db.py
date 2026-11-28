import psycopg
from pgvector.psycopg import register_vector

from config import settings


def get_conn() -> psycopg.Connection:
    conn = psycopg.connect(
        host=settings.postgres_host,
        port=settings.postgres_port,
        dbname=settings.postgres_db,
        user=settings.postgres_user,
        password=settings.postgres_password.get_secret_value(),
    )
    register_vector(conn)
    return conn