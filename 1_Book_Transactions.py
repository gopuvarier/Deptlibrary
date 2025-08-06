
import streamlit as st
from datetime import datetime, timedelta
from db import get_connection, init_db
init_db()
st.title("📖 Book Transactions")
st.subheader("Lend a Book")
conn = get_connection()
students = conn.execute("SELECT id, name FROM students").fetchall()
books = conn.execute("SELECT id, title FROM books WHERE available_copies > 0 AND is_removed=0").fetchall()
conn.close()
book_choice = st.selectbox("Select Book", books, format_func=lambda x: x[1]) if books else None
student_choice = st.selectbox("Select Student", students, format_func=lambda x: x[1]) if students else None
if st.button("Lend Book"):
    if book_choice and student_choice:
        borrow_date = datetime.now()
        due_date = borrow_date + timedelta(days=14)
        conn = get_connection()
        conn.execute("INSERT INTO transactions (student_id, book_id, borrow_date, due_date) VALUES (?, ?, ?, ?)",
                     (student_choice[0], book_choice[0], borrow_date.strftime("%Y-%m-%d"), due_date.strftime("%Y-%m-%d")))
        conn.execute("UPDATE books SET available_copies = available_copies - 1 WHERE id = ?", (book_choice[0],))
        conn.commit()
        conn.close()
        st.success(f"Lent '{book_choice[1]}' to {student_choice[1]} until {due_date.strftime('%Y-%m-%d')}")
st.subheader("Transaction Log")
conn = get_connection()
transactions = conn.execute(
    """SELECT t.id, s.name, b.title, t.borrow_date, t.due_date, t.return_date
           FROM transactions t
           JOIN students s ON t.student_id = s.id
           JOIN books b ON t.book_id = b.id
           ORDER BY t.id DESC""").fetchall()
conn.close()
for tx in transactions:
    tx_id, student_name, book_title, borrow_date, due_date, return_date = tx
    st.write(f"**{book_title}** - {student_name} | Borrowed: {borrow_date} | Due: {due_date} | Returned: {return_date if return_date else 'Not yet'}")
    if not return_date:
        if st.button(f"Return #{tx_id}", key=f"return_{tx_id}"):
            return_date_val = datetime.now().strftime("%Y-%m-%d")
            conn = get_connection()
            conn.execute("UPDATE transactions SET return_date=? WHERE id=?", (return_date_val, tx_id))
            conn.execute("UPDATE books SET available_copies = available_copies + 1 WHERE id=(SELECT book_id FROM transactions WHERE id=?)", (tx_id,))
            conn.commit()
            conn.close()
            st.success("Book returned successfully!")
