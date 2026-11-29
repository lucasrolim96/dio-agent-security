"""Versão corrigida do laboratório, usando parâmetros SQL."""

import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
    connection.executemany(
        "INSERT INTO users VALUES (?, ?)",
        [("alice", "correct-horse"), ("bob", "another-password")],
    )
    return connection


def login(connection, username, password):
    # Os valores são enviados separadamente; não viram parte da instrução SQL.
    query = "SELECT username FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchone()


if __name__ == "__main__":
    db = create_database()
    username = input("Usuário: ")
    password = input("Senha: ")
    print("Login aceito" if login(db, username, password) else "Login recusado")

