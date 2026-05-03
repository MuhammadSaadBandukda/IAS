# pages/Add_Purchase.py
import streamlit as st
from db import get_connection
from datetime import date

st.set_page_config(page_title="Add Purchase", page_icon="🛒")
st.title("🛒 Add New Purchase")

conn = get_connection()
cursor = conn.cursor()

# Load wholesalers with ID to avoid duplicates
cursor.execute("SELECT id, name FROM wholesalers")
wholesalers = cursor.fetchall()
wholesaler_options = [f"{name} (ID: {id})" for id, name in wholesalers]
selected_wholesaler = st.selectbox("Select Wholesaler", wholesaler_options)
wholesaler_id = int(selected_wholesaler.split("ID: ")[1][:-1])

# Load items with ID to avoid duplicates
cursor.execute("SELECT id, name FROM items")
items = cursor.fetchall()
item_options = [f"{name} (ID: {id})" for id, name in items]
selected_item = st.selectbox("Select Item", item_options)
item_id = int(selected_item.split("ID: ")[1][:-1])

# Input fields
date_input = st.date_input(label="date")
quantity = st.number_input("Quantity", min_value=1, step=1)
unit_price = st.number_input("Purchase Price (per unit)", min_value=0.0, format="%.2f")
total_price = quantity * unit_price
st.markdown(f"**Total: ₹ {total_price:.2f}**")

# Submit
if st.button("💾 Submit Purchase"):
    cursor.execute("""
        INSERT INTO purchases (wholesaler_id, item_id, quantity, unit_price, total_price, purchase_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (wholesaler_id, item_id, quantity, unit_price, total_price, date_input))

    cursor.execute("UPDATE items SET stock = stock + %s WHERE id = %s", (quantity, item_id))
    conn.commit()
    conn.close()
    st.success("Purchase recorded and stock updated!")
    st.page_link("pages/Purchases.py", label="📦 View Purchases", icon="📦")
