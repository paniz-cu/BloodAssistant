import sqlite3
from datetime import datetime

DB_PATH = "blood_assistant.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            health_score REAL,
            user_name TEXT,
            user_age INTEGER,
            user_gender TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS report_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_id INTEGER NOT NULL,
            test_name TEXT NOT NULL,
            value TEXT,
            unit TEXT,
            normal_low TEXT,
            normal_high TEXT,
            status TEXT,
            summary TEXT,
            tips TEXT,
            FOREIGN KEY(report_id) REFERENCES reports(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def save_report(result: dict):
    conn = get_connection()
    cursor = conn.cursor()

    user = result.get("user", {})
    items = result.get("items", [])

    cursor.execute("""
        INSERT INTO reports (
            created_at,
            health_score,
            user_name,
            user_age,
            user_gender
        ) VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().isoformat(timespec="seconds"),
        result.get("health_score"),
        user.get("name"),
        user.get("age"),
        user.get("gender")
    ))

    report_id = cursor.lastrowid

    for item in items:
        cursor.execute("""
            INSERT INTO report_items (
                report_id,
                test_name,
                value,
                unit,
                normal_low,
                normal_high,
                status,
                summary,
                tips
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            report_id,
            item.get("test", ""),
            str(item.get("value", "")),
            item.get("unit", ""),
            str(item.get("normal_low", "")),
            str(item.get("normal_high", "")),
            item.get("status", ""),
            item.get("summary", ""),
            item.get("tips", "")
        ))

    conn.commit()
    conn.close()


def get_reports():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, created_at, health_score, user_name, user_age, user_gender
        FROM reports
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_report_items(report_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT test_name, value, unit, normal_low, normal_high, status, summary, tips
        FROM report_items
        WHERE report_id = ?
        ORDER BY id ASC
    """, (report_id,))

    rows = cursor.fetchall()
    conn.close()
    return rows
