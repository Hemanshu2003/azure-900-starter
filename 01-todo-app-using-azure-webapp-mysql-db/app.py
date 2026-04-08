from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME")
    )

@app.route("/")
def index():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add_todo():
    title = request.form["title"]
    if title:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO todos (title) VALUES (%s)", (title,))
        db.commit()
        cursor.close()
        db.close()
    return redirect(url_for("index"))

@app.route("/delete/<int:id>")
def delete_todo(id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM todos WHERE id = %s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run()
