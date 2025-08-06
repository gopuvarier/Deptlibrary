
import streamlit as st
from db import get_connection, init_db
init_db()
st.title("📦 Inventory")
st.subheader("Books")
conn = get_connection()
books = conn.execute("SELECT id, title, author, total_copies, available_copies FROM books WHERE is_removed=0").fetchall()
st.dataframe(books)
st.subheader("Students")
students = conn.execute("SELECT id, name, student_id, email FROM students").fetchall()
conn.close()
st.dataframe(students)
