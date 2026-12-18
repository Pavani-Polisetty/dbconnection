
import os
from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

def get_connection():
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", 4000)),
        ssl_ca=os.path.join(
            os.path.dirname(__file__), "ca.pem"
        ),
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        connection_timeout=10
    )
    return conn


@app.route('/')
def Home():
    return render_template('register.html')


# API for creating a new student
@app.route('/students', methods=['POST'])
def create_student():
    name = request.form['sname']
    age = request.form['sage']
    marks = request.form['smarks']
    city = request.form['scity']

    db = get_connection()
    cursor = db.cursor()

    try:
        query = """
            INSERT INTO student(name, age, marks, city)
            VALUES(%s, %s, %s, %s)
        """
        cursor.execute(query, (name, age, marks, city))
        db.commit()

        return {"message": "Student registered successfully!"}

    except mysql.connector.Error as e:
        db.rollback()
        return {"error": "Database operation failed"}, 500

    finally:
        cursor.close()
        db.close()


# API to retrieve all students
@app.route('/students', methods=['GET'])
def get_students():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM student")
        students = cursor.fetchall()
        return students

    finally:
        cursor.close()
        db.close()


# API to retrieve student by ID
@app.route('/students/<int:sid>', methods=['GET'])
def get_student(sid):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM student WHERE id=%s",
            (sid,)
        )
        student = cursor.fetchone()

        if not student:
            return {"message": f"Student ID {sid} not found"}, 404

        return student

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    app.run(debug=True)
