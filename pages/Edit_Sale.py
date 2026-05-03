import streamlit as st
import mysql.connector
from db import get_connection

st.title("Edit Sale")

# Load all sales with joined info
def load_sales():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT s.id, c.name AS customer_name, i.name AS item_name, s.sale_date
        FROM sales s
        JOIN customers c ON s.customer_id = c.id
        JOIN items i ON s.item_id = i.id
        ORDER BY s.id DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data

# Load a single sale by id
def get_sale_by_id(sale_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM sales WHERE id = %s", (sale_id,))
    sale = cursor.fetchone()
    conn.close()
    return sale

# Load customers and items for dropdowns
def load_customers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM customers ORDER BY id DESC")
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

# Update sale
def update_sale(sale_id, customer_id, item_id, quantity, unit_price, sale_date):
    conn = get_connection()
    cursor = conn.cursor()
    total_price = quantity * unit_price
    cursor.execute("""
        UPDATE sales
        SET customer_id=%s, item_id=%s, quantity=%s, unit_price=%s, total_price=%s, sale_date=%s
        WHERE id=%s
    """, (customer_id, item_id, quantity, unit_price, total_price, sale_date, sale_id))
    conn.commit()
    conn.close()

# Load dropdown options
sales = load_sales()
if not sales:
    st.info("No sales found.")
    st.stop()

sales_map = {
    f"{s['id']} - {s['customer_name']} bought {s['item_name']} on {s['sale_date']}": s['id']
    for s in sales
}

selected_label = st.selectbox("Select Sale to Edit", list(sales_map.keys()))
selected_id = sales_map[selected_label]

sale = get_sale_by_id(selected_id)
customers = load_customers()
items = load_items()

# Edit form
with st.form("edit_sale_form"):
    st.subheader("Edit Sale Details")
    selected_customer = st.selectbox("Customer", customers, index=[c[0] for c in customers].index(sale['customer_id']), format_func=lambda x: x[1])
    selected_item = st.selectbox("Item", items, index=[i[0] for i in items].index(sale['item_id']), format_func=lambda x: x[1])
    quantity = st.number_input("Quantity", value=sale['quantity'], min_value=1)
    unit_price = st.number_input("Unit Price", value=float(sale['unit_price']), min_value=0.0, format="%.2f")
    sale_date = st.date_input("Sale Date", value=sale['sale_date'])

    submitted = st.form_submit_button("Update Sale")
    if submitted:
        update_sale(
            selected_id,
            selected_customer[0],
            selected_item[0],
            quantity,
            unit_price,
            sale_date
        )
        st.success("Sale updated successfully.")
