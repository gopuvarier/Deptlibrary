
import sqlite3
from datetime import datetime

DB_NAME = "library.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        total_copies INTEGER DEFAULT 1,
        available_copies INTEGER DEFAULT 1,
        is_removed INTEGER DEFAULT 0
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        student_id TEXT UNIQUE NOT NULL,
        email TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        book_id INTEGER,
        borrow_date TEXT,
        due_date TEXT,
        return_date TEXT,
        FOREIGN KEY(student_id) REFERENCES students(id),
        FOREIGN KEY(book_id) REFERENCES books(id)
    )""")
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_NAME)

def get_dashboard_stats():
    conn = get_connection()
    c = conn.cursor()
    total_books = c.execute("SELECT COUNT(*) FROM books WHERE is_removed=0").fetchone()[0]
    borrowed_books = c.execute("SELECT COUNT(*) FROM transactions WHERE return_date IS NULL").fetchone()[0]
    total_students = c.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    overdue_books = c.execute("SELECT COUNT(*) FROM transactions WHERE return_date IS NULL AND due_date < ?", (datetime.now().strftime("%Y-%m-%d"),)).fetchone()[0]
    conn.close()
    return total_books, borrowed_books, total_students, overdue_books
