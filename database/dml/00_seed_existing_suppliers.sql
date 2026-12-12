-- File: 00_seed_existing_suppliers.sql
-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Database: Oracle XE / TUE_29778_CHANCE_PHARM_DB
--
-- Reproducibility seed for the ten original supplier records.
-- Run ONCE in a clean schema before loading the five CSV suppliers.
-- Do not run this on the already populated project database.
INSERT INTO SUPPLIER(SUPPLIER_NAME,PHONE,EMAIL,ADDRESS)
SELECT 'HealthPlus Suppliers','0788000001','healthplus@gmail.com','Kigali' FROM DUAL
UNION ALL SELECT 'MedLife Ltd','0788000002','medlife@gmail.com','Huye' FROM DUAL
UNION ALL SELECT 'Care Pharmaceuticals','0788000003','care@gmail.com','Musanze' FROM DUAL
UNION ALL SELECT 'Prime Medical','0788000004','prime@gmail.com','Rubavu' FROM DUAL
UNION ALL SELECT 'Wellness Distributors','0788000005','wellness@gmail.com','Kigali' FROM DUAL
UNION ALL SELECT 'Global Medics','0788000006','global@gmail.com','Rwamagana' FROM DUAL
UNION ALL SELECT 'LifeCare Supplies','0788000007','lifecare@gmail.com','Huye' FROM DUAL
UNION ALL SELECT 'Trust Pharma','0788000008','trust@gmail.com','Kigali' FROM DUAL
UNION ALL SELECT 'MediWorld Ltd','0788000009','mediworld@gmail.com','Rubavu' FROM DUAL
UNION ALL SELECT 'AfriMed Supplies','0788000010','afrimed@gmail.com','Musanze' FROM DUAL;
COMMIT;
