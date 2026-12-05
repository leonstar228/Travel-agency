import math
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent
app.config["DATABASE"] = ROOT / "tours.db"
IMAGE_DIR = ROOT / "static" / "images"
PHOTOS = (
    ("carpathians.jpg", "Зелені хребти Карпат"),
    ("zakynthos.jpg", "Білі скелі та бірюзове море Закінтоса"),
    ("lisbon.jpg", "Жовтий трамвай на вулиці Лісабона"),
    ("dolomites.jpg", "Озеро Браєс у Доломітах"),
    ("cappadocia.jpg", "Повітряні кулі над Каппадокією"),
    ("dubrovnik.jpg", "Старе місто Дубровника на березі Адріатики"),
)


def connect_db():
    connection = sqlite3.connect(app.config["DATABASE"])
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with closing(connect_db()) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tours (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                price REAL NOT NULL CHECK (price > 0),
                image TEXT
            )
        """)
        connection.commit()


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/tours")
def tours():
    with closing(connect_db()) as connection:
        rows = connection.execute("SELECT * FROM tours ORDER BY id").fetchall()
    return render_template("tours.html", tours=rows)


@app.route("/add_tour", methods=["GET", "POST"])
def add_tour():
    values = {key: request.form.get(key, "").strip()
              for key in ("title", "description", "price", "image")}
    error = ""
    if request.method == "POST":
        try:
            price = float(values["price"])
        except ValueError:
            price = 0

        image = values["image"]
        if not values["title"] or len(values["title"]) > 120:
            error = "Введіть назву туру завдовжки до 120 символів."
        elif not math.isfinite(price) or price < 0.01:
            error = "Введіть додатну ціну (від 0,01 грн)."
        elif len(values["description"]) > 1500:
            error = "Скоротіть опис до 1500 символів."
        elif image and (
            not re.fullmatch(r"[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp)", image, re.IGNORECASE)
            or not (IMAGE_DIR / image).is_file()
        ):
            error = "Вкажіть назву наявного фото з папки static/images."
        else:
            with closing(connect_db()) as connection:
                connection.execute(
                    "INSERT INTO tours (title, description, price, image) VALUES (?, ?, ?, ?)",
                    (values["title"], values["description"], price, image),
                )
                connection.commit()
            return redirect(url_for("tours"))

    return render_template("add_tour.html", values=values, error=error, photos=PHOTOS), (
        400 if error else 200
    )


@app.route("/gallery")
def gallery():
    return render_template("gallery.html", photos=PHOTOS)


@app.route("/contacts")
def contacts():
    return render_template("contacts.html")


init_db()

if __name__ == "__main__":
    app.run(debug=True)
