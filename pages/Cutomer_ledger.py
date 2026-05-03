import streamlit as st
from db import get_connection
import pandas as pd
import io

# from datetime import datetime

st.set_page_config(page_title="Customer Ledger", page_icon="📘")
st.title("📘 Customer Ledger")

conn = get_connection()
cursor = conn.cursor()

# Load customers
cursor.execute("SELECT id, name FROM customers")
customers = cursor.fetchall()
customer_dict = {f"{name} (ID {cid})": cid for cid, name in customers}
selected_name = st.selectbox("Select Customer", list(customer_dict.keys()))

if selected_name:
    customer_id = customer_dict[selected_name]

    # Fetch Sales
    cursor.execute("""
        SELECT sale_date AS date, CONCAT('Sold ', quantity, ' x ', i.name) AS description,
               total_price AS credit, 0 AS debit
        FROM sales s
        JOIN items i ON s.item_id = i.id
        WHERE s.customer_id = %s
    """, (customer_id,))
    sales = cursor.fetchall()

    # Fetch Payments
    cursor.execute("""
        SELECT payment_date AS date, CONCAT('Payment Received: ', note) AS description,
               0 AS credit, amount AS debit
        FROM customer_payments
        WHERE customer_id = %s
    """, (customer_id,))
    payments = cursor.fetchall()

    # Combine and sort
    combined = list(sales) + list(payments)
    combined.sort(key=lambda x: x[0])  # sort by date

    # Running Balance
    balance = 0
    ledger_rows = []
    for row in combined:
        date, description, credit, debit = row
        balance += credit - debit
        ledger_rows.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Description": description,
            "Credit (CR)": f"{credit:.2f}" if credit else "",
            "Debit (DR)": f"{debit:.2f}" if debit else "",
            "Balance": f"{balance:.2f}"
        })

    # Display Table
    st.subheader(f"Ledger for {selected_name}")
    df = pd.DataFrame(ledger_rows)
    st.table(df)
    
    # Export to Excel
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name=f'{customers[0][1]}_Ledger')

    # Move the buffer position to the start
    buffer.seek(0)

    # Download button in Streamlit
    st.download_button(
        label="📥 Export to Excel",
        data=buffer,
        file_name=f"{customers[0][1]}_ledger.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

conn.close()
