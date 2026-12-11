# Database Normalization – Pharmacy Management System

## 1. Introduction

This document explains how the raw pharmacy dataset is transformed into relational tables using First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).

**Raw dataset:** `Data/Raw/pharmacy_management_dataset.csv`

The CSV contains 600 sale records and 34 columns. Each raw record represents one sale and can contain up to three medicine groups (`item1`, `item2`, and `item3`).

The purpose of normalization is to remove repeating groups, reduce data duplication, improve data consistency, and organize information into related database tables.

## 2. Unnormalized Form (UNF)

The original CSV contains sale information and up to three medicine groups in the same record.

For example, the medicine fields are repeated as:

- `item1_medicine_id`, `item1_medicine_name`, `item1_quantity`, `item1_unit_price`
- `item2_medicine_id`, `item2_medicine_name`, `item2_quantity`, `item2_unit_price`
- `item3_medicine_id`, `item3_medicine_name`, `item3_quantity`, `item3_unit_price`

This structure creates repeating groups because one sale can contain several medicines in separate sets of columns.

**Problem:** Repeating medicine groups make it difficult to add, update, and query sale items consistently.

## 3. First Normal Form (1NF)

To achieve 1NF, the repeating medicine groups are unpivoted. Each medicine group becomes a separate row, while the sale information is repeated for each medicine line.

The resulting logical structure contains:

- Sale information: `sale_id`, `sale_date`, `customer_id`, `customer_name`, `customer_phone`, `cashier_id`, `cashier_name`, `payment_method`, and `payment_status`.
- Medicine information: `medicine_id`, `medicine_name`, `category`, `supplier_id`, `supplier_name`, `quantity`, and `unit_price`.
- A generated `line_number` to identify each medicine line within a sale.

For example, if a sale contains three medicines, it becomes three rows with the same `sale_id` and different line numbers.

Each row now represents one medicine line, and each field contains one atomic value.

**Result:** Repeating groups are removed, and the data satisfies the 1NF structure.

## 4. Second Normal Form (2NF)

To achieve 2NF, sale-level information is separated from medicine-line information.

The logical relations are:

### SALES

Stores information that describes the entire sale:

- `sale_id`
- `sale_date`
- `customer_id`
- `customer_name`
- `customer_phone`
- `cashier_id`
- `cashier_name`
- `payment_method`
- `payment_status`

### SALE_DETAILS

Stores the individual medicines included in each sale:

- `sale_id`
- `line_number`
- `medicine_id`
- `medicine_name`
- `category`
- `supplier_id`
- `supplier_name`
- `quantity`
- `unit_price`

The sale header attributes depend on the sale identifier, while the medicine-line attributes belong to individual sale lines.

This separation prevents sale information from being unnecessarily repeated for every medicine.

**Result:** Sale-level and medicine-line information are separated, removing partial dependencies from the line-level structure.

## 5. Third Normal Form (3NF)

To achieve 3NF, information about customers, employees, cashiers, suppliers, and medicines is separated into independent relations.

The final database follows the approved 10-table ERD:

| Table | Purpose |
|---|---|
| SUPPLIER | Stores supplier information. |
| MEDICINE | Stores medicine details and preferred supplier. |
| EMPLOYEE | Stores employee information. |
| CASHIER | Stores cashier information. |
| CUSTOMER | Stores customer information. |
| PURCHASE | Stores medicine purchase transactions. |
| PURCHASE_DETAILS | Stores medicines included in purchases. |
| SALES | Stores sale transaction information. |
| SALE_DETAILS | Stores individual medicines sold. |
| PAYMENT | Stores payments associated with sales. |

### Main functional dependencies

- `supplier_id` determines supplier details.
- `medicine_id` determines medicine details and its preferred supplier.
- `employee_id` determines employee details.
- `cashier_id` determines cashier details.
- `customer_id` determines customer details.
- `purchase_id` determines purchase header information.
- `purchase_detail_id` determines an individual purchase line.
- `sale_id` determines sale header information.
- `sale_detail_id` determines an individual sale line.
- `payment_id` determines payment information.

Non-key attributes are stored with the entity they describe, rather than being unnecessarily repeated across transaction records.

**Result:** The final design separates the main entities and uses primary keys and foreign keys to maintain relationships and referential integrity.

## 6. Relationships and Referential Integrity

The final ERD defines these relationships:

- One supplier can supply many medicines.
- One supplier can be associated with many purchases.
- One employee can handle many purchases and sales.
- One purchase can contain multiple purchase-detail records.
- One medicine can appear in many purchase-detail records.
- One customer can have multiple sales.
- One cashier can process multiple sales.
- One sale can contain multiple sale-detail records.
- One medicine can appear in many sale-detail records.
- One sale can have multiple payment records.

The design uses the following referential actions:

- **CASCADE:** Deletes dependent detail or payment records when their parent transaction is deleted, where specified in the ERD.
- **SET NULL:** Preserves a sale when its associated customer record is deleted.
- **NO ACTION:** Prevents deletion of referenced supplier, medicine, employee, or cashier records where dependent records exist.

## 7. Raw Dataset and Final ERD Scope

Some columns in the original CSV do not have corresponding fields or tables in the final 10-table ERD:

| Raw CSV information | Final ERD status |
|---|---|
| `pharmacy_id`, `pharmacy_name`, `district` | Not represented in the final ERD. |
| `itemN_category` | Category was excluded from the final ERD. |
| `bank_name` | No corresponding bank field or BANK table exists in the final ERD. |
| `cashier_id`, `cashier_name` | Mapped to CASHIER and the SALES cashier relationship. |
| `itemN_supplier_id`, `itemN_supplier_name` | Mapped to SUPPLIER and MEDICINE. |
| `itemN_medicine_id`, `itemN_medicine_name` | Mapped to MEDICINE and SALE_DETAILS. |

The raw CSV does not provide separate purchase transactions, so PURCHASE and PURCHASE_DETAILS require purchase data from another source or separately prepared records.

The CSV also does not provide a separate responsible employee identifier, payment date, or transaction reference. These fields must not be invented during data mapping.

These differences should be considered during data cleaning and loading so that the source data is not incorrectly represented.

## 8. Conclusion

The pharmacy dataset is normalized by removing repeated medicine groups, separating sale headers from sale details, and organizing the information into the ten entities in the final ERD.

The resulting design uses primary keys, foreign keys, unique constraints, and check constraints to support data consistency and referential integrity.

The final logical design provides the structure for implementing the Pharmacy Management System database in Oracle.