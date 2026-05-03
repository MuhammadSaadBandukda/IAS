import streamlit as st
import pandas as pd
from db import get_connection


st.set_page_config(page_title="Wholesalers", layout="wide")
st.title("🏬 Wholesalers")


# Fetch wholesalers
def fetch_wholesalers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, phone, address FROM wholesalers")
    records = cursor.fetchall()
    cursor.close()
    conn.close()
    return pd.DataFrame(records)

# Display table
df = fetch_wholesalers()
if not df.empty:
    st.dataframe(df, use_container_width=True)
else:
    st.info("No wholesalers found.")

# Add New Button
if st.button("➕ Add New Wholesaler"):
    st.switch_page("pages/Add_Wholesaleruv a.py")
