# Dataset Card — Pharmacy Management System

## 1. Dataset Source
- **Dataset name:** Pharmacy Sample Database
- **Source:** https://databasesample.com/datasets/pharmacy-sample-database
- **Licence:** CC0 1.0 Public Domain
- **Original format:** CSV ZIP
- **Project format:** CSV
- **Source type:** Adapted extract of the original downloaded dataset.

## 2. Project Dataset Details
- **File:** `data/raw/pharmacy_sales_raw.csv`
- **Records:** 600
- **Columns:** 28 (excluding the index column)
- **One record represents:** One medicine line sold in one pharmacy sale.
- **Download method:** Original CSV ZIP downloaded from the source website and adapted for this project.

## 3. Purpose
The dataset supports the Pharmacy Management System, including sales management, medicine inventory, customer records, supplier management, cashier activities, and payment tracking.

## 4. Privacy
The dataset is used for educational purposes. Personal information is treated as sample data and is not used to identify real customers.

## 5. Data Quality Summary
- Total records: 600
- Exact duplicate rows: 0
- Distinct sales: 600
- Distinct medicines: 10
- Distinct suppliers: 5
- Distinct customers: 226
- Distinct cashiers: 8
- Blank cells: 568

## 6. Data Preparation
The original downloaded ZIP was used as the source. A 600-record CSV extract was prepared for this project. The raw CSV is preserved, while the data is organized into related relational tables through normalization, following the final Pharmacy Management System ERD.