import streamlit as st
from db import get_connection



# Fetch all customers
conn = get_connection()
cursor = conn.cursor(dictionary=True)
cursor.execute("SELECT * FROM customers")
customers = cursor.fetchall()

customer_names = [f"{c['id']} - {c['name']}" for c in customers]
selected = st.selectbox("Select customer to edit", customer_names)

if selected:
    selected_id = int(selected.split(" - ")[0])
    customer = next((c for c in customers if c["id"] == selected_id), None)

    with st.form("edit_customer"):
        name = st.text_input("Name", value=customer["name"])
        phone = st.text_input("Phone", value=customer["phone"])
        address = st.text_area("Address", value=customer["address"])
        submitted = st.form_submit_button("Update")

        if submitted:
            update_query = """
                UPDATE customers
                SET name = %s, phone = %s, address = %s
                WHERE id = %s
            """
            cursor.execute(update_query, (name, phone, address, selected_id))
            conn.commit()
            st.success("Customer updated successfully ✅")
