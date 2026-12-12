# Pharmacy Management System — Data Dictionary

**Student:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database User:** CHANCE_ADMIN  
**PDB:** TUE_29778_CHANCE_PHARM_DB  
**Tablespace:** PHARM_DATA

## 1. Database Overview

The Pharmacy Management System database manages suppliers, medicines, customers, cashiers, sales, sale details and payments. It contains seven related tables.

All seven tables are stored in the `PHARM_DATA` tablespace.

## 2. Table Descriptions and Justification

| Table | Purpose and justification |
|---|---|
| SUPPLIER | Stores supplier contact information. Separating suppliers avoids repeating supplier details for every medicine. |
| MEDICINE | Stores medicine names, barcodes, prices, stock quantities, expiry dates and supplier references. |
| CUSTOMER | Stores customer contact information separately from sales. |
| CASHIER | Stores cashier information for identifying employees responsible for sales. |
| SALES | Records each sale, its date, total amount, customer and cashier. |
| SALE_DETAILS | Records individual medicines and quantities in each sale. It resolves the many-to-many relationship between SALES and MEDICINE. |
| PAYMENT | Stores payment details, including method, amount, date, transaction reference and status. |

## 3. Normalization

The database follows the principles of Third Normal Form (3NF):

- **First Normal Form (1NF):** Each column stores a single value, and each table has a primary key.
- **Second Normal Form (2NF):** Non-key attributes depend on the complete primary key. The SALE_DETAILS table uses a single-column surrogate primary key and a unique constraint on SALE_ID and MEDICINE_ID.
- **Third Normal Form (3NF):** Non-key attributes depend on the key and not on other non-key attributes. Supplier, customer, cashier, medicine, sale and payment information are separated into appropriate tables.

The SALE_DETAILS table resolves the many-to-many relationship between SALES and MEDICINE.

## 4. Column Data Dictionary

### 4.1 SUPPLIER

**Purpose:** Stores medicine supplier information.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| SUPPLIER_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique supplier identifier. |
| SUPPLIER_NAME | VARCHAR2(100) | No | NOT NULL | Supplier's name. |
| PHONE | VARCHAR2(20) | No | UNIQUE, NOT NULL | Supplier telephone number. |
| EMAIL | VARCHAR2(100) | No | UNIQUE, NOT NULL | Supplier email address. |
| ADDRESS | VARCHAR2(150) | No | NOT NULL | Supplier address. |

### 4.2 MEDICINE

**Purpose:** Stores medicine details and stock information.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| MEDICINE_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique medicine identifier. |
| SUPPLIER_ID | NUMBER(10,0) | No | FK, NOT NULL | References SUPPLIER. |
| BARCODE | VARCHAR2(50) | No | UNIQUE, NOT NULL | Unique medicine barcode. |
| MEDICINE_NAME | VARCHAR2(100) | No | NOT NULL | Medicine name. |
| UNIT_PRICE | NUMBER(10,2) | No | CHECK > 0, NOT NULL | Price per unit. |
| QUANTITY_IN_STOCK | NUMBER(10,0) | No | CHECK >= 0, DEFAULT 0 | Available stock quantity. |
| EXPIRY_DATE | DATE | Yes | Nullable | Expiry date when supplied; NULL when the source does not provide it. |

### 4.3 CUSTOMER

**Purpose:** Stores customer contact information.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| CUSTOMER_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique customer identifier. |
| CUSTOMER_NAME | VARCHAR2(100) | No | NOT NULL | Customer's full name. |
| PHONE | VARCHAR2(20) | No | UNIQUE, NOT NULL | Customer telephone number. |
| EMAIL | VARCHAR2(100) | No | UNIQUE, NOT NULL | Customer email address. |

### 4.4 CASHIER

**Purpose:** Stores cashier information.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| CASHIER_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique cashier identifier. |
| CASHIER_NAME | VARCHAR2(100) | No | NOT NULL | Cashier's name. |
| PHONE | VARCHAR2(20) | No | UNIQUE, NOT NULL | Cashier telephone number. |

### 4.5 SALES

**Purpose:** Records customer sales and the cashier responsible.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| SALE_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique sale identifier. |
| CUSTOMER_ID | NUMBER(10,0) | Yes | FK, ON DELETE SET NULL | References CUSTOMER; allows a sale to remain if its customer is deleted. |
| CASHIER_ID | NUMBER(10,0) | No | FK, NOT NULL | References CASHIER. |
| SALE_DATE | DATE | No | DEFAULT SYSDATE | Date and time of sale. |
| TOTAL_AMOUNT | NUMBER(10,2) | No | CHECK > 0, NOT NULL | Total sale amount. |

### 4.6 SALE_DETAILS

**Purpose:** Stores the medicines and quantities included in each sale.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| SALE_DETAIL_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique sale-detail identifier. |
| SALE_ID | NUMBER(10,0) | No | FK, CASCADE, NOT NULL | References SALES. |
| MEDICINE_ID | NUMBER(10,0) | No | FK, NOT NULL | References MEDICINE. |
| QUANTITY | NUMBER(10,0) | No | CHECK > 0, NOT NULL | Quantity of medicine sold. |
| UNIT_PRICE | NUMBER(10,2) | No | CHECK > 0, NOT NULL | Medicine unit price at the time of sale. |

A unique constraint on (SALE_ID, MEDICINE_ID) prevents the same medicine from appearing more than once in the same sale.

### 4.7 PAYMENT

**Purpose:** Records payments made for sales.

| Column | Data type | Null? | Constraint/default | Description |
|---|---|---|---|---|
| PAYMENT_ID | NUMBER(10,0) | No | PK, identity BY DEFAULT | Unique payment identifier. |
| SALE_ID | NUMBER(10,0) | No | FK, UNIQUE, CASCADE | References SALES; one payment record per sale. |
| PAYMENT_METHOD | VARCHAR2(50) | No | CHECK, NOT NULL | CASH, BANK_TRANSFER or MOBILE_MONEY. |
| PAYMENT_DATE | DATE | No | DEFAULT SYSDATE | Payment date and time. |
| TRANSACTION_REF | VARCHAR2(50) | Yes | UNIQUE | Optional transaction reference. |
| AMOUNT | NUMBER(12,2) | No | CHECK > 0, NOT NULL | Payment amount. |
| PAYMENT_STATUS | VARCHAR2(20) | No | CHECK, DEFAULT 'PENDING' | PAID or PENDING. |

## 5. Primary Keys and Foreign Keys

| Table | Primary key | Foreign key |
|---|---|---|
| SUPPLIER | SUPPLIER_ID | None |
| MEDICINE | MEDICINE_ID | SUPPLIER_ID |
| CUSTOMER | CUSTOMER_ID | None |
| CASHIER | CASHIER_ID | None |
| SALES | SALE_ID | CUSTOMER_ID, CASHIER_ID |
| SALE_DETAILS | SALE_DETAIL_ID | SALE_ID, MEDICINE_ID |
| PAYMENT | PAYMENT_ID | SALE_ID |

All seven primary keys are generated using Oracle identity columns with `GENERATED BY DEFAULT AS IDENTITY`.

## 6. Referential Integrity and Delete Rules

| Foreign key | Referenced table | Delete rule |
|---|---|---|
| FK_MEDICINE_SUPPLIER | SUPPLIER | NO ACTION |
| FK_PAYMENT_SALES | SALES | CASCADE |
| FK_SALES_CASHIER | CASHIER | NO ACTION |
| FK_SALES_CUSTOMER | CUSTOMER | SET NULL |
| FK_DETAILS_MEDICINE | MEDICINE | NO ACTION |
| FK_DETAILS_SALES | SALES | CASCADE |

## 7. Integrity Constraints

The database uses:

- **Primary key constraints:** Ensure each record is uniquely identified.
- **Foreign key constraints:** Maintain relationships between tables.
- **Unique constraints:** Prevent duplicate phone numbers, email addresses, barcodes, payment references and specified sale relationships.
- **Check constraints:** Validate positive prices and amounts, non-negative stock, positive sale quantities, allowed payment methods and payment statuses.
- **NOT NULL constraints:** Ensure required fields contain values.
- **Default values:** Automatically set stock to zero, sale and payment dates to the current date, and payment status to PENDING.

## 8. Conclusion

The seven-table database provides a structured foundation for managing pharmacy operations. Primary keys, foreign keys, unique constraints, check constraints and default values support data accuracy and referential integrity. The normalized design reduces unnecessary duplication and supports reliable reporting and transaction management.