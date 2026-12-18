from flask import Flask

import mysql.connector

app=Flask(__name__)

conn=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Pavani@123',
    database="flaskonlinebatch"
)

@app.route('/connection')
def Connectioncheck():
    return "Connection Established successfully...."

app.run(debug=True)