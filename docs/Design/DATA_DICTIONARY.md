# **DATA DICTIONARY — PHARMACY MANAGEMENT SYSTEM** 

# **1. SUPPLIER** 

|**Column**<br>**Key**|**Meaning**|**Required? Uni**|**que?**||
|---|---|---|---|---|
|SUPPLIER_ID<br>PK|Unique identifier for each supplie|ii   r Yes<br>Yes|||
|PHONE<br>UQ|Supplier's contact phone number|Yes<br>Yes|||
|EMAIL<br>UQ|Supplier's email address|Yes<br>Yes|||
|SUPPLIER_NAME —|Name of the medicine supplier|Yes<br>No|||
|ADDRESS<br>—|Physical address of the supplier|Yes<br>No|||
|**2. MEDICINE**|||||
|**Column**|**Key Meaning**||**Require**|**d? Unique?**|
|MEDICINE_ID|PK Unique identifier for each m|ii   edicine|Yes|Yes|
|SUPPLIER_ID|FK Identifies the supplier provid|ii   ing the medicine|ii      Yes|No|
|BARCODE|UQ Unique barcode assigned to|the medicine|Yes|Yes|
|MEDICINE_NAME|—<br>Name of the medicine||Yes|No|
|UNIT_PRICE|—<br>Selling price per medicine un|it|Yes|No|
|QUANTITY_IN_STOCK|—<br>Number of medicine units c|urrently available|Yes|No|
|EXPIRY_DATE|—<br>Expiration date of the medic|i    ine|Yes|No|
|**3. CASHIER**|||||
|**Column**<br>**Key**|**Meaning**|**Required? Uniqu**|**e?**||
|CASHIER_ID<br>PK ii|Unique identifier for each cashier|ii    Yes<br>Yes|||
|CASHIER_NAME —<br>|Full name of the cashier|Yes<br>No|||
|PHONE<br>—<br>|Cashier's contact phone number|Yes<br>No|||
|**4. SALES**|||||
|**Column**<br>**Key**|**Meaning**|**Requ**|**ired? U**|**nique?**|
|SALE_ID<br>PK|Unique identifier for each sales tri|ii    ansaction<br>Yes|Ye|s|



|CUSTOMER_ID|FK|Identifies the customer making the purchase|ii      Yes|No|
|---|---|---|---|---|
|EMPLOYEE_ID|FK|Identifies the cashier handling the sale|Yes|No|
|SALE_DATE|—|Date when the sale was made|Yes|No|
|TOTAL_AMOUNT|—|Total amount of money for the sale|Yes|No|



# **5. CUSTOMER** 

|**Column**|**Key**|**Meaning**|**Required?**|**Unique?**|
|---|---|---|---|---|
|CUSTOMER_ID|PK|Unique identifier for each customer|ii    Yes|Yes|
|PHONE|UQ|Customer's contact phone number|Yes|Yes|
|EMAIL|UQ|Customer's email address|Yes|Yes|
|CUSTOMER_NAME|—|Full name of the customer|Yes|No|



# **6. PAYMENT** 

|**Column**|**Key**|**Meaning**|**Requir**|**ed? Unique?**|
|---|---|---|---|---|
|PAYMENT_ID|PK|Unique identifier for each payment|Yes|Yes|
|SALE_ID|FK|Identifies the sale associated with the payment|Yes|No|
|PAYMENT_METHOD|—|Method used to make payment, such as cash,<br>mobile money or bank transfer|Yes|No|
|PAYMENT_DATE|—|Date when the payment was made|Yes|No|
|TRANSACTION_REF|UQ|<sup>Unique reference identifying the payment</sup><br>transaction|Yes|Yes|



# **7. Relationships and cardinality** 

Based on your ERD: 

**Relationship Cardinality Explanation** SUPPLIER – MEDICINE 1:M One supplier can supply many medicines. CASHIER – SALES 1:M One cashier can process many sales. 

|CUSTOMER – SALES|1:M|One customer can make many purchases.|
|---|---|---|
|SALES – PAYMENT|1:M|One sale can have one or more payment records.|



