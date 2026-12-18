from flask import Flask,request,render_template
import mysql.connector

# conn=mysql.connector.connect(
#     host='localhost',
#     user='root',
#     password='Jani@249',
#     database='flaskonlinebatch'
# )
def get_connection():
    conn=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Pavani@123',
        database='flaskonlinebatch')
    return conn

app=Flask(__name__)

@app.route('/') # http://127.0.0.1:5000/
def Home():
    return render_template('register.html')

# api for creating new student

@app.route('/students',methods=['POST'])
def create_student():
    name=request.form['sname']
    age=request.form['sage']
    marks=request.form['smarks']
    city=request.form['scity']
    # get db connection
    db=get_connection()
    # create cursor object
    cursor=db.cursor()
    # execute the quary
    query="insert into student(name,age,marks,city) values(%s,%s,%s,%s)"
    cursor.execute(query,(name,age,marks,city))
    db.commit()
    db.close()
    return {"message":"Student registered successfully.."}

# api for retrive the data from db

@app.route('/students',methods=['GET'])
def get_students():
    # get db connection
    db=get_connection()
    # create cursor object
    cursor=db.cursor(dictionary=True)
    # execute sql query
    cursor.execute("select * from student")
    #fetch records 
    students=cursor.fetchall()
    cursor.close()
    db.close()
    return students

# api for retrive student record by id
@app.route('/students/<sid>')
def get_student(sid):
    db=get_connection()
    cursor=db.cursor(dictionary=True)
    cursor.execute("select * from student where id=%s",(sid,))
    student=cursor.fetchone()
    cursor.close()
    db.close()
    if not student:
        return {"message":f"student id {sid} is not found"}
    return student


app.run(debug=True)