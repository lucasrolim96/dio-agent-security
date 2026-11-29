"""Demonstração local e intencionalmente vulnerável de SQL Injection.

Use apenas para estudo local. Não conecte este exemplo a dados ou serviços reais.
"""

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
    # VULNERÁVEL: dados controlados pela pessoa são concatenados na consulta.
    query = (
        "SELECT username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone()


if __name__ == "__main__":
    db = create_database()
    username = input("Usuário: ")
    password = input("Senha: ")
    print("Login aceito" if login(db, username, password) else "Login recusado")

