from pathlib import Path

from store.db import get_conn

SCHEMA = Path(__file__).parent / "schema.sql"


def main() -> None:
    with get_conn() as conn:
        conn.execute(SCHEMA.read_text(encoding="utf-8"))
    print("schema applied")


if __name__ == "__main__":
    main()