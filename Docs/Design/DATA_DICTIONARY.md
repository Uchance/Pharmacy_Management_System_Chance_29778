# Data Dictionary — Pharmacy Management System

This dictionary describes the seven-table design aligned with the medicine-sales, payment, stock-checking and supplier-replenishment process. Table and column names are written in uppercase to match the logical Oracle schema.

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
| supplier_id | NUMBER | FK → SUPPLIER.supplier_id | Yes | Supplier associated with the medicine |
| barcode | VARCHAR2(50) | UQ | Yes | Unique medicine barcode |
| medicine_name | VARCHAR2(100) | — | Yes | Medicine name |
| unit_price | NUMBER(10,2) | CK: > 0 | Yes | Current selling price per unit |
| quantity_in_stock | NUMBER | CK: >= 0 | Yes | Available stock quantity |
| expiry_date | DATE | — | Yes | Medicine expiry date |

## 3. CUSTOMER

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| customer_id | NUMBER | PK | Yes | Unique customer identifier |
| customer_name | VARCHAR2(100) | — | Yes | Customer name |
| phone | VARCHAR2(15) | UQ | Yes | Customer phone number |
| email | VARCHAR2(100) | UQ | Yes | Customer email |

## 4. CASHIER

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| cashier_id | NUMBER | PK | Yes | Unique cashier identifier |
| cashier_name | VARCHAR2(100) | — | Yes | Cashier name |
| phone | VARCHAR2(15) | UQ | Yes | Cashier phone number |

## 5. SALES

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| sale_id | NUMBER | PK | Yes | Unique sale identifier |
| customer_id | NUMBER | FK → CUSTOMER.customer_id; SET NULL | No | Customer making the purchase; may be null if customer is deleted |
| cashier_id | NUMBER | FK → CASHIER.cashier_id | Yes | Cashier processing the sale |
| sale_date | DATE | — | Yes | Date of sale |
| total_amount | NUMBER(10,2) | CK: > 0 | Yes | Total sale amount |

## 6. SALE_DETAILS

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| sale_detail_id | NUMBER | PK | Yes | Unique sale-line identifier |
| sale_id | NUMBER | FK → SALES.sale_id | Yes | Parent sale |
| medicine_id | NUMBER | FK → MEDICINE.medicine_id | Yes | Medicine sold |
| quantity | NUMBER | CK: > 0 | Yes | Quantity sold |
| unit_price | NUMBER(10,2) | CK: > 0 | Yes | Selling price per unit at the time of sale |

## 7. PAYMENT

| Column | Data type | Key / constraint | Required | Meaning |
|---|---|---|---|---|
| payment_id | NUMBER | PK | Yes | Unique payment identifier |
| sale_id | NUMBER | FK → SALES.sale_id | Yes | Sale associated with the payment |
| amount | NUMBER(10,2) | CK: > 0 | Yes | Amount paid |
| payment_method | VARCHAR2(20) | CK: CASH, MOBILE_MONEY, BANK_TRANSFER | Yes | Method used to pay |
| payment_status | VARCHAR2(20) | CK: PAID, PENDING | Yes | Payment status |
| payment_date | DATE | — | Yes | Payment date |
| transaction_reference | VARCHAR2(50) | UQ | Yes | Unique payment transaction reference |

## 8. Foreign-Key Relationships and Delete Rules

| Parent table | Child table | Foreign key | Cardinality | Delete rule |
|---|---|---|---|---|
| SUPPLIER | MEDICINE | MEDICINE.supplier_id | 1 : 0..* | NO ACTION |
| CUSTOMER | SALES | SALES.customer_id | 1 : 0..* | SET NULL |
| CASHIER | SALES | SALES.cashier_id | 1 : 0..* | NO ACTION |
| SALES | SALE_DETAILS | SALE_DETAILS.sale_id | 1 : 1..* | CASCADE |
| MEDICINE | SALE_DETAILS | SALE_DETAILS.medicine_id | 1 : 0..* | NO ACTION |
| SALES | PAYMENT | PAYMENT.sale_id | 1 : 0..* | CASCADE |

## 9. Design Notes

- CUSTOMER is optional on a sale because SALES.customer_id uses SET NULL.
- CASHIER records the staff member processing the sale. Pharmacist and stock-manager identities are not separately recorded in this seven-table scope.
- MEDICINE.supplier_id identifies the supplier associated with the medicine. Stock quantity and expiry date are maintained in MEDICINE.
- BANK is not a separate entity. Bank transfers are represented by PAYMENT.payment_method = BANK_TRANSFER and the payment transaction reference.
- PAYMENT.sale_id is not unique, so a sale can have multiple payment records.
- SALE_DETAILS resolves the many-to-many relationship between SALES and MEDICINE.
- Supplier replenishment is represented in the process and supplier/medicine relationship. This design does not store purchase-order or goods-received transactions.
- The minimum-one detail requirement shown by 1..* is a business rule. A foreign key alone does not guarantee that every sale has at least one detail row; enforce it through application logic or an appropriate database mechanism.
- The raw CSV contains additional fields that are outside this seven-table design. The raw file remains unchanged; any cleaning and mapping must be documented separately.
