from flask import Flask, render_template,request
import sqlite3

app = Flask(__name__)
def create_table():
    conn = sqlite3.connect("student_fixed.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    mobile TEXT,
    age INTEGER,
    gender TEXT,
    course TEXT ,
    address TEXT
    )
""")

    conn.commit()
    conn.close()
    


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name")
    email =request.form.get("email")
    mobile = request.form.get("mobile")
    age = request.form.get("age")
    gender = request.form.get("gender")
    course = request.form.get("course")
    address = request.form.get("address")

    conn = sqlite3.connect("student_fixed.db")
    cursor = conn.cursor()

    cursor.execute("""
      INSERT INTO students
      (name, email, mobile, age, gender, course, address)
      VALUES(?,?,?,?,?,?,?)
""",(name,email,mobile,age,gender,course,address))

    conn.commit()
    conn.commit()

    return render_template(
      "sucess.html",
      name=name,
      email=email,
      mobile=mobile,
      age=age,
      gender=gender,
      course=course,
      address=address
)


if __name__=="__main__":
    create_table()
    app.run(debug=True)


