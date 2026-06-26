from flask import Flask, render_template, redirect, url_for, request, session
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, '..', 'frontend')
STATIC_DIR = os.path.join(BASE_DIR, '..', 'static')
DATABASE_PATH = os.path.join(BASE_DIR, 'students.db')

app = Flask(__name__, template_folder=TEMPLATES_DIR, static_folder=STATIC_DIR)
app.secret_key = 'dev-secret-key'


def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('username'):
        return redirect(url_for('dashboard'))

    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if username and password:
            connection = get_db_connection()
            cursor = connection.cursor()
            cursor.execute('SELECT id FROM users WHERE username = ? AND password = ?', (username, password))
            user = cursor.fetchone()
            connection.close()
            if user:
                session.clear()
                session['username'] = username
                return redirect(url_for('dashboard'))
        error = 'Invalid username or password. If you are a new student, please register first.'

    return render_template('login.html', error=error)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if session.get('username'):
        return redirect(url_for('dashboard'))

    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if not username or not password:
            error = 'Username and password are required.'
        else:
            connection = get_db_connection()
            cursor = connection.cursor()
            cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
            if cursor.fetchone():
                error = 'This username already exists. Old students should login instead.'
                connection.close()
            else:
                cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
                connection.commit()
                connection.close()
                session.clear()
                session['username'] = username
                return redirect(url_for('dashboard'))

    return render_template('register.html', error=error)


@app.route('/dashboard')
def dashboard():
    if not session.get('username'):
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])


@app.route('/students')
def students():
    if not session.get('username'):
        return redirect(url_for('login'))
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT id, username, password FROM users WHERE username = ?', (session['username'],))
    users = cursor.fetchall()
    connection.close()
    return render_template('students.html', users=users, username=session['username'])


@app.route('/delete/<int:user_id>')
def delete_user(user_id):
    if not session.get('username'):
        return redirect(url_for('login'))
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    connection.commit()
    connection.close()
    return redirect(url_for('students'))


@app.route('/student-profile')
def student_profile():
    if not session.get('username'):
        return redirect(url_for('login'))
    return render_template('student_profile.html', username=session['username'])


@app.route('/attendance')
def attendance():
    if not session.get('username'):
        return redirect(url_for('login'))
    return render_template('attendance.html', username=session['username'])


@app.route('/personal-details')
def personal_details():
    if not session.get('username'):
        return redirect(url_for('login'))
    return render_template('personal_details.html', username=session['username'])


@app.route('/marks')
def marks():
    if not session.get('username'):
        return redirect(url_for('login'))
    return render_template('marks.html', username=session['username'])


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)