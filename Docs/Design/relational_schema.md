# Relational Schema — Pharmacy Management System

The following logical relational schema matches the seven-table design aligned with the business process. PK means primary key, FK means foreign key, UQ means unique constraint, and CK means check constraint.

## Relations

1. **SUPPLIER**(
   supplier_id NUMBER PK,
   supplier_name VARCHAR2(100),
   phone VARCHAR2(15) UQ,
   email VARCHAR2(100) UQ,
   address VARCHAR2(200)
   )

2. **MEDICINE**(
   medicine_id NUMBER PK,
   supplier_id NUMBER FK → SUPPLIER.supplier_id,
   barcode VARCHAR2(50) UQ,
   medicine_name VARCHAR2(100),
   unit_price NUMBER(10,2) CK > 0,
   quantity_in_stock NUMBER CK >= 0,
   expiry_date DATE
   )

3. **CUSTOMER**(
   customer_id NUMBER PK,
   customer_name VARCHAR2(100),
   phone VARCHAR2(15) UQ,
   email VARCHAR2(100) UQ
   )

4. **CASHIER**(
   cashier_id NUMBER PK,
   cashier_name VARCHAR2(100),
   phone VARCHAR2(15) UQ
   )

5. **SALES**(
   sale_id NUMBER PK,
   customer_id NUMBER NULL FK → CUSTOMER.customer_id,
   cashier_id NUMBER FK → CASHIER.cashier_id,
   sale_date DATE,
   total_amount NUMBER(10,2) CK > 0
   )

6. **SALE_DETAILS**(
   sale_detail_id NUMBER PK,
   sale_id NUMBER FK → SALES.sale_id,
   medicine_id NUMBER FK → MEDICINE.medicine_id,
   quantity NUMBER CK > 0,
   unit_price NUMBER(10,2) CK > 0
   )

7. **PAYMENT**(
   payment_id NUMBER PK,
   sale_id NUMBER FK → SALES.sale_id,
   amount NUMBER(10,2) CK > 0,
   payment_method VARCHAR2(20) CK IN ('CASH','MOBILE_MONEY','BANK_TRANSFER'),
   payment_status VARCHAR2(20) CK IN ('PAID','PENDING'),
   payment_date DATE,
   transaction_reference VARCHAR2(50) UQ
   )

## Foreign Keys and Delete Rules

| Foreign key | Referenced key | Delete rule |
|---|---|---|
| MEDICINE.supplier_id | SUPPLIER.supplier_id | NO ACTION |
| SALES.customer_id | CUSTOMER.customer_id | SET NULL |
| SALES.cashier_id | CASHIER.cashier_id | NO ACTION |
| SALE_DETAILS.sale_id | SALES.sale_id | CASCADE |
| SALE_DETAILS.medicine_id | MEDICINE.medicine_id | NO ACTION |
| PAYMENT.sale_id | SALES.sale_id | CASCADE |

## Relationship Summary

- SUPPLIER 1:M MEDICINE
- CUSTOMER 1:M SALES (customer reference optional on SALES)
- CASHIER 1:M SALES
- SALES 1:M SALE_DETAILS
- MEDICINE 1:M SALE_DETAILS
- SALES 1:M PAYMENT

SALE_DETAILS resolves the SALES–MEDICINE many-to-many relationship.

## Implementation Notes

- This file is the logical schema, not Oracle DDL.
- SALES.customer_id must be nullable to support ON DELETE SET NULL.
- PAYMENT.sale_id is not unique; multiple payment records may be recorded for one sale.
- The 1..* minimum child requirement for sale details needs application-level or database validation; a foreign key alone does not enforce it.
- Supplier replenishment and stock monitoring are represented operationally by the supplier/medicine relationship and MEDICINE stock and expiry attributes. This schema does not record purchase orders or stock-movement history.
- The raw sales CSV does not supply all fields in this logical schema. Source-to-table mapping and data cleaning must be documented; the raw file must remain unchanged.
