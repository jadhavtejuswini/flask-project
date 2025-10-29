import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)  # Corrected from _name_ to __name__

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/registration")
def registration():
    return render_template("registration.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/saveform", methods=["POST"])
def saveform():
    if request.method == "POST":
        fn = request.form["Fullname"]
        em = request.form["EmailId"]
        ps = request.form["Password"]
        ct = request.form["Contact"]

        con = sqlite3.connect("miniproject.db")
        c = con.cursor()

        # Create table if not exists
        c.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Fullname TEXT,
            EmailId TEXT,
            Password TEXT,
            Contact TEXT
        )
        """)

        # Insert data into table
        c.execute("INSERT INTO student (Fullname, EmailId, Password, Contact) VALUES (?, ?, ?, ?)",
                  (fn, em, ps, ct))
        con.commit()
        con.close()

        return "Registration Successful"
    else:
        return "Failed"

@app.route("/viewdata")
def viewdata():
    con = sqlite3.connect("miniproject.db")
    c = con.cursor()
    c.execute("SELECT * FROM student ORDER BY id DESC")
    data = c.fetchall()
    con.close()
    return render_template("viewdata.html", data=data)

@app.route("/deletestudent/<int:id>")
def deletestudent(id):
    con = sqlite3.connect("miniproject.db")
    c = con.cursor()
    c.execute("DELETE FROM student WHERE id = ?", (id,))
    con.commit()
    con.close()
    return redirect(url_for("viewdata"))

if __name__ == "__main__":  # Corrected from _name_ == "_main_"
    app.run(debug=True)
