import streamlit as st
from db import get_connection

st.title("📘 Customer List")

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT id, name, phone, address FROM customers")
rows = cursor.fetchall()

st.subheader("All Customers")
for row in rows:
    st.write(f"**ID:** {row[0]}, **Name:** {row[1]}, **Phone:** {row[2]}, **Address:** {row[3]}")
