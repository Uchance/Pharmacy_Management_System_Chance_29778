# Data Dictionary – Pharmacy Management System

## 1. Introduction

This data dictionary describes the tables, columns, data types, keys, and constraints of the Pharmacy Management System.

It follows the final approved Entity Relationship Diagram (ERD), which contains ten related tables. The design supports medicine management, suppliers, purchases, sales, customers, employees, cashiers, and payments.

## 2. Database Tables and Attributes

### 2.1 SUPPLIER

Stores information about medicine suppliers.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| supplier_id | NUMBER | PK | Unique supplier identifier |
| supplier_name | VARCHAR2(100) | NOT NULL | Supplier's name |
| phone | VARCHAR2(15) | UQ | Supplier phone number |
| email | VARCHAR2(100) | UQ | Supplier email address |
| address | VARCHAR2(200) | | Supplier's address |

### 2.2 MEDICINE

Stores information about medicines available in the pharmacy.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| medicine_id | NUMBER | PK | Unique medicine identifier |
| supplier_id | NUMBER | FK | Preferred supplier |
| barcode | VARCHAR2(50) | UQ | Unique medicine barcode |
| medicine_name | VARCHAR2(100) | NOT NULL | Medicine name |
| unit_price | NUMBER(10,2) | CK: > 0 | Selling price per unit |
| quantity_in_stock | NUMBER | CK: >= 0 | Available stock quantity |
| expiry_date | DATE | | Medicine expiry date |

### 2.3 EMPLOYEE

Stores information about pharmacy employees.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| employee_id | NUMBER | PK | Unique employee identifier |
| phone | VARCHAR2(15) | UQ | Employee phone number |
| employee_name | VARCHAR2(100) | NOT NULL | Employee's name |
| role | VARCHAR2(50) | | Employee's job role |

### 2.4 CASHIER

Stores information about cashiers who process sales and payments.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| cashier_id | NUMBER | PK | Unique cashier identifier |
| phone | VARCHAR2(15) | UQ | Cashier phone number |
| cashier_name | VARCHAR2(100) | NOT NULL | Cashier's name |

### 2.5 CUSTOMER

Stores information about pharmacy customers.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| customer_id | NUMBER | PK | Unique customer identifier |
| phone | VARCHAR2(15) | UQ | Customer phone number |
| email | VARCHAR2(100) | UQ | Customer email address |
| customer_name | VARCHAR2(100) | NOT NULL | Customer's name |

### 2.6 PURCHASE

Stores medicine purchase transactions from suppliers.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| purchase_id | NUMBER | PK | Unique purchase identifier |
| supplier_id | NUMBER | FK | Supplier involved in the purchase |
| employee_id | NUMBER | FK | Employee responsible for the purchase |
| purchase_date | DATE | NOT NULL | Date of purchase |
| total_amount | NUMBER(10,2) | CK: > 0 | Total purchase amount |

### 2.7 PURCHASE_DETAILS

Stores individual medicines included in each purchase.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| purchase_detail_id | NUMBER | PK | Unique purchase-detail identifier |
| purchase_id | NUMBER | FK | Related purchase |
| medicine_id | NUMBER | FK | Purchased medicine |
| quantity | NUMBER | CK: > 0 | Quantity purchased |
| unit_cost | NUMBER(10,2) | CK: > 0 | Purchase cost per unit |

### 2.8 SALES

Stores pharmacy sales transactions.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| sale_id | NUMBER | PK | Unique sale identifier |
| customer_id | NUMBER | FK, nullable | Customer associated with the sale |
| employee_id | NUMBER | FK | Employee responsible for the sale |
| cashier_id | NUMBER | FK | Cashier processing the sale |
| sale_date | DATE | NOT NULL | Date of sale |
| total_amount | NUMBER(10,2) | CK: > 0 | Total sale amount |

**Note:** `customer_id` is nullable because the ERD specifies `ON DELETE SET NULL`.

### 2.9 SALE_DETAILS

Stores individual medicines included in each sale.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| sale_detail_id | NUMBER | PK | Unique sale-detail identifier |
| sale_id | NUMBER | FK | Related sale |
| medicine_id | NUMBER | FK | Medicine sold |
| quantity | NUMBER | CK: > 0 | Quantity sold |
| unit_price | NUMBER(10,2) | CK: > 0 | Selling price per unit at the time of sale |

**Purpose:** This table connects SALES and MEDICINE. It resolves the many-to-many relationship between sales and medicines.

### 2.10 PAYMENT

Stores payment transactions associated with sales.

| Attribute | Data type | Constraint | Description |
|---|---|---|---|
| payment_id | NUMBER | PK | Unique payment identifier |
| sale_id | NUMBER | FK | Related sale |
| amount | NUMBER(10,2) | CK: > 0 | Amount paid |
| payment_method | VARCHAR2(20) | | Payment method |
| payment_status | VARCHAR2(20) | | Payment result or status |
| payment_date | DATE | | Date payment was made |
| transaction_reference | VARCHAR2(50) | UQ | Unique payment transaction reference |

Payment methods can include CASH, MOBILE_MONEY, and BANK_TRANSFER.

Bank transfers are recorded through the PAYMENT table. A separate BANK table is not included in the final ERD.

## 3. Primary Keys

| Table | Primary key |
|---|---|
| SUPPLIER | supplier_id |
| MEDICINE | medicine_id |
| EMPLOYEE | employee_id |
| CASHIER | cashier_id |
| CUSTOMER | customer_id |
| PURCHASE | purchase_id |
| PURCHASE_DETAILS | purchase_detail_id |
| SALES | sale_id |
| SALE_DETAILS | sale_detail_id |
| PAYMENT | payment_id |

Each primary key uniquely identifies a record in its table.

## 4. Foreign Keys and Referential Actions

| Child table | Foreign key | Referenced table | Delete rule |
|---|---|---|---|
| MEDICINE | supplier_id | SUPPLIER | NO ACTION |
| PURCHASE | supplier_id | SUPPLIER | NO ACTION |
| PURCHASE | employee_id | EMPLOYEE | NO ACTION |
| PURCHASE_DETAILS | purchase_id | PURCHASE | CASCADE |
| PURCHASE_DETAILS | medicine_id | MEDICINE | NO ACTION |
| SALES | customer_id | CUSTOMER | SET NULL |
| SALES | employee_id | EMPLOYEE | NO ACTION |
| SALES | cashier_id | CASHIER | NO ACTION |
| SALE_DETAILS | sale_id | SALES | CASCADE |
| SALE_DETAILS | medicine_id | MEDICINE | NO ACTION |
| PAYMENT | sale_id | SALES | CASCADE |

Foreign keys maintain relationships between tables and prevent invalid references.

## 5. Unique Constraints

| Table | Attribute | Purpose |
|---|---|---|
| SUPPLIER | phone | Prevent duplicate supplier phone numbers |
| SUPPLIER | email | Prevent duplicate supplier email addresses |
| MEDICINE | barcode | Ensure each medicine barcode is unique |
| EMPLOYEE | phone | Prevent duplicate employee phone numbers |
| CASHIER | phone | Prevent duplicate cashier phone numbers |
| CUSTOMER | phone | Prevent duplicate customer phone numbers |
| CUSTOMER | email | Prevent duplicate customer email addresses |
| PAYMENT | transaction_reference | Prevent duplicate payment references |

## 6. Check Constraints

| Table | Attribute | Check condition |
|---|---|---|
| MEDICINE | unit_price | Greater than 0 |
| MEDICINE | quantity_in_stock | Greater than or equal to 0 |
| PURCHASE | total_amount | Greater than 0 |
| PURCHASE_DETAILS | quantity | Greater than 0 |
| PURCHASE_DETAILS | unit_cost | Greater than 0 |
| SALES | total_amount | Greater than 0 |
| SALE_DETAILS | quantity | Greater than 0 |
| SALE_DETAILS | unit_price | Greater than 0 |
| PAYMENT | amount | Greater than 0 |

These constraints prevent invalid quantities and monetary values.

## 7. Relationships and Cardinality

| Relationship | Cardinality | Description |
|---|---|---|
| SUPPLIER – MEDICINE | 1:M | One supplier can supply many medicines. |
| SUPPLIER – PURCHASE | 1:M | One supplier can be involved in many purchases. |
| EMPLOYEE – PURCHASE | 1:M | One employee can handle many purchases. |
| PURCHASE – PURCHASE_DETAILS | 1:M | One purchase can contain multiple medicine lines. |
| MEDICINE – PURCHASE_DETAILS | 1:M | One medicine can appear in many purchase lines. |
| CUSTOMER – SALES | 1:M | One customer can make many sales. |
| EMPLOYEE – SALES | 1:M | One employee can be responsible for many sales. |
| CASHIER – SALES | 1:M | One cashier can process many sales. |
| SALES – SALE_DETAILS | 1:M | One sale can contain multiple medicine lines. |
| MEDICINE – SALE_DETAILS | 1:M | One medicine can appear in many sale lines. |
| SALES – PAYMENT | 1:M | One sale can have multiple payment records. |

## 8. Important Design Notes

1. `SALE_DETAILS` connects `SALES` and `MEDICINE` and stores the quantity and selling price for each medicine line.
2. `PURCHASE_DETAILS` connects `PURCHASE` and `MEDICINE` and stores purchase quantities and costs.
3. `SALES.customer_id` must allow NULL because its relationship uses SET NULL.
4. `PAYMENT.sale_id` is not unique, allowing multiple payment records for one sale.
5. `EMPLOYEE` and `CASHIER` are separate entities in the approved ERD.
6. The `MEDICINE.supplier_id` identifies the preferred supplier, while `PURCHASE.supplier_id` records the supplier involved in a particular purchase.
7. The final design does not include CATEGORY, BANK, PHARMACY, or DISTRICT tables.

## 9. Conclusion

The data dictionary documents all ten tables in the Pharmacy Management System. It defines their attributes, data types, keys, constraints, and relationships.

It follows the final ERD and provides a reference for creating and implementing the relational database in Oracle.
