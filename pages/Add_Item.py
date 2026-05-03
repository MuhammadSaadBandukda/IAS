import streamlit as st
from db import get_connection

st.title("Add New Item")

# Item Form
with st.form("item_form"):
    name = st.text_input("Item Name")
    cost_price = st.number_input("Cost Price", min_value=0.0, format="%.2f")
    stock = st.number_input("Initial Stock Quantity", min_value=0, step=1)

    submit = st.form_submit_button("Add Item")

    if submit:
        if not name:
            st.warning("Item name is required.")
        else:
            conn = get_connection()
            cursor = conn.cursor()

            insert_query = """
                INSERT INTO items (name, cost_price, stock)
                VALUES (%s, %s, %s)
            """
            cursor.execute(insert_query, (name, cost_price, stock))
            conn.commit()
            cursor.close()
            conn.close()

            st.success(f"Item '{name}' added successfully ✅")
