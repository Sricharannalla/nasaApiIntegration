from flask import Flask, render_template, request
import requests   
import sqlite3


app = Flask(__name__)


API_KEY = "abCBR9h0h7Ba7OzmDmLWFXfAaNsVLc2uLcFNdcjV"  
BASE_URL = "https://api.nasa.gov/planetary/apod"


def init_db():
    conn = sqlite3.connect("nasa.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS apod (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            url TEXT,
            explanation TEXT,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

def get_apod(date=None):
    params = {"api_key": API_KEY}
    if date:
        params["date"] = date
    response = requests.get(BASE_URL, params=params)   
    return response.json()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":  
        date = request.form.get("date")
        data = get_apod(date)

        conn = sqlite3.connect("nasa.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO apod (title, url, explanation, date) VALUES (?, ?, ?, ?)",
                    (data["title"], data["url"], data["explanation"], data["date"]))
        conn.commit()
        conn.close()

        return render_template("index.html", apod=data)

    return render_template("index.html", apod=None)


@app.route("/history")
def history():
    conn = sqlite3.connect("nasa.db")
    cur = conn.cursor()
    cur.execute("SELECT title, url, explanation, date FROM apod ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return render_template("history.html", records=rows)

if __name__ == "__main__":
    app.run(debug=True)
