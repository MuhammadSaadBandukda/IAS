# pages/Add_Sale.py
import streamlit as st
from db import get_connection
from datetime import date

st.set_page_config(page_title="Add Sale", page_icon="🛒")
st.title("🛒 Add New Sale")

conn = get_connection()
cursor = conn.cursor()

#input date
date_input = st.date_input(label="date")

# Load customers
cursor.execute("SELECT id, name FROM customers")
customers = cursor.fetchall()
customer_options = [f"{name} (ID: {id})" for id, name in customers]
selected_customer = st.selectbox("Select Customer", customer_options)
customer_id = int(selected_customer.split("ID: ")[1][:-1])


# Load items
cursor.execute("SELECT id, name, stock, cost_price FROM items")
items = cursor.fetchall()
item_options = [f"{name} (Stock: {stock})" for (_, name, stock, _) in items]
item_choice = st.selectbox("Select Item", item_options)

selected_item = items[item_options.index(item_choice)]
item_id, item_name, stock, cost_price = selected_item

quantity = st.number_input("Quantity", min_value=1, max_value=stock, step=1)
unit_price = st.number_input("Selling Price (per unit)", min_value=0.0, format="%.2f")
total_price = quantity * unit_price
st.markdown(f"**Total: Rs {total_price:.2f}**")

if st.button("💾 Submit Sale"):
    if quantity > stock:
        st.error("Not enough stock available.")
    else:
        cursor.execute("""
            INSERT INTO sales (customer_id, item_id, quantity, unit_price, total_price, sale_date)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (customer_id, item_id, quantity, unit_price, total_price, date_input))

        cursor.execute("UPDATE items SET stock = stock - %s WHERE id = %s", (quantity, item_id))
        conn.commit()
        conn.close()
        st.success("Sale recorded successfully!")
        st.page_link("pages/Sales.py", label="📄 View Sales", icon="📄")
