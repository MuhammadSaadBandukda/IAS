import streamlit as st
from db import get_connection


st.set_page_config(page_title="Add Wholesaler", layout="centered")
st.title("➕ Add Wholesaler")

# Insert wholesaler
def insert_wholesaler(name, phone, address):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO wholesalers (name, phone, address) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, phone, address))
    conn.commit()
    cursor.close()
    conn.close()

# Form
with st.form("wholesaler_form"):
    name = st.text_input("Wholesaler Name *")
    phone = st.text_input("Phone (optional)")
    address = st.text_area("Address (optional)")
    submitted = st.form_submit_button("Add Wholesaler")

    if submitted:
        if not name.strip():
            st.warning("Wholesaler name is required.")
        else:
            insert_wholesaler(name, phone, address)
            st.success("✅ Wholesaler added successfully!")
