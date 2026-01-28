import sqlite3


def connect_db():
    return sqlite3.connect("applications.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(""" CREATE TABLE IF NOT EXISTS applications(id  INTEGER PRIMARY KEY AUTOINCREMENT,company_name TEXT NOT NULL,job_role TEXT NOT NULL,applied_date TEXT NOT NULL,status TEXT NOT NULL,
    notes TEXT
                   )""")

    conn.commit()
    conn.close()


def add_application(company, role, date, status, notes):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(""" INSERT INTO applications(company_name,job_role,applied_date,status,notes)VALUES(?,?,?,?,?)""",
                   (company, role, date, status, notes))

    conn.commit()
    conn.close()


def view_application():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("select * from applications")
    rows = cursor.fetchall()

    conn.close()
    return rows


def update_status(app_id, new_status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
                   UPDATE applications
                   SET status = ?
                   WHERE id = ?
                   """, (new_status, app_id))

    conn.commit()
    conn.close()


def delete_application(app_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
                   DELETE FROM applications
                   WHERE id = ?
                   """, (app_id,))

    conn.commit()
    conn.close()
