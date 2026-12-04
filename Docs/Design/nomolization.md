# **# Normalization — Pharmacy Management System** 

# **## UNF — Unnormalized Form** 

A single sale row contains repeating medicine groups (`item1_*`, `item2_*`, `item3_*`). 

| sale_id | sale_date | customer | item 1 | item 2 | item 3 | 

|---|---|---|---|---|---| 

| SAL00001 | — | Customer 0019 | Cetirizine 10mg (qty 1) | Metformin 500mg (qty 5) | Amoxicillin 500mg (qty 1) | 

| SAL00002 | — | Customer 0112 | Vitamin C 500mg (qty 4) | — | — | 

| SAL00003 | — | Customer 0180 | Amoxicillin 500mg (qty 1) | Metformin 500mg (qty 1) | Cetirizine 10mg (qty 2) | 

| SAL00004 | — | Customer 0018 | Amoxicillin 500mg (qty 5) | Ibuprofen 400mg (qty 3) | — | 

| SAL00005 | — | Customer 0127 | ORS Sachet (qty 1) | Ibuprofen 400mg (qty 3) | Cetirizine 10mg (qty 3) | 

****Dependency removed in 1NF:**** The repeating group of medicine items is removed by creating one row for each medicine line in a sale. 

# **## 1NF — First Normal Form** 

Each row represents one sale-item line and each field contains one atomic value. 

| sale_id | date | customer_id | customer_name | cashier_id | cashier_name | medicine_id | medicine_name | qty | unit_price | 

|---|---|---|---|---|---|---|---|---:|---:| 

| SAL00001 | — | CUS0019 | Customer 0019 | EMP005 | Cashier 05 | MED003 | Cetirizine 10mg | 1 | RWF 500 | 

| SAL00001 | — | CUS0019 | Customer 0019 | EMP005 | Cashier 05 | MED004 | Metformin 500mg | 5 | 700 | 

| SAL00001 | — | CUS0019 | Customer 0019 | EMP005 | Cashier 05 | MED002 | Amoxicillin 500mg | 1 | 1200 | 

| SAL00002 | — | CUS0112 | Customer 0112 | EMP005 | Cashier 05 | MED008 | Vitamin C 500mg | 4 | RWF 400 | 

| SAL00003 | — | CUS0180 | Customer 0180 | EMP005 | Cashier 05 | MED002 | Amoxicillin 500mg | 1 | RWF 1,200 | 

****Dependency removed in 2NF:**** Partial dependencies are removed because sale date, pharmacy, customer and cashier depend on `sale_id`; medicine name/category/supplier depend on `medicine_id`; quantity and sale-time unit price depend on the full sale-item key. 

# **## 2NF — Second Normal Form** 

Split the 1NF relation into: 

- `SALE(sale_id, sale_date, pharmacy_id, customer_id, cashier_id, payment_method, payment_status)` 

- `MEDICINE(medicine_id, medicine_name, category_id, supplier_id)` 

The sale header depends on the sale key. Medicine description depends on medicine ID. Quantity and unit price depend on the complete sale-item key `(sale_id, line_number)`. 

****Dependency removed:**** Partial dependencies on only part of a composite key are removed by separating sale header, medicine and sale-item facts. 

# **## 3NF — Third Normal Form** 

Final relations: 

1. `PHARMACY(pharmacy_id, pharmacy_name, district_id)` 

2. `CUSTOMER(customer_id, customer_name, anonymised_contact)` 

3. `SUPPLIER(supplier_id, supplier_name)` 

4. `MEDICINE(medicine_id, medicine_name, category_id, supplier_id)` 

5. `SALE(sale_id, sale_date, pharmacy_id, customer_id, cashier_id, payment_method, payment_status)` 

6. `PAYMENT(payment_id, sale_id, payment_date, amount, payment_method, payment_status, bank_id, payment_reference)` 

7. `BANK(bank_id, bank_name)` 

****Dependency removed:**** Transitive dependencies are removed by moving district, category, supplier and bank descriptions into their own tables instead of repeating them in pharmacy, medicine, sale or payment records. 

# **## Design assumptions** 

- Every sale belongs to one pharmacy, one customer record and one cashier. 

- A sale has at most one payment record in this starter design; use multiple PAYMENT rows if split payments are required. 

- BANK is optional for cash/mobile-money payments and required for bank transfers. 

