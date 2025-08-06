
import streamlit as st
from db import get_connection, init_db
init_db()
st.title("➕ Add New Book")
with st.form("add_book_form"):
    title = st.text_input("Book Title")
    author = st.text_input("Author")
    total_copies = st.number_input("Total Copies", 1, 100, 1)
    submitted = st.form_submit_button("Add Book")
    if submitted and title.strip():
        conn = get_connection()
        conn.execute("INSERT INTO books (title, author, total_copies, available_copies) VALUES (?, ?, ?, ?)", 
                     (title, author, total_copies, total_copies))
        conn.commit()
        conn.close()
        st.success(f"Book '{title}' added successfully!")
