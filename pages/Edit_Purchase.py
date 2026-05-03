import streamlit as st
import mysql.connector
from db import get_connection

st.title("Edit Purchase")

# Load all purchases with joined info
def load_purchases():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.id, w.name AS wholesaler_name, i.name AS item_name, p.purchase_date
        FROM purchases p
        JOIN wholesalers w ON p.wholesaler_id = w.id
        JOIN items i ON p.item_id = i.id
        ORDER BY p.id DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data

# Load a single purchase by id
def get_purchase_by_id(purchase_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM purchases WHERE id = %s", (purchase_id,))
    purchase = cursor.fetchone()
    conn.close()
    return purchase

# Load wholesalers and items for dropdowns
def load_wholesalers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM wholesalers ORDER BY id DESC")
    data = cursor.fetchall()
    conn.close()
    return data

def load_items():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM items ORDER BY id DESC")
    data = cursor.fetchall()
    conn.close()
    return data

# Update purchase
def update_purchase(purchase_id, wholesaler_id, item_id, quantity, unit_price, purchase_date):
    conn = get_connection()
    cursor = conn.cursor()
    total_price = quantity * unit_price
    cursor.execute("""
        UPDATE purchases
        SET wholesaler_id=%s, item_id=%s, quantity=%s, unit_price=%s, total_price=%s, purchase_date=%s
        WHERE id=%s
    """, (wholesaler_id, item_id, quantity, unit_price, total_price, purchase_date, purchase_id))
    conn.commit()
    conn.close()

# Load dropdown options
purchases = load_purchases()
if not purchases:
    st.info("No purchases found.")
    st.stop()

purchases_map = {
    f"{p['id']} - {p['wholesaler_name']} supplied {p['item_name']} on {p['purchase_date']}": p['id']
    for p in purchases
}

selected_label = st.selectbox("Select Purchase to Edit", list(purchases_map.keys()))
selected_id = purchases_map[selected_label]

purchase = get_purchase_by_id(selected_id)
wholesalers = load_wholesalers()
items = load_items()

# Edit form
with st.form("edit_purchase_form"):
    st.subheader("Edit Purchase Details")
    selected_wholesaler = st.selectbox("Wholesaler", wholesalers, index=[w[0] for w in wholesalers].index(purchase['wholesaler_id']), format_func=lambda x: x[1])
    selected_item = st.selectbox("Item", items, index=[i[0] for i in items].index(purchase['item_id']), format_func=lambda x: x[1])
    quantity = st.number_input("Quantity", value=purchase['quantity'], min_value=1)
    unit_price = st.number_input("Unit Price", value=float(purchase['unit_price']), min_value=0.0, format="%.2f")
    purchase_date = st.date_input("Purchase Date", value=purchase['purchase_date'])

    submitted = st.form_submit_button("Update Purchase")
    if submitted:
        update_purchase(
            selected_id,
            selected_wholesaler[0],
            selected_item[0],
            quantity,
            unit_price,
            purchase_date
        )
        st.success("Purchase updated successfully.")
