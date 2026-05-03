# 📒 IAS Software - Inventory & Accounting System

A comprehensive, open-source accounting and inventory management software built with **Python**, **Streamlit**, and **MySQL**. Designed for small businesses to manage sales, purchases, customers, wholesalers, and financial ledgers with ease.

![Logo](logo.jpg)

## 🚀 Features

### 📦 Inventory Management
- **Stock Tracking**: Keep a real-time record of your items and stock levels.
- **Automated Updates**: Stock is automatically deducted on sales and increased on purchases.
- **Item Management**: Easily add or edit items and their cost prices.

### 👥 Customer & Wholesaler Management
- **Profiles**: Maintain detailed records of customers and wholesalers (Name, Phone, Address).
- **Ledgers**: View professional running-balance ledgers for every contact.
- **Payments**: Record customer receivings and wholesaler payments.
- **Excel Export**: Download any ledger as a professional Excel file for offline record-keeping.

### 🛒 Sales & Purchases
- **Sales Logs**: Record sales with custom pricing and automated total calculation.
- **Purchase Logs**: Track inventory restocks from wholesalers.
- **Transaction History**: View and edit past sales and purchases.

---

## 🛠️ Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Language**: [Python](https://www.python.org/)
- **Database**: [MySQL](https://www.mysql.com/)
- **Data Handling**: [Pandas](https://pandas.pydata.org/)
- **Reports**: [XlsxWriter](https://xlsxwriter.readthedocs.io/)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/MuhammadSaadBandukda/IAS.git
cd IAS
```

### 2. Install Dependencies
It is recommended to use a virtual environment.
```bash
pip install -r requirements.txt
```

### 3. Database Setup
1. Install **MySQL Server** and ensure it's running.
2. Create a database named `sales_ledger`.
3. Configure your credentials in `db.py`:
   ```python
   def get_connection():
       return mysql.connector.connect(
           host="localhost",
           user="your_username",
           password="your_password",
           database="sales_ledger"
       )
   ```

### 4. Create Tables
Run the following SQL commands to set up the schema:

```sql
CREATE DATABASE sales_ledger;
USE sales_ledger;

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    address TEXT
);

CREATE TABLE wholesalers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    address TEXT
);

CREATE TABLE items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    stock INT DEFAULT 0,
    cost_price DECIMAL(10, 2)
);

CREATE TABLE sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    item_id INT,
    quantity INT,
    unit_price DECIMAL(10, 2),
    total_price DECIMAL(10, 2),
    sale_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (item_id) REFERENCES items(id)
);

CREATE TABLE purchases (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wholesaler_id INT,
    item_id INT,
    quantity INT,
    unit_price DECIMAL(10, 2),
    total_price DECIMAL(10, 2),
    purchase_date DATE,
    FOREIGN KEY (wholesaler_id) REFERENCES wholesalers(id),
    FOREIGN KEY (item_id) REFERENCES items(id)
);

CREATE TABLE customer_payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    payment_date DATE,
    amount DECIMAL(10, 2),
    note TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE wholesaler_payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wholesaler_id INT,
    payment_date DATE,
    amount DECIMAL(10, 2),
    note TEXT,
    FOREIGN KEY (wholesaler_id) REFERENCES wholesalers(id)
);
```

---

## 🏃 Running the Application

Start the application using Streamlit:
```bash
streamlit run home.py
```

---

## 📁 Project Structure
- `home.py`: The main entry point and dashboard.
- `db.py`: Database connection configuration.
- `pages/`: Contains all sub-modules for Sales, Purchases, Ledgers, etc.
- `requirements.txt`: Python package requirements.

---

## 🤝 Contributing
Contributions are welcome! If you find a bug or have a feature request, please open an issue or submit a pull request.

---

## 📜 License
This project is open-source. Feel free to use and modify it for your own needs.

---
Built with ❤️ by [Muhammad Saad](https://github.com/MuhammadSaadBandukda)
