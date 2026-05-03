import streamlit as st
import pandas as pd
from db import get_connection

st.title("All Items")

# Fetch items
def load_items():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, name, cost_price, stock FROM items")
    items = cursor.fetchall()

    cursor.close()
    conn.close()
    return items

items = load_items()

if items:
    df = pd.DataFrame(items)
    df.index += 1  # Start index from 1
    st.dataframe(df, use_container_width=True)
else:
    st.info("No items found.")
