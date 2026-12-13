"""Compara os dois logins usando um banco temporário, sem rede."""

import os
import sqlite3
import sys
import tempfile
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agent"))
from app import fazer_login as login_corrigido
from login_vulneravel import fazer_login as login_vulneravel


with tempfile.TemporaryDirectory() as diretorio:
    anterior = os.getcwd()
    try:
        os.chdir(diretorio)
        with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
            conexao.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
            conexao.execute("INSERT INTO usuarios VALUES (?, ?)", ("aluna", "senha-laboratorio"))
            assert login_vulneravel(conexao, "aluna", "senha-laboratorio")
            assert login_vulneravel(conexao, "aluna' -- ", "qualquer")
            conexao.commit()
        assert login_corrigido("aluna", "senha-laboratorio") == "Acesso Permitido!"
        assert login_corrigido("aluna", "incorreta") == "Acesso Negado."
        assert login_corrigido("aluna' -- ", "qualquer") == "Acesso Negado."
        print("Login vulnerável: entrada de injeção permitiu acesso indevido.")
        print("Login parametrizado: credencial válida aceita e injeção negada.")
    finally:
        os.chdir(anterior)
