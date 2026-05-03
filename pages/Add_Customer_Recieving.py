from db import get_connection
import streamlit as st
from datetime import date

st.set_page_config(page_title="Add Customer Recieving", layout="centered")
st.title("➕ Add Customer Recieving")


# Fetch customer options
def fetch_customers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM customers ORDER BY name")
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

# Insert payment
def insert_payment(customer_id, amount, payment_date, note):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO customer_payments (customer_id, amount, payment_date, note) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (customer_id, amount, payment_date, note))
    conn.commit()
    cursor.close()
    conn.close()

# Form
customers = fetch_customers()
customer_names = [f"{c[1]} (ID: {c[0]})" for c in customers]
customer_map = {f"{c[1]} (ID: {c[0]})": c[0] for c in customers}

if not customers:
    st.warning("No customers found. Please add a customer first.")
else:
    with st.form("payment_form"):
        date_input = st.date_input(label="date")
        selected_customer = st.selectbox("Select Customer", customer_names)
        amount = st.number_input("Amount", min_value=0.0, format="%.2f")
        payment_date = st.date_input("Payment Date", value=date_input)
        note = st.text_area("Note (optional)")
        submitted = st.form_submit_button("Add Payment")

        if submitted:
            if amount <= 0:
                st.warning("Amount must be greater than 0.")
            else:
                customer_id = customer_map[selected_customer]
                insert_payment(customer_id, amount, payment_date, note)
                st.success("✅ Payment added successfully!")
                st.page_link("pages/Customer_Recievings.py", label="View Recievings", icon="📦")
