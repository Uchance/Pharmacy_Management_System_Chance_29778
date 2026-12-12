-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Phase: VI - Advanced Programming and Auditing
-- Purpose: Record successful statement-level CASHIER DML operations.
-- Run as CHANCE_ADMIN in TUE_29778_CHANCE_PHARM_DB.

CREATE OR REPLACE EDITIONABLE TRIGGER TRG_CASHIER_AFTER_DML
AFTER INSERT OR UPDATE OR DELETE ON CASHIER
DECLARE
    V_OPERATION VARCHAR2(10);
BEGIN
    IF INSERTING THEN
        V_OPERATION := 'INSERT';
    ELSIF UPDATING THEN
        V_OPERATION := 'UPDATE';
    ELSE
        V_OPERATION := 'DELETE';
    END IF;

    PRC_WRITE_AUDIT_LOG(
        SYS_CONTEXT('USERENV', 'SESSION_USER'),
        'CASHIER',
        V_OPERATION,
        'ALLOWED',
        'Operation completed successfully'
    );
END;
/

ALTER TRIGGER TRG_CASHIER_AFTER_DML ENABLE;
/
