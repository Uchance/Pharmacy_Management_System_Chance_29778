-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Phase: VII - Repository organization
-- Purpose: Export the exact Phase VI trigger definitions deployed in the project PDB.
-- Run as CHANCE_ADMIN while connected to TUE_29778_CHANCE_PHARM_DB.
-- Do not run this as PHARM_EMP.

SET PAGESIZE 0
SET LONG 1000000
SET LONGCHUNKSIZE 1000000
SET LINESIZE 220
SET TRIMSPOOL ON
SET FEEDBACK OFF

SELECT DBMS_METADATA.GET_DDL('TRIGGER', TRIGGER_NAME)
FROM USER_TRIGGERS
WHERE TRIGGER_NAME IN (
    'TRG_CASHIER_BEFORE_DML',
    'TRG_CASHIER_AFTER_DML',
    'TRG_SALE_DETAILS_COMPOUND'
)
ORDER BY TRIGGER_NAME;

SET FEEDBACK ON
