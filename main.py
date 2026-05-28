from flask import Flask, render_template, session, redirect, request
import psycopg2
import os

def get_conn():
    return psycopg2.connect(os.environ["DATABASE_URL"])


app = Flask(__name__)
app.secret_key = "dasmostsecretkey101"

PASSWORD = "boberkurva"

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

    conn = get_conn()
    cur = conn.cursor()

    # SAVE
    if request.method == "POST":
        content = request.form["dascontent"]

        cur.execute(
            "UPDATE notes SET content = %s WHERE id = %s",
            (content, editor_id)
        )
        conn.commit()

    # READ
    cur.execute(
        "SELECT content FROM notes WHERE id = %s",
        (editor_id,)
    )

    row = cur.fetchone()
    content = row[0] if row else ""

    conn.close()

    return render_template(
        "file.html",
        content=content,
        css_file="file.css",
        editor_id=editor_id
    )