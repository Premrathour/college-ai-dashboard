from ai_agent import generate_message
from flask import Flask, render_template, request, redirect
from sms_service import send_telegram_message
from database import conn, cursor

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add_student', methods=['POST'])
def add_student():

    student_name = request.form['student_name']
    attendance = int(request.form['attendance'])
    marks = int(request.form['marks'])
    fee_status = request.form['fee_status']

    parent_name = request.form['parent_name']
    email = request.form['email']
    phone = request.form['phone']

    parent_query = """
    INSERT INTO parents (parent_name, email, phone)
    VALUES (%s, %s, %s)
    """

    cursor.execute(parent_query, (parent_name, email, phone))
    conn.commit()

    parent_id = cursor.lastrowid

    student_query = """
    INSERT INTO students (
        student_name,
        attendance,
        marks,
        fee_status,
        parent_id
    )
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        student_query,
        (student_name, attendance, marks, fee_status, parent_id)
    )

    conn.commit()
    message = generate_message(student_name, attendance, marks, fee_status)

    print("Telegram function running")
    print(message)

    send_telegram_message(message)
    
    return redirect("/")


if __name__ == '__main__':
    app.run(debug=True)

@app.route("/")
def home():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    return render_template("index.html", students=students)



@app.route("/delete/<int:id>")
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE student_id=%s", (id,))
    conn.commit()
    return redirect("/")
    


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if request.method == "POST":
        student_name = request.form["student_name"]
        attendance = request.form["attendance"]
        marks = request.form["marks"]
        fee_status = request.form["fee_status"]

        query = """
        UPDATE students
        SET student_name=%s, attendance=%s, marks=%s, fee_status=%s
        WHERE student_id=%s
        """

        cursor.execute(query, (student_name, attendance, marks, fee_status, id))
        conn.commit()

        return redirect("/")

    cursor.execute("SELECT * FROM students WHERE student_id=%s", (id,))
    student = cursor.fetchone()

    return render_template("edit.html", student=student)