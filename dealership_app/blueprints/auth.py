# blueprints/auth.py
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from utils import get_db_connection
import mysql.connector

auth_bp = Blueprint('auth', __name__)


# ------------------------------------------------------------------
# Login  (GET / POST  →  /)
# ------------------------------------------------------------------
@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if 'employee_id' in session:
        return redirect(url_for('dashboard.dashboard'))

    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        try:
            conn   = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            # Try Administrator table first
            cursor.execute(
                "SELECT * FROM Administrator WHERE Username = %s", (username,)
            )
            admin = cursor.fetchone()

            if admin and check_password_hash(admin['Password'], password):
                session['employee_id']  = admin['AdminID']
                session['username']     = admin['Username']
                session['job']          = 'Administrator'
                session['department_id'] = None
                session['division_id']  = None
                cursor.close(); conn.close()
                return redirect(url_for('dashboard.dashboard'))

            # Then try EmployeeAccount
            cursor.execute("""
                SELECT ea.*, d.DivisionID
                FROM   EmployeeAccount ea
                JOIN   Department d ON ea.DepartmentID = d.DepartmentID
                WHERE  ea.Username = %s
            """, (username,))
            user = cursor.fetchone()
            cursor.close(); conn.close()

            if user and check_password_hash(user['Password'], password):
                session['employee_id']   = user['EmployeeID']
                session['username']      = user['Username']
                session['job']           = user['Job']
                session['department_id'] = user['DepartmentID']
                session['division_id']   = user['DivisionID']
                return redirect(url_for('dashboard.dashboard'))

            flash("Invalid username or password.", "error")

        except mysql.connector.Error as err:
            flash(f"Database error: {err}", "error")

    return render_template('login.html')


# ------------------------------------------------------------------
# Logout
# ------------------------------------------------------------------
@auth_bp.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for('auth.login'))
