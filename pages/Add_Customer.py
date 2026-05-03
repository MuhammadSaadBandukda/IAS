import streamlit as st
from db import get_connection

st.set_page_config(page_title="Add Customer", layout="centered")
st.title("➕ Add New Customer")

# Connect to DB

# Insert customer
def insert_customer(name, phone, address):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO customers (name, phone, address) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, phone, address))
    conn.commit()
    cursor.close()
    conn.close()
    return True

# Form
with st.form("customer_form"):
    name = st.text_input("Customer Name", max_chars=100)
    phone = st.text_input("Phone", max_chars=20)
    address = st.text_area("Address (optional)")
    submitted = st.form_submit_button("Add Customer")

    if submitted:
        if name.strip() == "":
            st.warning("Name is required.")
        else:
            insert_customer(name, phone, address)
            st.success("✅ Customer added successfully!")
            st.page_link("pages/Customers.py", label="View Customers", icon="📦")

