import streamlit as st

st.set_page_config(page_title="Home", page_icon="📒")

st.title("📒 Inventory Management System")
st.markdown("Welcome to your mini sales ledger app! Use the sidebar to navigate different sections.")

st.markdown("### 🔍 Features Available:")
st.markdown("""
- 📋 **Add New Sales**: Record sales for any customer, with custom price per item.
- 💵 **Receive Customer Payments**: Record how much a customer has paid.
- 📦 **Manage Inventory**: View and update stock of items.
- 🧾 **Customer Ledger**: See remaining balance or due amount per customer.
- 🤝 **Purchase from Wholesalers**: Record purchases and payments to wholesalers.
- 📊 **Reports**: Optional future reports like daily sales or balances.
""")

# st.success("Use the **sidebar** to go to any page like Sales, Customers, or Ledger.")


# Grouping buttons for better structure
st.header("🛒 Sales & Customers")
col1, col2 = st.columns(2)
with col1:
    if st.button("➕ New Sale"):
        st.switch_page("pages/Sales.py")
    if st.button("📥 Customer Recievings"):
        st.switch_page("pages/Customer_Recievings.py")
with col2:
    if st.button("👥 Customers"):
        st.switch_page("pages/Customers.py")

st.header("📦 Purchases & Wholesalers")
col3, col4 = st.columns(2)
with col3:
    if st.button("🛍️ New Purchase"):
        st.switch_page("pages/Purchases.py")

    if st.button("📥 Wholesalers Payment"):
        st.switch_page("pages/Wholesalers_Payments.py")
    

with col4:
    if st.button("🤝 Wholesalers"):
        st.switch_page("pages/Wholesalers.py")


st.header("📊 Reports")
col5, col6 = st.columns(2)
with col5:
    if st.button("📈 View Reports"):
        st.switch_page("pages/Reports.py")

with col6:
    if st.button("📒 View Ledger"):
        st.switch_page("pages/Ledger.py")






st.markdown("---")
st.caption("💻 Built with Python, Streamlit, and MySQL.")
