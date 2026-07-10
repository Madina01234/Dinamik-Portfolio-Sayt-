from flask import Flask, render_template
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():

    connection = sqlite3.connect("portfolio.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM profile LIMIT 1")
    profile = cursor.fetchone()

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    connection.close()

    return render_template(
        "index.html",
        profile=profile,
        projects=projects
    )


@app.route("/about")
def about():

    connection = sqlite3.connect("portfolio.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM profile LIMIT 1")
    profile = cursor.fetchone()

    connection.close()

    return render_template(
        "about.html",
        profile=profile
    )


@app.route("/projects")
def projects():

    connection = sqlite3.connect("portfolio.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    connection.close()

    return render_template(
        "projects.html",
        projects=projects
    )


if __name__ == "__main__":
    app.run(debug=True)