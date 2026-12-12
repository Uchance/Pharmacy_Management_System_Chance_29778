/*
  Name: Uwamahoro Chance
  File: 03_record_payment.sql
  Procedure: PRC_RECORD_PAYMENT
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Database: TUE_29778_CHANCE_PHARM_DB

  Purpose:
    Records one payment for an existing sale. The payment amount is
    taken from SALES.TOTAL_AMOUNT to avoid accepting a mismatched amount.
    The caller controls COMMIT or ROLLBACK.
*/

CREATE OR REPLACE PROCEDURE PRC_RECORD_PAYMENT (
    P_SALE_ID         IN  PAYMENT.SALE_ID%TYPE,
    P_PAYMENT_METHOD  IN  PAYMENT.PAYMENT_METHOD%TYPE,
    P_TRANSACTION_REF IN  PAYMENT.TRANSACTION_REF%TYPE,
    P_PAYMENT_ID      OUT PAYMENT.PAYMENT_ID%TYPE
)
IS
    V_SALE_TOTAL SALES.TOTAL_AMOUNT%TYPE;
    V_METHOD     PAYMENT.PAYMENT_METHOD%TYPE;
BEGIN
    SAVEPOINT SP_RECORD_PAYMENT;

    P_PAYMENT_ID := NULL;
    V_METHOD := UPPER(TRIM(P_PAYMENT_METHOD));

    IF P_SALE_ID IS NULL THEN
        RAISE_APPLICATION_ERROR(-20021, 'Sale ID is required.');
    END IF;

    IF V_METHOD IS NULL
       OR V_METHOD NOT IN ('CASH', 'BANK_TRANSFER', 'MOBILE_MONEY') THEN
        RAISE_APPLICATION_ERROR(
            -20022,
            'Invalid payment method. Use CASH, BANK_TRANSFER, or MOBILE_MONEY.'
        );
    END IF;

    IF P_TRANSACTION_REF IS NOT NULL
       AND LENGTH(TRIM(P_TRANSACTION_REF)) = 0 THEN
        RAISE_APPLICATION_ERROR(
            -20023,
            'Transaction reference cannot contain only spaces.'
        );
    END IF;

    SELECT TOTAL_AMOUNT
    INTO V_SALE_TOTAL
    FROM SALES
    WHERE SALE_ID = P_SALE_ID
    FOR UPDATE;

    IF V_SALE_TOTAL <= 0 THEN
        RAISE_APPLICATION_ERROR(
            -20024,
            'Sale total must be greater than zero before payment.'
        );
    END IF;

    INSERT INTO PAYMENT (
        SALE_ID,
        PAYMENT_METHOD,
        PAYMENT_DATE,
        TRANSACTION_REF,
        AMOUNT,
        PAYMENT_STATUS
    )
    VALUES (
        P_SALE_ID,
        V_METHOD,
        SYSDATE,
        TRIM(P_TRANSACTION_REF),
        V_SALE_TOTAL,
        'PAID'
    )
    RETURNING PAYMENT_ID INTO P_PAYMENT_ID;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        ROLLBACK TO SP_RECORD_PAYMENT;
        RAISE_APPLICATION_ERROR(-20025, 'The specified sale does not exist.');

    WHEN DUP_VAL_ON_INDEX THEN
        ROLLBACK TO SP_RECORD_PAYMENT;
        P_PAYMENT_ID := NULL;
        RAISE_APPLICATION_ERROR(
            -20026,
            'Payment already exists for this sale or transaction reference is already used.'
        );

    WHEN OTHERS THEN
        ROLLBACK TO SP_RECORD_PAYMENT;
        P_PAYMENT_ID := NULL;
        RAISE;
END;
/
