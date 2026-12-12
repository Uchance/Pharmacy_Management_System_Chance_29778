-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Phase: VI - Advanced Programming and Auditing
-- Purpose: Enforce weekday/public-holiday restrictions for employee CASHIER DML.
-- Run as CHANCE_ADMIN in TUE_29778_CHANCE_PHARM_DB.

CREATE OR REPLACE EDITIONABLE TRIGGER TRG_CASHIER_BEFORE_DML
BEFORE INSERT OR UPDATE OR DELETE ON CASHIER
DECLARE
    V_OPERATION VARCHAR2(10);
    V_DAY_TYPE VARCHAR2(10);
BEGIN
    IF INSERTING THEN
        V_OPERATION := 'INSERT';
    ELSIF UPDATING THEN
        V_OPERATION := 'UPDATE';
    ELSE
        V_OPERATION := 'DELETE';
    END IF;

    V_DAY_TYPE := FN_CHECK_RESTRICTED_DAY(
        FN_PHASE6_EFFECTIVE_DATE()
    );

    IF SYS_CONTEXT('USERENV', 'SESSION_USER') <> 'CHANCE_ADMIN'
       AND V_DAY_TYPE IN ('WEEKDAY', 'HOLIDAY') THEN

        PRC_WRITE_AUDIT_LOG(
            SYS_CONTEXT('USERENV', 'SESSION_USER'),
            'CASHIER',
            V_OPERATION,
            'DENIED',
            'Operation blocked by weekday/public holiday security rule'
        );

        RAISE_APPLICATION_ERROR(
            -20110,
            'Operation denied: employees cannot INSERT, UPDATE or DELETE on weekdays or public holidays.'
        );
    END IF;
END;
/

ALTER TRIGGER TRG_CASHIER_BEFORE_DML ENABLE;
/
