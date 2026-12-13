"""Exemplo intencionalmente vulnerável: execute apenas em laboratório isolado."""

import sqlite3


def fazer_login(conexao, usuario, senha):
    consulta = (
        "SELECT 1 FROM usuarios WHERE username = '" + usuario
        + "' AND password = '" + senha + "' LIMIT 1"
    )
    return conexao.execute(consulta).fetchone() is not None
