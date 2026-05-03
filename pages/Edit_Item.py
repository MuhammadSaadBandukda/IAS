import streamlit as st
from db import get_connection

# Load all items for dropdown
def load_items():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name FROM items ORDER BY name")
    items = cursor.fetchall()
    cursor.close()
    conn.close()
    return items

# Load selected item details
def get_item_by_id(item_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM items WHERE id = %s", (item_id,))
    item = cursor.fetchone()
    cursor.close()
    conn.close()
    return item

# Update item in the database
def update_item(item_id, name, cost_price, stock):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE items
        SET name = %s, cost_price = %s, stock = %s
        WHERE id = %s
    """, (name, cost_price, stock, item_id))
    conn.commit()
    cursor.close()
    conn.close()

st.title("Edit Item")

items = load_items()

if not items:
    st.warning("No items found to edit.")
else:
    item_map = {f"{item['name']} (ID: {item['id']})": item["id"] for item in items}
    selected_label = st.selectbox("Select Item to Edit", list(item_map.keys()))
    selected_item_id = item_map[selected_label]

    item_data = get_item_by_id(selected_item_id)

    with st.form("edit_item_form"):
        name = st.text_input("Item Name", item_data["name"])
        cost_price = st.number_input("Cost Price", value=float(item_data["cost_price"]), format="%.2f")
        stock = st.number_input("Stock Quantity", value=item_data["stock"], step=1)

        submit = st.form_submit_button("Update Item")

        if submit:
            update_item(selected_item_id, name, cost_price, stock)
            st.success("Item updated successfully ✅")
