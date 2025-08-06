
import streamlit as st, sqlite3
from db import get_connection, init_db
init_db()
st.title("➕ Add New Student")
with st.form("add_student_form"):
    name = st.text_input("Student Name")
    student_id = st.text_input("Student ID")
    email = st.text_input("Email")
    submitted = st.form_submit_button("Add Student")
    if submitted and name.strip() and student_id.strip():
        try:
            conn = get_connection()
            conn.execute("INSERT INTO students (name, student_id, email) VALUES (?, ?, ?)", 
                         (name, student_id, email))
            conn.commit()
            conn.close()
            st.success(f"Student '{name}' added successfully!")
        except sqlite3.IntegrityError:
            st.error("Student ID already exists!")
