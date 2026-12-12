/*
  Name: Uwamahoro Chance
  File: 04_get_payment_status.sql
  Function: FN_GET_PAYMENT_STATUS
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Database: TUE_29778_CHANCE_PHARM_DB

  Purpose:
    Retrieve the payment status associated with a sale.
  Transaction policy:
    Read-only function; performs no DML and no COMMIT.
*/

CREATE OR REPLACE FUNCTION FN_GET_PAYMENT_STATUS (
    P_SALE_ID IN PAYMENT.SALE_ID%TYPE
)
RETURN PAYMENT.PAYMENT_STATUS%TYPE
IS
    V_PAYMENT_STATUS PAYMENT.PAYMENT_STATUS%TYPE;
BEGIN
    IF P_SALE_ID IS NULL THEN
        RAISE_APPLICATION_ERROR(-20070, 'Sale ID is required.');
    END IF;

    SELECT PAYMENT_STATUS
      INTO V_PAYMENT_STATUS
      FROM PAYMENT
     WHERE SALE_ID = P_SALE_ID;

    RETURN V_PAYMENT_STATUS;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20071, 'No payment record was found for this sale.');

    WHEN TOO_MANY_ROWS THEN
        RAISE_APPLICATION_ERROR(-20072, 'Multiple payment records were found for this sale.');

    WHEN VALUE_ERROR THEN
        RAISE_APPLICATION_ERROR(-20073, 'Invalid value supplied when retrieving payment status.');

    WHEN OTHERS THEN
        RAISE;
END FN_GET_PAYMENT_STATUS;
/
