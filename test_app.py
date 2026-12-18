"""Regressão local do fluxo de login e do contrato de parâmetros."""

import sqlite3
import unittest
from unittest.mock import Mock

from app import autenticar, preparar_banco


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.banco = sqlite3.connect(":memory:")
        self.addCleanup(self.banco.close)
        preparar_banco(self.banco, "D'Ávila", "senha-ficticia")

    def test_aceita_conta_com_apostrofo_e_senha_correta(self):
        self.assertTrue(autenticar(self.banco, "D'Ávila", "senha-ficticia"))

    def test_recusa_senha_incorreta(self):
        self.assertFalse(autenticar(self.banco, "D'Ávila", "senha-diferente"))

    def test_recusa_usuario_desconhecido(self):
        self.assertFalse(autenticar(self.banco, "Pessoa", "senha-ficticia"))

    def test_entrega_sql_fixo_e_nome_separado_ao_driver(self):
        banco = Mock()
        banco.execute.return_value.fetchone.return_value = None
        autenticar(banco, "D'Ávila", "senha-ficticia")
        banco.execute.assert_called_once_with(
            "SELECT sal, resumo FROM usuarios WHERE nome = ?", ("D'Ávila",)
        )


if __name__ == "__main__":
    unittest.main()
