# Phase 0 – Research Log
## Pharmacy Management System

**Project:** Pharmacy Management System  
**Research date:** 11 December 2026  
**Purpose:** To understand pharmacy operations and identify database and technology requirements for developing the Pharmacy Management System.

### 1. Research sources and findings

| No. | Source | Main findings | Application to the project |
|---|---|---|---|
| 1 | Rwanda FDA – Regulations Governing Good Storage and Distribution Practices of Medical Products (2024) | Pharmacies should maintain appropriate storage conditions, monitor expiry dates, and manage medicine stock properly. | Supports medicine inventory and expiry-date monitoring. |
| 2 | World Health Organization – Good Storage and Distribution Practices for Medical Products (2020) | Proper storage and distribution help maintain medicine quality and reduce losses. | Supports stock monitoring and supplier management. |
| 3 | WHO – Technical Report Series No. 986, Module V: Distribution (2014) | Distribution systems should maintain medicine availability, accurate inventory records, and reduce losses caused by expiry. | Supports stock control and replenishment processes. |
| 4 | National Bank of Rwanda – Law Governing the Payment System (2021) | Payment systems and payment service providers are subject to regulation and oversight in Rwanda. | Supports the bank-payment process and payment confirmation records. |
| 5 | Microsoft – Database Design Basics | Database normalization helps organize information into related tables and reduce unnecessary duplication. | Supports the design of a normalized relational database. |
| 6 | Oracle – SQL Language Reference, 19c: Constraints | Oracle supports primary keys, foreign keys, unique constraints, and other integrity rules. | Supports implementation of database relationships and data validation. |
| 7 | Oracle – SQL Language Reference, 19c: CREATE INDEX | Indexes provide faster access to rows and can be created on one or more columns. | Supports database performance optimization. |

### 2. Research summary

The research shows that pharmacy management requires accurate medicine records, stock monitoring, expiry-date control, supplier coordination, and reliable sales and payment records.

The Rwanda FDA and WHO guidelines highlight the importance of maintaining medicine quality and preventing losses from expired or improperly stored products. The National Bank of Rwanda provides the regulatory context for electronic payment systems.

The database references explain how normalization, constraints, and indexes can improve the reliability and performance of the system.

### 3. How the research influenced the project

The research informed the following system features:

- Medicine registration and inventory tracking.
- Monitoring medicine quantities and expiry dates.
- Supplier and purchase management.
- Customer sales and sales-detail recording.
- Cashier operations.
- Bank payment recording and transaction status tracking.
- Relational database design using Oracle Database.

### 4. Research conclusion

The research supports developing a Pharmacy Management System that organizes pharmacy sales, medicine inventory, supplier information, and payment records in a relational database. The system aims to improve record accuracy, stock monitoring, and transaction management.

### 5. References

1. Rwanda Food and Drugs Authority. (2024). *Regulations Governing Good Storage and Distribution Practices of Medical Products.* https://www.rwandafda.gov.rw/fileadmin/user_upload/RwandaFDA/E-Library/Regulations/Regulations_governing_Good_Storage_and_Distribution_Practices_of_Medical_Products_23.04.2024.pdf
2. World Health Organization. (2020). *Good Storage and Distribution Practices for Medical Products.* https://www.who.int/publications/m/item/trs-1025-annex-7
3. World Health Organization. (2014). *WHO Expert Committee on Specifications for Pharmaceutical Preparations, Technical Report Series No. 986, Module V: Distribution.* https://www.who.int/docs/default-source/medicines/norms-and-standards/guidelines/quality-control/trs986-annex3-who-model-quality-assurance-system-for-procurement-agencies.pdf
4. National Bank of Rwanda. (2021). *Law Governing the Payment System.* https://www.bnr.rw/documents/Law_governing_the_Payment_system_2021.pdf
5. Microsoft Support. *Database Design Basics.* https://support.microsoft.com/en-us/access/database-design-basics
6. Oracle. *Oracle Database 19c SQL Language Reference: Constraints.* https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/constraint.html
7. Oracle. *Oracle Database 19c SQL Language Reference: CREATE INDEX.* https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/CREATE-INDEX.html

**Note:** These sources were selected for academic research and system-design guidance. They do not establish that the synthetic dataset contains real pharmacy transactions.