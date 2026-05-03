import streamlit as st
from db import get_connection
import pandas as pd
import io

# from datetime import datetime

st.set_page_config(page_title="Wholesaler Ledger", page_icon="📘")
st.title("📘 Wholesaler Ledger")

conn = get_connection()
cursor = conn.cursor()

# Load wholesalers
cursor.execute("SELECT id, name FROM wholesalers")
wholesalers = cursor.fetchall()
wholesaler_dict = {f"{name} (ID {wid})": wid for wid, name in wholesalers}
selected_name = st.selectbox("Select Wholesaler", list(wholesaler_dict.keys()))

if selected_name:
    wholesaler_id = wholesaler_dict[selected_name]

    # Fetch Purchases (you owe — debit)
    cursor.execute("""
        SELECT purchase_date AS date, CONCAT('Purchased ', quantity, ' x ', i.name) AS description,
               0 AS credit, total_price AS debit
        FROM purchases p
        JOIN items i ON p.item_id = i.id
        WHERE p.wholesaler_id = %s
    """, (wholesaler_id,))
    purchases = cursor.fetchall()

    # Fetch Payments (you paid — credit)
    cursor.execute("""
        SELECT payment_date AS date, CONCAT('Payment Made: ', note) AS description,
               amount AS credit, 0 AS debit
        FROM wholesaler_payments
        WHERE wholesaler_id = %s
    """, (wholesaler_id,))
    payments = cursor.fetchall()

    # Combine and sort
    combined = list(purchases) + list(payments)
    combined.sort(key=lambda x: x[0])  # sort by date

    # Running Balance
    balance = 0
    ledger_rows = []
    for row in combined:
        date, description, credit, debit = row
        balance += debit - credit  # opposite of customer ledger
        ledger_rows.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Description": description,
            "Debit (DR)": f"{debit:.2f}" if debit else "",
            "Credit (CR)": f"{credit:.2f}" if credit else "",
            "Balance": f"{balance:.2f}"
        })

    # Display Table
    st.subheader(f"Ledger for {selected_name}")
    df = pd.DataFrame(ledger_rows)
    st.table(df)
    
    
    # Export to Excel
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False, sheet_name=f'{wholesalers[0][1]}_Ledger')

    # Move the buffer position to the start
    buffer.seek(0)

    # Download button in Streamlit
    st.download_button(
        label="📥 Export to Excel",
        data=buffer,
        file_name=f"{wholesalers[0][1]}_ledger.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

conn.close()
