# pages/Sales.py
import streamlit as st
import pandas as pd
from db import get_connection

st.set_page_config(page_title="Sales", page_icon="📄")
st.title("📄 Sales History")

def load_sales():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT s.id, c.name AS customer, i.name AS item,
               s.quantity, s.unit_price, s.total_price, s.sale_date
        FROM sales s
        JOIN customers c ON s.customer_id = c.id
        JOIN items i ON s.item_id = i.id
        ORDER BY s.id DESC
    """
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return pd.DataFrame(result)

sales_df = load_sales()

if not sales_df.empty:
    st.dataframe(sales_df, use_container_width=True,hide_index=True)
else:
    st.info("No sales records yet.")

st.page_link("pages/Add_Sale.py", label="➕ Add New Sale", icon="🛒")

