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

    # VULNERAVEL: a consulta e montada concatenando o texto digitado pela pessoa.
    # Isso permite SQL Injection, porque o texto do usuario vira parte do comando SQL.
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        return {"status": "ok", "message": "Bem-vindo, " + username + "!"}
    return {"status": "error", "message": "Usuario ou senha invalidos."}, 401


if __name__ == "__main__":
    setup_db()
    app.run(debug=True)
