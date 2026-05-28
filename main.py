from flask import Flask, render_template, session, redirect, request
import sqlite3

DB = "ideafile.db"

app = Flask(__name__)
app.secret_key = "dasmostsecretkey101"

PASSWORD = "boberkurva"

#DB CREATE BS

def init_db():
    connection = sqlite3.connect(DB)
    cur = connection.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY,
        content TEXT
        )
    """)
    for i in range(1, 4):
        cur.execute(
            "INSERT OR IGNORE INTO notes (id, content) VALUES (?, '')",
            (i,)
        )
    connection.commit()

init_db()

#HOME

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        password = request.form["password"]

        if password == PASSWORD:
            session["in"] = True
            return redirect("editor/1")
    return render_template("home.html", css_file="home.css")

#EDITOR

@app.route("/editor/<int:editor_id>", methods=["GET", "POST"])
def editor(editor_id):

    if not session.get("in"):
        return redirect("/")

    if editor_id not in [1, 2, 3]:
        return "Invalid editor"

    connection = sqlite3.connect(DB)
    cur = connection.cursor()

    if request.method == "POST":
        content = request.form["dascontent"]

        cur.execute(
            "UPDATE notes SET content = ? WHERE id = ?",
            (content, editor_id)
        )

        connection.commit()

    cur.execute(
        "SELECT content FROM notes WHERE id = ?",
        (editor_id,)
    )

    row = cur.fetchone()
    content = row[0] if row else ""

    connection.close()

    return render_template(
        "file.html",
        content=content,
        css_file="file.css",
        editor_id=editor_id
    )
if __name__ == "__main__":
    app.run(debug=True)