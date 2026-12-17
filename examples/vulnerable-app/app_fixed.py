"""
Versao corrigida do app.py: usa consulta parametrizada em vez de concatenar
o texto do usuario na consulta SQL. Isso elimina o SQL Injection, porque o
driver do banco trata o texto do usuario sempre como dado, nunca como parte
do comando SQL.
"""
import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB_PATH = "lab.db"


def setup_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    conn.execute("DELETE FROM users")
    conn.execute("INSERT INTO users VALUES ('admin', 'supersecreta123')")
    conn.commit()
    conn.close()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # CORRIGIDO: consulta parametrizada. O "?" e um placeholder; o driver do
    # banco envia o texto do usuario como dado, nunca como parte do comando SQL.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return {"status": "ok", "message": "Bem-vindo, " + username + "!"}
    return {"status": "error", "message": "Usuario ou senha invalidos."}, 401


if __name__ == "__main__":
    setup_db()
    app.run(debug=True)
