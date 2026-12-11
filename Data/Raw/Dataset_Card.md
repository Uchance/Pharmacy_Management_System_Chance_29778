# Dataset Card — Pharmacy Management System

## 1. Dataset Source

- **Dataset name:** Pharmacy Sample Database
- **Source:** https://databasesample.com/datasets/pharmacy-sample-database
- **Licence:** CC0 1.0 Public Domain
- **Original download format:** CSV ZIP
- **Project format:** CSV
- **Source type:** Adapted extract of the original downloaded dataset.

## 2. Project Dataset Details

- **File:** `pharmacy_management_dataset.csv`
- **Repository location:** `Data/Raw/`
- **Records:** 600
- **Columns:** 34
- **One record represents:** One pharmacy sale, which can contain up to three medicine item groups.
- **Download method:** The original CSV ZIP was downloaded from Database Sample and an extract was prepared for this project.

## 3. Purpose

The dataset supports the design of a Pharmacy Management System for managing sales, medicines, suppliers, customers, cashiers, and payment information.

## 4. Privacy

The dataset contains sample and anonymised customer information. It is used for educational purposes and is not intended to identify real customers.

## 5. Data Quality Summary

Based on the project CSV:

- Total records: 600
- Total columns: 34
- Exact duplicate rows: 12
- Distinct sale IDs: 588
- Missing sale dates: 37
- Blank cells: 4,346
- Medicine lines represented: 1,241
- Distinct medicines: 12
- Distinct suppliers: 5
- Distinct customers: 168
- Distinct cashiers: 6
- Distinct pharmacies: 4

Some blank fields are expected because a sale may contain fewer than three medicine items. Bank names are also not applicable to cash and mobile-money payments.

## 6. Data Preparation and Limitations

The CSV is preserved as the project's raw input dataset. During normalization, the repeated medicine groups will be separated into individual sale-detail records.

The dataset mainly supports sales-related entities. It does not provide all the information required to populate every field in the final relational design. Purchase records and certain transaction details may therefore require separately documented sample data.

The final relational design follows the approved Pharmacy Management System ERD and is organized into ten related tables.
