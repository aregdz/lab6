"""Учебный пример: преднамеренно небезопасная версия для SAST.

Здесь нет настоящих паролей и нет подключения к внешним сервисам.
"""
import sqlite3

DEMO_PASSWORD = "fake_password_only_for_training"


def find_user(connection: sqlite3.Connection, user_id: str):
    """Небезопасный SQL-запрос: данные пользователя вставляются в строку."""
    query = f"SELECT id, username FROM users WHERE id = {user_id}"
    return connection.execute(query).fetchall()
