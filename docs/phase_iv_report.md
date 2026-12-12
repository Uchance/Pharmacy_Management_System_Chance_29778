# PHASE IV REPORT: TABLES, DATA LOADING AND VALIDATION

**Project:** Pharmacy Management System  
**Student Name:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Course:** INSY 8311 – Database Development with PL/SQL  
**Instructor:** Eric Maniraguha  
**Database:** Oracle Database XE  
**PDB:** TUE_29778_CHANCE_PHARM_DB  

---

## 1. Introduction

Phase IV focused on implementing the Pharmacy Management System database, creating and validating its tables and constraints, importing and cleaning the raw dataset, loading records into the normalized database, and testing data integrity.

The database was implemented in Oracle Database XE using the approved seven-table design. The main objective was to ensure that the database stores pharmacy sales and payment information accurately, maintains referential integrity, and supports reporting through views and indexes.

## 2. Final Database Design

The system contains seven main tables:

1. **SUPPLIER** – stores supplier information.
2. **MEDICINE** – stores medicine details, prices, stock quantities, expiry dates, and supplier references.
3. **CUSTOMER** – stores customer information.
4. **CASHIER** – stores cashier information.
5. **SALES** – records customer sales and the responsible cashier.
6. **SALE_DETAILS** – stores the medicines and quantities included in each sale.
7. **PAYMENT** – records payment methods, dates, amounts, and statuses.

The SALE_DETAILS table resolves the many-to-many relationship between SALES and MEDICINE.

The PAYMENT table supports CASH, BANK_TRANSFER, and MOBILE_MONEY payment methods. Electronic bank payments are represented through BANK_TRANSFER; a separate bank table was not required in the approved design.

The final ERD uses primary keys, foreign keys, unique constraints, check constraints, and appropriate relationship cardinalities.

## 3. Table Creation and Constraints

All seven main tables were created successfully in the Oracle database.

The implementation includes:
- Primary-key constraints.
- Foreign-key constraints.
- Unique constraints.
- Check constraints.
- NOT NULL constraints.
- Default values for applicable columns.

Constraint testing confirmed that invalid values were rejected. Tests included negative medicine prices, negative stock quantities, invalid supplier references, duplicate medicine barcodes, and NULL values in required columns.

The seven main tables have **63 constraints**, all ENABLED and VALIDATED.

## 4. Foreign-Key Delete Rules

The following delete rules were implemented and tested:

| Foreign key | Delete rule |
|---|---|
| MEDICINE.SUPPLIER_ID | NO ACTION |
| SALES.CUSTOMER_ID | SET NULL |
| SALES.CASHIER_ID | NO ACTION |
| SALE_DETAILS.SALE_ID | CASCADE |
| SALE_DETAILS.MEDICINE_ID | NO ACTION |
| PAYMENT.SALE_ID | CASCADE |

The tests confirmed that:

- CASCADE automatically removes dependent records when a referenced sale is deleted.
- SET NULL preserves the sale while clearing its deleted customer reference.
- NO ACTION prevents deleting a supplier that is still referenced by medicine records.

All temporary test records were cleaned up after testing.

## 5. Indexes and Execution Plans

Indexes were created to support primary keys, unique constraints, foreign-key columns, and frequently used query conditions.

A total of **21 valid indexes** were verified in the PHARM_IDX tablespace.

The implementation includes:
- Indexes covering all six foreign-key columns.
- A composite unique index on SALE_DETAILS(SALE_ID, MEDICINE_ID).
- Unique indexes for relevant identifying columns.
- An index supporting sales-date queries.

Execution plans were examined using full-table and index access paths. The comparison demonstrated TABLE ACCESS FULL for the forced full scan and INDEX UNIQUE SCAN followed by TABLE ACCESS BY INDEX ROWID for the forced unique-index access.

No claim of a measured performance improvement was made because the tested supplier table contains only 15 records.

## 6. Database Views

Three views were successfully created and tested.

| View | Purpose | Records returned |
|---|---|---:|
| VW_SALES_REPORT | Combines sales, customers, cashiers, sale details, medicines, and payments | 1,134 |
| VW_SALES_SUMMARY | Summarizes sales by cashier using GROUP BY | 6 |
| VW_MEDICINE_READONLY | Provides protected medicine information using WITH READ ONLY | 12 |

An update attempt against VW_MEDICINE_READONLY was rejected with ORA-42399, confirming that the read-only protection works.

## 7. Raw Data Import and Staging

The source dataset was imported from:

`Data/Raw/pharmacy_management_dataset.csv`

The original CSV contained **600 data records and 34 columns**.

A staging table named STG_RAW_PHARMACY_CSV was created with all 34 columns stored as VARCHAR2 values to preserve the imported source data.

SQL*Loader successfully imported all 600 records without rejected rows.

The raw staging table was preserved unchanged.

## 8. Data Cleaning

A cleaned staging table named STG_RAW_PHARMACY_CLEAN was created.

The following cleaning activities were performed:

- Removed 12 groups of exact duplicate records, reducing the dataset from 600 to 588 unique records.
- Standardized medicine prices by removing currency text and formatting characters.
- Checked payment methods and statuses against the database's permitted values.
- Validated medicine IDs, supplier IDs, customer IDs, and cashier IDs.
- Checked consistency of medicine names, supplier references, and prices across item columns.
- Checked quantities and missing values for optional item columns.
- Validated sale dates using the YYYY-MM-DD format.

The cleaned dataset contains 588 records.

There were 37 records with missing sale dates. These records were retained in staging and excluded from the transaction-table loading process. No dates were invented.

The CSV did not provide customer emails, cashier phone numbers, supplier contact details for the five source suppliers, medicine barcodes, stock quantities, or expiry dates. Where necessary, approved synthetic placeholders were used and missing information was not fabricated.

## 9. Loading Data into the Main Tables

Data was loaded into the main tables in parent-first order, using mapping tables to connect source identifiers to Oracle-generated identifiers.

The following mapping tables were used:

- MAP_CUSTOMER
- MAP_CASHIER
- MAP_SUPPLIER
- MAP_MEDICINE
- MAP_SALES

The 551 dated sales were loaded successfully, together with their corresponding sale details and payments.

For sales, the Oracle SALE_ID was generated using a deterministic mapping from the source sale identifier.

Payment dates were populated using the corresponding sale dates because the source dataset did not contain separate payment dates. Transaction references were left NULL because they were not provided.

### Final record counts

| Main table | Records |
|---|---:|
| SUPPLIER | 15 |
| MEDICINE | 12 |
| CUSTOMER | 168 |
| CASHIER | 6 |
| SALES | 551 |
| SALE_DETAILS | 1,134 |
| PAYMENT | 551 |
| **Total** | **2,437** |

The supplier count includes ten existing supplier records and five additional suppliers identified in the imported dataset.

The lower counts in the supplier, medicine, and cashier tables reflect the number of distinct entities in the source data, rather than missing transaction records.

## 10. Data Validation Results

Several validation queries were executed after loading.

### 10.1 Record counts

All seven main tables returned the expected record counts.

### 10.2 Referential integrity

Six foreign-key relationships were checked for orphan records.

**Result:** Zero orphan records were found.

### 10.3 Constraint validation

All 63 constraints belonging to the seven main tables were ENABLED and VALIDATED.

One additional system-generated constraint associated with the read-only view appeared as NOT VALIDATED. It was not a constraint on any of the seven main tables.

### 10.4 Sales total validation

Each sale total was compared with the sum of its sale-detail quantities multiplied by unit prices.

**Result:** 0 mismatches.

### 10.5 Payment validation

Each payment amount was compared with its corresponding sales total.

**Result:** 0 mismatches.

### 10.6 Payment coverage

| Validation | Result |
|---|---:|
| Total sales | 551 |
| Total payments | 551 |
| Unique sales with payments | 551 |
| Sales without payments | 0 |

Every sale has exactly one payment record.

### 10.7 Quantity and price validation

| Check | Invalid records |
|---|---:|
| Invalid quantities | 0 |
| Invalid unit prices | 0 |

### 10.8 View validation

All three views returned records successfully after the main-table data was loaded.

## 11. Conclusion

Phase IV successfully implemented the Pharmacy Management System database in Oracle Database XE.

The seven main tables were created, the required constraints and indexes were implemented, the raw dataset was imported and cleaned, and 2,437 records were loaded across the main tables.

Validation confirmed that the database has no orphan foreign-key records, no sales-total mismatches, no payment-amount mismatches, and no invalid sale-detail quantities or prices.

The reporting views also returned the expected records, and the foreign-key delete rules and read-only view protection were tested successfully.

The 37 records without sale dates were preserved in staging rather than assigned invented dates.

Overall, the Phase IV implementation provides a normalized and validated database foundation for the Pharmacy Management System.