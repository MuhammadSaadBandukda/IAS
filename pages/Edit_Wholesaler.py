import streamlit as st
from db import get_connection


st.title("Edit Wholesaler")

# Fetch all wholesalers
conn = get_connection()
cursor = conn.cursor(dictionary=True)
cursor.execute("SELECT * FROM wholesalers")
wholesalers = cursor.fetchall()

if not wholesalers:
    st.info("No wholesalers found.")
else:
    # Show selection dropdown
    wholesaler_options = [f"{w['id']} - {w['name']}" for w in wholesalers]
    selected = st.selectbox("Select a wholesaler to edit", wholesaler_options)

    if selected:
        selected_id = int(selected.split(" - ")[0])
        wholesaler = next((w for w in wholesalers if w["id"] == selected_id), None)

        with st.form("edit_wholesaler"):
            name = st.text_input("Wholesaler Name", value=wholesaler["name"])
            phone = st.text_input("Phone", value=wholesaler["phone"])
            address = st.text_area("Address", value=wholesaler["address"])

            submitted = st.form_submit_button("Update Wholesaler")

            if submitted:
                update_query = """
                    UPDATE wholesalers
                    SET name = %s, phone = %s, address = %s
                    WHERE id = %s
                """
                cursor.execute(update_query, (name, phone, address, selected_id))
                conn.commit()
                st.success("Wholesaler updated successfully ✅")

cursor.close()
conn.close()
