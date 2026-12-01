"""
Bank Transactions Analysis - data quality checks and cleaning

Loads customer and transaction tables, checks data quality
(missing values, duplicates, invalid amounts, unknown customers)
and cleans the data for further analysis.
"""
import pandas as pd

# In Google Colab you can mount Drive and point to the files there instead:
# from google.colab import drive
# drive.mount('/content/drive')
# CUSTOMERS_PATH = '/content/drive/My Drive/databank_customers.csv'
# TRANSACTIONS_PATH = '/content/drive/My Drive/databank_transactions.csv'
CUSTOMERS_PATH = "data/databank_customers.csv"
TRANSACTIONS_PATH = "data/databank_transactions.csv"

customers = pd.read_csv(CUSTOMERS_PATH)
transactions = pd.read_csv(TRANSACTIONS_PATH)

# --------------------------------------------------
# 1. Overview
# --------------------------------------------------
print("Customers:", customers.shape)
print("Transactions:", transactions.shape)
transactions.info()
customers.info()

# --------------------------------------------------
# 2. Data quality checks
# --------------------------------------------------
print("\nMissing values (transactions):\n", transactions.isnull().sum())
print("\nMissing values (customers):\n", customers.isnull().sum())

print("\nDuplicates (transactions):", transactions.duplicated().sum())
print("Duplicates (customers):", customers.duplicated().sum())

print("\nCustomers by city (raw):")
print(customers["city"].value_counts())

print("\nTransactions with amount <= 0:",
      transactions[transactions["amount_azn"] <= 0].shape[0])

unknown_id = ~transactions["customer_id"].isin(customers["customer_id"])
print("Transactions from customers missing in the customer table:", unknown_id.sum())

print("\nPeriod:",
      transactions["transaction_datetime"].min(), "-",
      transactions["transaction_datetime"].max())

# --------------------------------------------------
# 3. Cleaning
# --------------------------------------------------
# Remove duplicate transactions
transactions = transactions.drop_duplicates()

# Keep only transactions with a positive amount
n_before = len(transactions)
tx = transactions[transactions["amount_azn"] > 0].copy()
n_bad_amount = n_before - len(tx)
print("\nRemoved transactions with non-positive amount:", n_bad_amount)

# Fill missing categories
tx["category"] = tx["category"].fillna("unknown")
print("Missing values after cleaning:\n", tx.isnull().sum())

# Standardize city names (e.g. 'baki', 'BAKI', ' Bakı' -> 'Bakı')
city_map = {
    "baki": "Bakı", "bakı": "Bakı",
    "sumqayit": "Sumqayıt", "sumqayıt": "Sumqayıt",
    "gence": "Gəncə", "gəncə": "Gəncə",
}
city_key = customers["city"].str.strip().str.lower()
customers["city"] = city_key.map(city_map).fillna(city_key.str.title())
print("\nCustomers by city (cleaned):")
print(customers["city"].value_counts())
