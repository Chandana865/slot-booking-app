from flask import Flask, render_template, redirect
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="slot_booking"
)

cursor = db.cursor()

@app.route("/")
def home():
    cursor.execute("SELECT * FROM slots")
    slots = cursor.fetchall()
    return render_template("index.html", slots=slots)

@app.route("/book/<int:id>")
def book_slot(id):
    cursor.execute("UPDATE slots SET status='Booked' WHERE id=%s", (id,))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)