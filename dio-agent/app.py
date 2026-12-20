import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from getpass import getpass

DB_PATH = "usuarios_seguro.db"
ITERATIONS = 600_000
SALT_SIZE = 16


def conectar():
        return sqlite3.connect(DB_PATH)


def inicializar_banco():
        with closing(conectar()) as conexao:
            with conexao:
                conexao.execute("""
                    CREATE TABLE IF NOT EXISTS usuarios (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        usuario TEXT NOT NULL UNIQUE,
                        salt BLOB NOT NULL,
                        senha_hash BLOB NOT NULL
                    )
                """)


def derivar_hash(senha, salt):
        return hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            salt,
            ITERATIONS,
        )


def criar_usuario(usuario, senha):
        usuario = usuario.strip()
        if not usuario or len(senha) < 9:
            return False

        salt = secrets.token_bytes(SALT_SIZE)
        senha_hash = derivar_hash(senha, salt)

        try:
            with closing(conectar()) as conexao:
                with conexao:
                    conexao.execute(
                        """
                        INSERT INTO usuarios (usuario, salt, senha_hash)
                        VALUES (?, ?, ?)
                        """,
                        (usuario, salt, senha_hash),
                    )
            return True
        except sqlite3.IntegrityError:
            return False


def precisa_criar_usuario():
        with closing(conectar()) as conexao:
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios LIMIT 1"
            ).fetchone()
        return resultado is None


def login(usuario, senha):
        usuario = usuario.strip()

        with closing(conectar()) as conexao:
            resultado = conexao.execute(
                """
                SELECT salt, senha_hash
                FROM usuarios
                WHERE usuario = ?
                """,
                (usuario,),
            ).fetchone()

        if resultado is None:
            return False

        salt, hash_armazenado = resultado
        hash_informado = derivar_hash(senha, salt)
        return hmac.compare_digest(hash_informado, hash_armazenado)


def configurar_primeiro_usuario():
        print("Nenhuma conta cadastrada. Crie a conta inicial.")
        usuario = input("Novo usuário: ").strip()
        senha = getpass("Nova senha (mínimo de 9 caracteres): ")
        confirmacao = getpass("Confirme a senha: ")

        if senha != confirmacao:
            print("As senhas não coincidem.")
            return False

        if not criar_usuario(usuario, senha):
            print("Não foi possível criar a conta. Verifique os dados.")
            return False

        return True


def main():
        inicializar_banco()

        if precisa_criar_usuario() and not configurar_primeiro_usuario():
            return

        print("=== SISTEMA DE LOGIN ===")
        usuario = input("Usuário: ")
        senha = getpass("Senha: ")

        if login(usuario, senha):
            print("Login realizado com sucesso!")
        else:
            print("Usuário ou senha incorretos.")


if __name__ == "__main__":
    main()