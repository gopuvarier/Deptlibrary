
import streamlit as st
from db import init_db, get_dashboard_stats

init_db()
st.title("📚 Department Library Management")
st.write("Welcome to the Department Library Management Tool. Use the sidebar to navigate.")

total_books, borrowed_books, total_students, overdue_books = get_dashboard_stats()
st.markdown("### Library Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Books", total_books)
col2.metric("Borrowed Books", borrowed_books)
col3.metric("Total Students", total_students)
col4.metric("Overdue Books", overdue_books)

st.markdown("### Quick Links")
st.page_link("1_Book_Transactions.py", label="📖 Book Transactions")
st.page_link("2_Add_New_Book.py", label="➕ Add New Book")
st.page_link("3_Add_New_Student.py", label="➕ Add New Student")
st.page_link("4_Inventory.py", label="📦 Inventory")
