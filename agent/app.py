import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    # Parâmetros mantêm as credenciais como dados, não como parte do SQL.
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios "
            "WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado!"