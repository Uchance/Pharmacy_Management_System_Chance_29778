# Data Dictionary — Pharmacy Management System

This dictionary describes the approved ten-table ERD. Table and column names are written in uppercase to match the logical Oracle schema.

## 1. SUPPLIER

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| supplier_id | NUMBER | PK | Yes | Unique supplier identifier |
| supplier_name | VARCHAR2(100) | — | Yes | Supplier name |
| phone | VARCHAR2(15) | UQ | Yes | Supplier phone number |
| email | VARCHAR2(100) | UQ | Yes | Supplier email |
| address | VARCHAR2(200) | — | Yes | Supplier address |

## 2. MEDICINE

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| medicine_id | NUMBER | PK | Yes | Unique medicine identifier |
| supplier_id | NUMBER | FK → SUPPLIER.supplier_id | Yes | Preferred supplier |
| barcode | VARCHAR2(50) | UQ | Yes | Unique medicine barcode |
| medicine_name | VARCHAR2(100) | — | Yes | Medicine name |
| unit_price | NUMBER(10,2) | CK: > 0 | Yes | Current selling price per unit |
| quantity_in_stock | NUMBER | CK: >= 0 | Yes | Available stock quantity |
| expiry_date | DATE | — | Yes | Medicine expiry date |

## 3. EMPLOYEE

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| employee_id | NUMBER | PK | Yes | Unique employee identifier |
| employee_name | VARCHAR2(100) | — | Yes | Employee name |
| phone | VARCHAR2(15) | UQ | Yes | Employee phone number |
| role | VARCHAR2(50) | — | Yes | Employee's job role |

## 4. CASHIER

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| cashier_id | NUMBER | PK | Yes | Unique cashier identifier |
| cashier_name | VARCHAR2(100) | — | Yes | Cashier name |
| phone | VARCHAR2(15) | UQ | Yes | Cashier phone number |

## 5. PURCHASE

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| purchase_id | NUMBER | PK | Yes | Unique purchase identifier |
| supplier_id | NUMBER | FK → SUPPLIER.supplier_id | Yes | Supplier for this purchase |
| employee_id | NUMBER | FK → EMPLOYEE.employee_id | Yes | Employee responsible for the purchase |
| purchase_date | DATE | — | Yes | Purchase date |
| total_amount | NUMBER(10,2) | CK: > 0 | Yes | Total purchase amount |

## 6. PURCHASE_DETAILS

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| purchase_detail_id | NUMBER | PK | Yes | Unique purchase-line identifier |
| purchase_id | NUMBER | FK → PURCHASE.purchase_id | Yes | Parent purchase |
| medicine_id | NUMBER | FK → MEDICINE.medicine_id | Yes | Medicine purchased |
| quantity | NUMBER | CK: > 0 | Yes | Quantity purchased |
| unit_cost | NUMBER(10,2) | CK: > 0 | Yes | Purchase cost per unit |

## 7. CUSTOMER

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| customer_id | NUMBER | PK | Yes | Unique customer identifier |
| customer_name | VARCHAR2(100) | — | Yes | Customer name |
| phone | VARCHAR2(15) | UQ | Yes | Customer phone number |
| email | VARCHAR2(100) | UQ | Yes | Customer email |

## 8. SALES

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| sale_id | NUMBER | PK | Yes | Unique sale identifier |
| customer_id | NUMBER | FK → CUSTOMER.customer_id; SET NULL | No | Customer making the purchase; may be null if customer is deleted |
| employee_id | NUMBER | FK → EMPLOYEE.employee_id | Yes | Employee responsible for the sale |
| cashier_id | NUMBER | FK → CASHIER.cashier_id | Yes | Cashier processing the sale |
| sale_date | DATE | — | Yes | Date of sale |
| total_amount | NUMBER(10,2) | CK: > 0 | Yes | Total sale amount |

## 9. SALE_DETAILS

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| sale_detail_id | NUMBER | PK | Yes | Unique sale-line identifier |
| sale_id | NUMBER | FK → SALES.sale_id | Yes | Parent sale |
| medicine_id | NUMBER | FK → MEDICINE.medicine_id | Yes | Medicine sold |
| quantity | NUMBER | CK: > 0 | Yes | Quantity sold |
| unit_price | NUMBER(10,2) | CK: > 0 | Yes | Selling price per unit at the time of sale |

## 10. PAYMENT

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| payment_id | NUMBER | PK | Yes | Unique payment identifier |
| sale_id | NUMBER | FK → SALES.sale_id | Yes | Sale associated with the payment |
| amount | NUMBER(10,2) | CK: > 0 | Yes | Amount paid |
| payment_method | VARCHAR2(20) | CK: CASH, MOBILE_MONEY, BANK_TRANSFER | Yes | Method used to pay |
| payment_status | VARCHAR2(20) | CK: PAID, PENDING | Yes | Payment status |
| payment_date | DATE | — | Yes | Payment date |
| transaction_reference | VARCHAR2(50) | UQ | Yes | Unique payment transaction reference |

## 11. Foreign-Key Relationships and Delete Rules

| Parent table | Child table | Foreign key | Cardinality | Delete rule |
|---|---|---|---|---|
| SUPPLIER | MEDICINE | MEDICINE.supplier_id | 1 : 0..* | NO ACTION |
| SUPPLIER | PURCHASE | PURCHASE.supplier_id | 1 : 0..* | NO ACTION |
| EMPLOYEE | PURCHASE | PURCHASE.employee_id | 1 : 0..* | NO ACTION |
| PURCHASE | PURCHASE_DETAILS | PURCHASE_DETAILS.purchase_id | 1 : 1..* | CASCADE |
| MEDICINE | PURCHASE_DETAILS | PURCHASE_DETAILS.medicine_id | 1 : 0..* | NO ACTION |
| CUSTOMER | SALES | SALES.customer_id | 1 : 0..* | SET NULL |
| EMPLOYEE | SALES | SALES.employee_id | 1 : 0..* | NO ACTION |
| CASHIER | SALES | SALES.cashier_id | 1 : 0..* | NO ACTION |
| SALES | SALE_DETAILS | SALE_DETAILS.sale_id | 1 : 1..* | CASCADE |
| MEDICINE | SALE_DETAILS | SALE_DETAILS.medicine_id | 1 : 0..* | NO ACTION |
| SALES | PAYMENT | PAYMENT.sale_id | 1 : 0..* | CASCADE |

## 12. Design Notes

- CUSTOMER is optional on a sale because SALES.customer_id uses SET NULL.
- EMPLOYEE and CASHIER are separate entities and must not be treated as interchangeable.
- MEDICINE.supplier_id identifies the preferred supplier; PURCHASE.supplier_id identifies the supplier for a specific purchase.
- PAYMENT.sale_id is not unique, so a sale can have multiple payment records.
- BANK is not a separate entity. Bank transfers are represented by PAYMENT.payment_method = BANK_TRANSFER and the payment transaction reference.
- PURCHASE_DETAILS and SALE_DETAILS resolve the many-to-many relationships between their transaction headers and MEDICINE.
- The minimum-one detail requirement shown by 1..* is a business rule. A foreign key alone does not guarantee that every purchase or sale has at least one detail row; enforce it through application logic or an appropriate database mechanism.
- The source CSV does not contain all fields needed for every table. In particular, purchase data and a separate responsible employee identifier require a separately documented source or clearly identified sample records.
