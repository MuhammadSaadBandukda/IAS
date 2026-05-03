import streamlit as st
from db import get_connection
import pandas as pd


st.set_page_config(page_title="Customers", layout="wide")
st.title("👥 Customers")

# Connect to MySQL database

# Fetch customers from database
def fetch_customers():
    conn = get_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM customers")
        records = cursor.fetchall()
        cursor.close()
        conn.close()
        return pd.DataFrame(records)
    else:
        return pd.DataFrame()

# Show customer list
df = fetch_customers()

if not df.empty:
    st.dataframe(df, use_container_width=True)
else:
    st.info("No customers found.")

# Add New Customer Button
if st.button("➕ Add New Customer"):
    st.switch_page("pages/Add_Customer.py")  # Ensure correct path if not using default Streamlit structure
