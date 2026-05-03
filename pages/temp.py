import streamlit as st
import pymysql
# import mysql.connector
# from db import get_connection
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='hello',
        database='sales_ledger',
        cursorclass=pymysql.cursors.DictCursor  # 👈 this is key
    )          



# Fetch all sales
def load_sales():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT sales.id, customers.name AS customer_name, items.name AS item_name,
               sales.quantity, sales.unit_price, sales.total_price, sales.sale_date
        FROM sales
        JOIN customers ON sales.customer_id = customers.id
        JOIN items ON sales.item_id = items.id
        ORDER BY sales.sale_date DESC
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Fetch customers and items
def load_customers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM customers")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def load_items():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM items")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

# Update record
def update_sale(sale_id, customer_id, item_id, quantity, unit_price, total_price):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE sales
        SET customer_id = %s, item_id = %s, quantity = %s, unit_price = %s, total_price = %s
        WHERE id = %s
    """, (customer_id, item_id, quantity, unit_price, total_price, sale_id))
    conn.commit()
    cursor.close()
    conn.close()

st.title("Sales Records")

sales = load_sales()
customers = load_customers()
items = load_items()

edit_id = st.session_state.get("edit_id", None)

# Display sales table
for sale in sales:
    with st.expander(f"Sale #{sale['id']} - {sale['customer_name']} bought {sale['item_name']} on {sale['sale_date']}"):
        if st.button("Edit", key=f"edit_btn_{sale['id']}"):
            st.session_state.edit_id = sale["id"]
            st.rerun()

    if st.session_state.get("edit_id") == sale["id"]:
        customer_dict = {c['name']: c['id'] for c in customers}
        item_dict = {i['name']: i['id'] for i in items}

        customer_name = [k for k, v in customer_dict.items() if v == sale["customer_id"]][0]
        item_name = [k for k, v in item_dict.items() if v == sale["item_id"]][0]

        with st.form(f"edit_form_{sale['id']}"):
            new_customer = st.selectbox("Customer", list(customer_dict.keys()), index=list(customer_dict).index(customer_name))
            new_item = st.selectbox("Item", list(item_dict.keys()), index=list(item_dict).index(item_name))
            new_qty = st.number_input("Quantity", value=sale["quantity"])
            new_price = st.number_input("Unit Price", value=float(sale["unit_price"]))
            new_total = new_qty * new_price
            st.write(f"Total Price: {new_total:.2f}")

            submitted = st.form_submit_button("Save Changes")
            if submitted:
                update_sale(
                    sale["id"],
                    customer_dict[new_customer],
                    item_dict[new_item],
                    new_qty,
                    new_price,
                    new_total
                )
                st.success("Sale updated successfully.")
                del st.session_state["edit_id"]
                st. rerun()
