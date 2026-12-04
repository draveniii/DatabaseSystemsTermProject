# db.py
# Temporary database connection helper.
# Connection settings are read from db_config.json (kept out of git) so that
# passwords never end up in the repo.
import json
from pathlib import Path

import mysql.connector # type: ignore

CONFIG_FILE = Path(__file__).resolve().with_name("db_config.json")

# One shared connection for the whole app, opened the first time it's needed
_connection = None


def get_connection():
    global _connection
    if _connection is None or not _connection.is_connected():
        with open(CONFIG_FILE) as f:
            config = json.load(f)
        _connection = mysql.connector.connect(**config)
    return _connection


# Runs a SELECT and returns the rows as a list of dicts, e.g. row["name"]
def fetch(sql, params=()):
    cursor = get_connection().cursor(dictionary=True)
    try:
        cursor.execute(sql, params)
        return cursor.fetchall()
    finally:
        cursor.close()


# Runs an INSERT/UPDATE/DELETE and commits it (mysql-connector doesn't auto-commit)
def execute(sql, params=()):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        print("Executing")
        cursor.execute(sql, params)
        conn.commit()
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        cursor.close()


def close():
    global _connection
    if _connection is not None and _connection.is_connected():
        _connection.close()
    _connection = None


# Quick test: python db.py
if __name__ == "__main__":
    print(fetch("SELECT * FROM Club"))
    close()
