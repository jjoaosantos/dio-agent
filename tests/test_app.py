import os
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from agent.app import fazer_login


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.original_directory = Path.cwd()
        self.temp_directory = tempfile.TemporaryDirectory()
        os.chdir(self.temp_directory.name)

        with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
            with conexao:
                conexao.execute(
                    "CREATE TABLE usuarios (username TEXT, password TEXT)"
                )
                conexao.execute(
                    "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                    ("admin", "senha-segura"),
                )

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temp_directory.cleanup()

    def test_fazer_login_accepts_matching_credentials(self):
        self.assertEqual(
            fazer_login("admin", "senha-segura"), "Acesso Permitido!"
        )

    def test_fazer_login_rejects_sql_injection(self):
        self.assertEqual(
            fazer_login("admin' --", "senha-incorreta"), "Acesso Negado!"
        )


if __name__ == "__main__":
    unittest.main()
