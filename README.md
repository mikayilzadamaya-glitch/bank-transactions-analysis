# Bank Transactions Analysis

Data quality checks and cleaning for a bank customers and transactions dataset (AZN amounts).

## What the script does
- Inspects both tables (shape, types, missing values)
- Detects **duplicate** records
- Finds transactions with **zero or negative amounts**
- Finds transactions whose `customer_id` is **missing from the customer table**
- Fills missing categories and removes invalid rows
- Standardizes inconsistent city names (`Baki`, `BAKI`, `bakı`, ` Bakı` -> `Bakı`)

## Data
Two CSV files placed in the `data/` folder:
- `databank_customers.csv`: `customer_id`, `city`, ...
- `databank_transactions.csv`: `customer_id`, `amount_azn`, `category`, `transaction_datetime`, ...

<!-- Add here where the data comes from (course dataset / synthetic). Do not upload real customer data. -->

## Tools
Python, pandas

## How to run
```bash
pip install -r requirements.txt
python bank_data_cleaning.py
```

## Next steps
- Analyze spending by category and city
- Build monthly transaction trends and customer segments
