
import sqlite3


conexao = sqlite3.connect("usuarios.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    senha TEXT NOT NULL
)
""")


cursor.execute("""
INSERT OR IGNORE INTO usuarios (id, usuario, senha)
VALUES (1, 'admin', '123456')
""")

conexao.commit()


def login(usuario, senha):
    consulta = f"""
    SELECT * FROM usuarios
    WHERE usuario = '{usuario}' AND senha = '{senha}'
    """

    print("\nConsulta executada:")
    print(consulta)

    cursor.execute(consulta)
    resultado = cursor.fetchone()

    if resultado:
        print("\nLogin realizado com sucesso!")
    else:
        print("\nUsuário ou senha incorretos.")


print("=== SISTEMA DE LOGIN ===")

usuario = input("Usuário: ")
senha = input("Senha: ")

login(usuario, senha)

conexao.close()
