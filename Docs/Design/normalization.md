# Data Normalization — Pharmacy Management System

## 1. Introduction

Normalization organizes data into related tables to reduce unnecessary duplication, prevent insertion, update and deletion anomalies, and maintain data integrity. The approved database design is organized to Third Normal Form (3NF).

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
- employee_id (FK)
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

The purchasing process is modeled in the same way through PURCHASE and PURCHASE_DETAILS.

## 5. Third Normal Form (3NF)

A relation is in 3NF when it is in 2NF and non-key attributes depend on the key, the whole key, and nothing but the key. Descriptive details about suppliers, medicines, customers, employees and cashiers are stored in their own tables rather than repeated in transaction tables.

The approved 3NF design contains these ten tables:

1. **SUPPLIER** — supplier contact and address details.
2. **MEDICINE** — medicine details and its preferred supplier.
3. **EMPLOYEE** — employee details and role.
4. **CASHIER** — cashier details.
5. **PURCHASE** — purchase header, supplier, responsible employee and date.
6. **PURCHASE_DETAILS** — medicines and quantities in each purchase.
7. **CUSTOMER** — customer contact details.
8. **SALES** — sale header, customer, responsible employee, cashier and date.
9. **SALE_DETAILS** — medicines and quantities in each sale.
10. **PAYMENT** — payment amount, method, status, date and transaction reference.

The full attributes, data types, keys, constraints and relationships are documented in `DATA_DICTIONARY.md` and `relational_schema.md`.

## 6. Many-to-Many Relationships

Two many-to-many relationships are resolved using junction/detail tables:

- PURCHASE and MEDICINE are connected through PURCHASE_DETAILS.
- SALES and MEDICINE are connected through SALE_DETAILS.

Each detail table records the quantity and the applicable unit cost or selling price.

## 7. Source-to-Model Limitations

The raw CSV is primarily a sales dataset. It does not provide complete purchase transactions, a separate employee identifier for the responsible employee, or all payment attributes in the final design. Therefore:

- PURCHASE and PURCHASE_DETAILS are part of the approved database design, but their records must come from a separately documented source or clearly identified sample data.
- SALES.employee_id must not be populated by assuming that the source cashier_id is the employee_id. CASHIER and EMPLOYEE remain separate entities in the approved ERD.
- The raw fields pharmacy_id, pharmacy_name, district, item category and bank_name are retained in the raw file. They are not separate entities or attributes in the approved ten-table ERD and are outside its current scope.
- Missing sale dates and duplicate rows must be addressed in a documented cleaning step before loading.
- The source file must not be silently changed during normalization.

The project owner confirms downloading the dataset from the cited Database Sample page. The current project CSV is a 600-row, 34-column extract/adaptation rather than the full dataset described on the source page. The source page states that its own datasets are released under CC0 1.0.

## 8. Benefits and Conclusion

The 3NF design reduces repeated descriptive data, separates transaction headers from their line items, and uses primary and foreign keys to maintain relationships. It provides a consistent foundation for the Oracle implementation while documenting the limits of the available source data.
