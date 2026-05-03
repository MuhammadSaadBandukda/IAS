# pages/Purchases.py
import streamlit as st
import pandas as pd
from db import get_connection

st.set_page_config(page_title="Purchases", page_icon="📦")
st.title("📦 Purchase History")

def load_purchases():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT p.id, w.name AS wholesaler, i.name AS item,
               p.quantity, p.unit_price, p.total_price, p.purchase_date
        FROM purchases p
        JOIN wholesalers w ON p.wholesaler_id = w.id
        JOIN items i ON p.item_id = i.id
        ORDER BY p.purchase_date DESC
    """
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return pd.DataFrame(result)

purchases_df = load_purchases()

if not purchases_df.empty:
    st.dataframe(purchases_df, use_container_width=True)
else:
    st.info("No purchase records yet.")

st.page_link("pages/Add_Purchase.py", label="➕ Add New Purchase", icon="🛒")
