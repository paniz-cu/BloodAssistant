import sqlite3
from datetime import datetime

DB_PATH = "database/user_history.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT,
        health_score REAL,
        abnormal_count INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS report_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id INTEGER,
        test_name TEXT,
        value REAL,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_report(result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reports (created_at, health_score, abnormal_count)
    VALUES (?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        result["health_score"],
        result["abnormal_count"]
    ))

    report_id = cursor.lastrowid

    for item in result["items"]:
        cursor.execute("""
        INSERT INTO report_items (report_id, test_name, value, status)
        VALUES (?, ?, ?, ?)
        """, (
            report_id,
            item["name"],
            item["value"],
            item["status"]
        ))

    conn.commit()
    conn.close()


def get_reports():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, created_at, health_score
    FROM reports
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows
