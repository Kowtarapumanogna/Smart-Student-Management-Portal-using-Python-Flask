from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database Creation
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        course TEXT,
        marks INTEGER
    )
    ''')

    conn.commit()
    conn.close()

init_db()

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Add Student
@app.route('/add', methods=['GET','POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        course = request.form['course']
        marks = request.form['marks']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students(name,email,course,marks) VALUES(?,?,?,?)",
            (name,email,course,marks)
        )

        conn.commit()
        conn.close()

        return redirect('/students')

    return render_template('add_student.html')

# View Students
@app.route('/students')
def students():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    conn.close()

    return render_template(
        'view_students.html',
        students=data
    )

if __name__ == '__main__':
    app.run(debug=True)