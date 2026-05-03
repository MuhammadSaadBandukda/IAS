import streamlit as st
import pandas as pd
from db import get_connection

st.set_page_config(page_title="Customer Recievings", layout="wide")
st.title("💸 Customer Recievings")


# Fetch customer payments
def fetch_customer_payments():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT cp.id, c.name AS customer_name, cp.amount, cp.payment_date, cp.note
        FROM customer_payments cp
        JOIN customers c ON cp.customer_id = c.id
        ORDER BY cp.payment_date DESC
    """
    cursor.execute(query)
    records = cursor.fetchall()
    cursor.close()
    conn.close()
    return pd.DataFrame(records)

# Display data
df = fetch_customer_payments()
if not df.empty:
    st.dataframe(df, use_container_width=True)
else:
    st.info("No customer recievings found.")

# Add Payment Button
if st.button("➕ Add Recievings"):
    st.switch_page("pages/Add_Customer_Recieving.py")
