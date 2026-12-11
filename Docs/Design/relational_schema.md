# Pharmacy Management System – Relational Schema

## 1. Introduction

This document presents the relational schema for the Pharmacy Management System. It translates the final Entity Relationship Diagram (ERD) into relational tables, identifying primary keys, foreign keys, unique constraints, check constraints, and referential actions.

The database design contains ten related tables and follows Third Normal Form (3NF).

## 2. Relational Schema

Notation:
- **PK** – Primary Key
- **FK** – Foreign Key
- **UQ** – Unique constraint
- **CK** – Check constraint

### 1. SUPPLIER
- `supplier_id` – PK
- `supplier_name`
- `phone` – UQ
- `email` – UQ
- `address`

### 2. MEDICINE
- `medicine_id` – PK
- `supplier_id` – FK → SUPPLIER(`supplier_id`)
- `barcode` – UQ
- `medicine_name`
- `unit_price` – CK: greater than 0
- `quantity_in_stock` – CK: greater than or equal to 0
- `expiry_date`

### 3. EMPLOYEE
- `employee_id` – PK
- `employee_name`
- `phone` – UQ
- `role`

### 4. CASHIER
- `cashier_id` – PK
- `cashier_name`
- `phone` – UQ

### 5. CUSTOMER
- `customer_id` – PK
- `customer_name`
- `phone` – UQ
- `email` – UQ

### 6. PURCHASE
- `purchase_id` – PK
- `supplier_id` – FK → SUPPLIER(`supplier_id`)
- `employee_id` – FK → EMPLOYEE(`employee_id`)
- `purchase_date`
- `total_amount` – CK: greater than 0

### 7. PURCHASE_DETAILS
- `purchase_detail_id` – PK
- `purchase_id` – FK → PURCHASE(`purchase_id`)
- `medicine_id` – FK → MEDICINE(`medicine_id`)
- `quantity` – CK: greater than 0
- `unit_cost` – CK: greater than 0

### 8. SALES
- `sale_id` – PK
- `customer_id` – FK → CUSTOMER(`customer_id`), nullable
- `employee_id` – FK → EMPLOYEE(`employee_id`)
- `cashier_id` – FK → CASHIER(`cashier_id`)
- `sale_date`
- `total_amount` – CK: greater than 0

### 9. SALE_DETAILS
- `sale_detail_id` – PK
- `sale_id` – FK → SALES(`sale_id`)
- `medicine_id` – FK → MEDICINE(`medicine_id`)
- `quantity` – CK: greater than 0
- `unit_price` – CK: greater than 0

### 10. PAYMENT
- `payment_id` – PK
- `sale_id` – FK → SALES(`sale_id`)
- `amount` – CK: greater than 0
- `payment_method`
- `payment_status`
- `payment_date`
- `transaction_reference` – UQ

## 3. Foreign Key Relationships and Delete Rules

| Child table and FK | Referenced table | Delete rule |
|---|---|---|
| MEDICINE.supplier_id | SUPPLIER | NO ACTION |
| PURCHASE.supplier_id | SUPPLIER | NO ACTION |
| PURCHASE.employee_id | EMPLOYEE | NO ACTION |
| PURCHASE_DETAILS.purchase_id | PURCHASE | CASCADE |
| PURCHASE_DETAILS.medicine_id | MEDICINE | NO ACTION |
| SALES.customer_id | CUSTOMER | SET NULL |
| SALES.employee_id | EMPLOYEE | NO ACTION |
| SALES.cashier_id | CASHIER | NO ACTION |
| SALE_DETAILS.sale_id | SALES | CASCADE |
| SALE_DETAILS.medicine_id | MEDICINE | NO ACTION |
| PAYMENT.sale_id | SALES | CASCADE |

## 4. Bank Payment Handling

The system records bank payments in the `PAYMENT` table rather than creating a separate BANK table.

- `payment_method` identifies the payment method, such as BANK_TRANSFER, CASH, or MOBILE_MONEY.
- `payment_status` records the payment result, such as PENDING, SUCCESSFUL, or FAILED.
- `transaction_reference` stores the payment transaction reference returned by the bank or payment provider.

## 5. Important Design Rules

1. Every table has a primary key to uniquely identify its records.
2. Foreign keys maintain relationships between related tables.
3. Unique constraints prevent duplicate values in specified phone, email, barcode, and transaction-reference fields.
4. Check constraints prevent invalid quantities and amounts.
5. `SALES.customer_id` must allow NULL because its relationship uses ON DELETE SET NULL.
6. A sale may have multiple payment records; therefore, `PAYMENT.sale_id` is not unique.
7. Each purchase and sale should contain at least one detail record. This minimum-child requirement must be checked by the application or an appropriate database mechanism.

## 6. Conclusion

The relational schema provides the logical database structure for the Pharmacy Management System. It supports medicine management, suppliers, purchases, sales, customers, employees, cashiers, and payments while maintaining data integrity through keys and constraints. It will serve as the blueprint for the Oracle database implementation in the implementation phase.
