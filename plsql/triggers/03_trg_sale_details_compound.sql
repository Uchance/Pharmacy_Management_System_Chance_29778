-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Phase: VI - Advanced Programming and Auditing
-- Purpose: Restrict employee SALE_DETAILS DML and audit successful statements.
-- Run as CHANCE_ADMIN in TUE_29778_CHANCE_PHARM_DB.

CREATE OR REPLACE EDITIONABLE TRIGGER TRG_SALE_DETAILS_COMPOUND
FOR INSERT OR UPDATE OR DELETE ON SALE_DETAILS
COMPOUND TRIGGER

    V_OPERATION VARCHAR2(10);
    V_ROW_COUNT PLS_INTEGER := 0;
    V_DAY_TYPE VARCHAR2(10);

    BEFORE STATEMENT IS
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
                'SALE_DETAILS',
                V_OPERATION,
                'DENIED',
                'Operation blocked by weekday/public holiday security rule'
            );

            RAISE_APPLICATION_ERROR(
                -20120,
                'Operation denied: employees cannot modify sale details on weekdays or public holidays.'
            );
        END IF;
    END BEFORE STATEMENT;

    AFTER EACH ROW IS
    BEGIN
        V_ROW_COUNT := V_ROW_COUNT + 1;
    END AFTER EACH ROW;

    AFTER STATEMENT IS
    BEGIN
        PRC_WRITE_AUDIT_LOG(
            SYS_CONTEXT('USERENV', 'SESSION_USER'),
            'SALE_DETAILS',
            V_OPERATION,
            'ALLOWED',
            'Operation completed successfully. Rows affected: '
            || V_ROW_COUNT
        );
    END AFTER STATEMENT;

END TRG_SALE_DETAILS_COMPOUND;
/

ALTER TRIGGER TRG_SALE_DETAILS_COMPOUND ENABLE;
/
