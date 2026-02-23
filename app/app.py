import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

DB_PATH = os.path.join(os.path.dirname(__file__), 'forensics.db')

def get_db_connection():
    try:
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"Connection error: {e}")
        return None

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        db = get_db_connection()
        if not db:
            flash('Database connection failed.', 'danger')
            return redirect(url_for('login'))
            
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user['password'], password):
            session['username'] = username

            # Log the login event
            cursor.execute("INSERT INTO accesslogs (USER) VALUES (?)", (username,))
            db.commit()
            db.close()

            return redirect(url_for('home'))
        else:
            if db: db.close()
            flash('Invalid credentials. Please try again.', 'danger')
            return redirect(url_for('login'))
        
    return render_template('login.html')

@app.route('/logout')
def user_logout():
    if 'username' in session:
        username = session['username']

        # Update the logout time
        db = get_db_connection()
        if db:
            cursor = db.cursor()
            cursor.execute("UPDATE accesslogs SET LOGGEDOUT = CURRENT_TIMESTAMP WHERE USER = ? AND LOGGEDOUT IS NULL ORDER BY LOGGEDIN DESC LIMIT 1", (username,))
            db.commit()
            db.close()

        session.pop('username', None)
        flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        age = request.form['age']
        gender = request.form['gender']
        city = request.form['city']
        email = request.form['email']
        
        db = get_db_connection()
        if not db:
            return 'Registration Failed: Database Connection Error.'

        try:
            cursor = db.cursor()
            sql = '''INSERT INTO users (username, password, age, gender, city, email)
                     VALUES (?, ?, ?, ?, ?, ?)'''
            cursor.execute(sql, (username, generate_password_hash(password), age, gender, city, email))
            db.commit()
            db.close()
            return 'Registration Successful. <a href="/login">Login here</a>'
        except Exception as e:
            if db: db.close()
            return f'Registration Failed: {e}'
    
    return render_template('register.html')


@app.route('/home')
def home():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    else:
        flash('You need to log in first.', 'warning')
        return redirect(url_for('login'))

@app.route('/accesslogs')
def accesslogs():
    db = get_db_connection()
    if not db:
        return "Database connection failed."
    cursor = db.cursor()
    cursor.execute("SELECT USER, LOGGEDIN, LOGGEDOUT FROM accesslogs ORDER BY LOGGEDIN DESC")
    logs = cursor.fetchall()
    db.close()
    return render_template('accesslogs.html', logs=logs)

@app.route('/cases_dashboard', methods=['GET', 'POST'])
def cases_dashboard():
    db = get_db_connection()
    if not db:
        flash('Database connection failed.', 'danger')
        return redirect(url_for('home'))
        
    if request.method == 'POST':
        case_id = request.form['case_id']
        officer_id = request.form['officer_id']
        date = request.form['date']
        status = request.form['status']
        address = request.form['address']

        if not all([case_id, officer_id, date, status, address]):
            flash('All fields are required.', 'warning')
            return redirect(url_for('cases_dashboard'))

        try:
            cursor = db.cursor()
            insert_query = """
            INSERT INTO cases (CASE_ID, OFFICER_ID, DATE, STATUS, ADDRESS)
            VALUES (?, ?, ?, ?, ?)
            """
            cursor.execute(insert_query, (case_id, officer_id, date, status, address))
            db.commit()
            flash('Case added successfully!', 'success')
        except Exception as e:
            db.rollback()
            flash(f'Error adding case: {e}', 'danger')

    cursor = db.cursor()
    cursor.execute("SELECT * FROM cases")
    cases = cursor.fetchall()
    db.close()
    return render_template('cases.html', cases=cases)


@app.route('/evidence_management', methods=['GET', 'POST'])
def evidence_management():
    db = get_db_connection()
    if not db:
        flash('Database connection failed.', 'danger')
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        photo = request.files['photo'].read()
        fingerprint = request.files['fingerprint'].read()
        lab_id = request.form.get('lab_id')
        case_id = request.form.get('case_id')
        photo_date = request.form.get('photo_date')
        processing_method = request.form.get('processing_method')

        try:
            cursor = db.cursor()
            insert_query = """
            INSERT INTO evidence (PHOTO, FINGERPRINT, LAB_ID, CASE_ID, PHOTO_DATE, PROCESSING_METHOD)
            VALUES (?, ?, ?, ?, ?, ?)
            """
            cursor.execute(insert_query, (sqlite3.Binary(photo), sqlite3.Binary(fingerprint), lab_id, case_id, photo_date, processing_method))
            db.commit()
            flash('Evidence added successfully!', 'success')
        except Exception as e:
            db.rollback()
            flash(f'Error adding evidence: {e}', 'danger')
    
    cursor = db.cursor()
    cursor.execute("SELECT * FROM evidence")
    evidence = cursor.fetchall()
    db.close()
    return render_template('evidence_management.html', evidence=evidence)

@app.route('/lab_information')
def lab_information():
    return render_template('lab_information.html')

@app.route('/officer_management')
def officer_management():
    db = get_db_connection()
    if not db:
        flash('Database connection failed.', 'danger')
        return redirect(url_for('home'))
        
    cursor = db.cursor()
    cursor.execute("SELECT id, username, email, city FROM users")
    officers = cursor.fetchall()
    db.close()
    return render_template('officer_management.html', officers=officers)

if __name__ == '__main__':
    app.run(debug=True)
