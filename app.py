"""Login de laboratório com SQLite em memória e dados fictícios."""

import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from getpass import getpass


def derivar_senha(senha, sal):
    return hashlib.scrypt(senha.encode("utf-8"), salt=sal, n=2**15,
                          r=8, p=1, maxmem=64 * 1024**2, dklen=32)


def preparar_banco(banco, nome, senha):
    banco.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    sal = secrets.token_bytes(16)
    banco.execute("INSERT INTO usuarios VALUES (?, ?, ?)",
                  (nome, sal, derivar_senha(senha, sal)))


def autenticar(banco, nome, senha):
    registro = banco.execute(
        "SELECT sal, resumo FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    if registro is None:
        return False
    sal, resumo = registro
    return hmac.compare_digest(derivar_senha(senha, sal), resumo)


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as conexao:
        print("Cadastro fictício para esta sessão de laboratório.")
        preparar_banco(conexao, input("Crie um usuário: "), getpass("Crie uma senha de teste: "))
        print("Agora tente entrar com a conta cadastrada.")
        aceito = autenticar(conexao, input("Usuário: "), getpass("Senha: "))
        print("Acesso permitido." if aceito else "Acesso recusado.")
