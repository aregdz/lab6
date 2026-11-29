"""Безопасная версия учебного модуля после SAST-анализа."""
import os
import sqlite3


def find_user(connection: sqlite3.Connection, user_id: str):
    """Параметризованный SQL-запрос исключает вставку ввода в SQL-код."""
    query = "SELECT id, username FROM users WHERE id = ?"
    return connection.execute(query, (user_id,)).fetchall()


def get_api_password() -> str:
    """Секрет читается из окружения, а не хранится в исходном коде."""
    return os.environ.get("DEMO_API_PASSWORD", "")
