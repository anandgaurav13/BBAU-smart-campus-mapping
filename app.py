from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create DB
def init_db():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']   # IMPORTANT

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            if role == "admin":
                return redirect('/admin')
            else:
                return redirect('/student')
        else:
            return "Invalid Login"

    return render_template('login.html')


@app.route('/search', methods=['POST'])
def search():
    query = request.form['query'].lower()

    if "library" in query:
        result = "Central Library is near Academic Block"
    elif "hostel" in query:
        result = "Hostels are near the main gate"
    elif "cse" in query or "computer" in query:
        result = "CSE Department is in Engineering Block"
    else:
        result = "No result found"

    return render_template("result.html", result=result)


@app.route('/student')
def student():
    return render_template('student.html')


@app.route('/admin')
def admin():
    return render_template('admin.html')


if __name__ == '__main__':
    app.run(debug=True)