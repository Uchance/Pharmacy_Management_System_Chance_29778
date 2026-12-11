# Data Normalization — Pharmacy Management System

## 1. Introduction

Normalization is the process of organizing data into related tables to reduce duplication, prevent update anomalies, and maintain data integrity.

The Pharmacy Management System uses a relational database designed to reach Third Normal Form (3NF). The design supports medicine inventory, purchases, sales, customers, employees, cashiers, suppliers, and bank payments.

## 2. Unnormalized Form (UNF)

The original pharmacy sales dataset contains information about sales, customers, cashiers, medicines, and payment methods in a wide CSV structure.

A sale can contain several medicine items in the same record. This creates repeating groups and makes the data difficult to manage.

Example:

| sale_id | customer_name | cashier_name | medicine_1 | quantity_1 | medicine_2 | quantity_2 |
|---|---|---|---|---:|---|---:|
| 1 | Customer 001 | Cashier 01 | Paracetamol | 2 | Ibuprofen | 1 |
| 2 | Customer 002 | Cashier 02 | Amoxicillin | 3 | — | — |

### Problems in UNF

- Repeating medicine columns.
- Duplicate customer and cashier information.
- Difficulties updating medicine information.
- Difficulty maintaining consistent records.

## 3. First Normal Form (1NF)

A table is in First Normal Form when:
- Each column contains atomic values.
- There are no repeating groups.
- Each record can be uniquely identified.

To achieve 1NF, each medicine sold is represented as a separate sale-detail record.

Example:

| sale_id | customer_id | cashier_id | medicine_id | quantity | unit_price |
|---|---|---|---|---:|---:|
| 1 | 1 | 1 | 101 | 2 | 500 |
| 1 | 1 | 1 | 102 | 1 | 800 |
| 2 | 2 | 2 | 103 | 3 | 1200 |

Each row now represents one medicine line in a sale.

## 4. Second Normal Form (2NF)

A table is in Second Normal Form when:
- It is already in 1NF.
- Every non-key attribute depends on the whole primary key.
- Partial dependencies are removed.

The design separates sale information from medicine-line information.

For example:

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

Medicine information is stored separately in MEDICINE, while customer, cashier, and employee information are stored in their respective tables.

## 5. Third Normal Form (3NF)

A table is in Third Normal Form when:
- It is already in 2NF.
- It contains no transitive dependencies.
- Non-key attributes depend only on the primary key.

The final database separates information into the following ten related tables.

### Final relational tables

**1. SUPPLIER**
- supplier_id (PK)
- supplier_name
- phone (UQ)
- email (UQ)
- address

**2. MEDICINE**
- medicine_id (PK)
- supplier_id (FK)
- barcode (UQ)
- medicine_name
- unit_price
- quantity_in_stock
- expiry_date

**3. EMPLOYEE**
- employee_id (PK)
- employee_name
- phone (UQ)
- email (UQ)
- role

**4. CUSTOMER**
- customer_id (PK)
- customer_name
- phone (UQ)
- email (UQ)

**5. CASHIER**
- cashier_id (PK)
- cashier_name
- phone (UQ)

**6. PURCHASE**
- purchase_id (PK)
- supplier_id (FK)
- employee_id (FK)
- purchase_date
- total_amount

**7. PURCHASE_DETAILS**
- purchase_detail_id (PK)
- purchase_id (FK)
- medicine_id (FK)
- quantity
- unit_cost

**8. SALES**
- sale_id (PK)
- customer_id (FK)
- employee_id (FK)
- cashier_id (FK)
- sale_date
- total_amount

**9. SALE_DETAILS**
- sale_detail_id (PK)
- sale_id (FK)
- medicine_id (FK)
- quantity
- unit_price

**10. PAYMENT**
- payment_id (PK)
- sale_id (FK)
- amount
- payment_method
- payment_status
- payment_date
- transaction_reference (UQ)

## 6. Many-to-Many Relationships

Two many-to-many relationships are resolved using detail tables:

- PURCHASE and MEDICINE are connected through PURCHASE_DETAILS.
- SALES and MEDICINE are connected through SALE_DETAILS.

Each detail table stores the quantity and applicable unit cost or selling price.

## 7. Benefits of Normalization

The 3NF design:
- Reduces unnecessary data duplication.
- Improves data consistency.
- Prevents insertion, update, and deletion anomalies.
- Maintains relationships through primary and foreign keys.
- Supports inventory, purchasing, sales, and payment management.
- Makes the database easier to maintain and query.

## 8. Conclusion

The Pharmacy Management System database is organized into ten related tables. The design separates customer, employee, cashier, supplier, medicine, purchase, sales, and payment information. The detail tables resolve many-to-many relationships, and the structure provides a foundation for implementing the system in Oracle Database.
