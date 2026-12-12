# Data Normalization — Pharmacy Management System

## 1. Introduction

Normalization organizes data into related tables to reduce unnecessary duplication, prevent insertion, update and deletion anomalies, and maintain data integrity. The seven-table database design is organized to Third Normal Form (3NF).

## 2. Source Data and Unnormalized Form (UNF)

The raw project file is `Data/Raw/pharmacy_management_dataset.csv`. It contains 600 records and 34 columns. Each raw record represents one sale and can contain up to three medicine item groups: `item1`, `item2`, and `item3`.

The repeating medicine groups are not a suitable final relational structure because each sale can contain several sets of medicine attributes in the same row.

The inspected file contains 12 exact duplicate rows, 588 distinct sale IDs, 37 missing sale dates, 4,346 blank cells, and 1,241 non-empty medicine item groups. Some blanks are expected where a sale contains fewer than three items or a payment method does not require a bank name.

## 3. First Normal Form (1NF)

A relation is in 1NF when each field contains one atomic value and repeating groups are removed.

To transform the source data into 1NF, the three repeating item groups are unpivoted. Each non-empty medicine group becomes an individual sale-line record, associated with its original sale.

Example:

| sale_id | customer_id | cashier_id | medicine_id | quantity | unit_price |
|---|---|---|---|---:|---:|
| SAL00001 | CUS0019 | EMP005 | MED003 | 1 | 500 |
| SAL00001 | CUS0019 | EMP005 | MED004 | 5 | 700 |
| SAL00001 | CUS0019 | EMP005 | MED002 | 1 | 1200 |

The 1,241 non-empty medicine groups become 1,241 sale-line records before any additional cleaning or deduplication. The raw CSV remains preserved and is not overwritten.

## 4. Second Normal Form (2NF)

A relation is in 2NF when it is in 1NF and every non-key attribute depends on the whole candidate key, not only part of it.

Sale header information is separated from medicine-line information:

**SALES**
- sale_id (PK)
- customer_id (FK)
- cashier_id (FK)
- sale_date
- total_amount

**SALE_DETAILS**
- sale_detail_id (PK)
- sale_id (FK)
- medicine_id (FK)
- quantity
- unit_price

The sale date and customer/cashier references describe the sale as a whole. The medicine, quantity and selling price describe an individual line. Separating them avoids repeating sale-header details for every medicine in a sale.

## 5. Third Normal Form (3NF)

A relation is in 3NF when it is in 2NF and non-key attributes depend on the key, the whole key, and nothing but the key. Descriptive details about suppliers, medicines, customers and cashiers are stored in their own tables rather than repeated in transaction tables.

The final 3NF design contains these seven tables:

1. **SUPPLIER** — supplier contact and address details.
2. **MEDICINE** — medicine details, associated supplier, stock quantity and expiry date.
3. **CUSTOMER** — customer contact details.
4. **CASHIER** — cashier details.
5. **SALES** — sale header, customer, cashier and date.
6. **SALE_DETAILS** — medicines and quantities in each sale.
7. **PAYMENT** — payment amount, method, status, date and transaction reference.

The full attributes, data types, keys, constraints and relationships are documented in `DATA_DICTIONARY.md` and `relational_schema.md`.

## 6. Many-to-Many Relationship

The many-to-many relationship between SALES and MEDICINE is resolved using SALE_DETAILS. Each detail record identifies one medicine in one sale and records the quantity and selling price. A sale can contain multiple medicines, and a medicine can appear in many sales.

## 7. Business-Process and Source-to-Model Scope

The seven tables support the main process:

- CUSTOMER stores customer details.
- CASHIER identifies the cashier who processes the sale and payment.
- MEDICINE stores medicine details, stock quantity and expiry date for availability and stock checks.
- SUPPLIER identifies the supplier associated with a medicine for replenishment.
- SALES and SALE_DETAILS record the sale and its medicine lines.
- PAYMENT records the payment method and status, including bank transfer.

The bank/payment service is an external actor in the process, not a separate database table. Pharmacist and stock-manager activities are shown in the business process but their individual identities and actions are not recorded in this seven-table design.

This scope does not include purchase orders, purchase details, stock-movement history, or a separate employee table. If the system later needs to track supplier orders or audit each stock change, those would require additional tables and a revised scope.

The raw CSV also contains fields outside the seven-table design, including pharmacy and district details and item categories. These remain in the unchanged raw source file and are not automatically added as entities. Missing sale dates and duplicate rows must be addressed in a documented cleaning step before loading.

The project owner confirms downloading the dataset from the cited Database Sample page. The current project CSV is a 600-row, 34-column extract/adaptation rather than the full dataset described on the source page. The source page states that its own datasets are released under CC0 1.0.

## 8. Benefits and Conclusion

The seven-table 3NF design reduces repeated descriptive data, separates sale headers from sale lines, and uses primary and foreign keys to maintain relationships. It stays focused on the business process currently in scope while preserving the raw dataset unchanged.
