/*
  File: 01_calculate_sale_total.sql
  Function: FN_CALCULATE_SALE_TOTAL
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Database: TUE_29778_CHANCE_PHARM_DB

  Purpose:
    Return the total value of all detail lines belonging to a sale.
  Transaction policy:
    Read-only function; performs no DML and no COMMIT.
*/

CREATE OR REPLACE FUNCTION FN_CALCULATE_SALE_TOTAL (
    P_SALE_ID IN SALES.SALE_ID%TYPE
)
RETURN NUMBER
IS
    V_TOTAL SALE_DETAILS.UNIT_PRICE%TYPE;
    V_SALE_EXISTS NUMBER;
BEGIN
    IF P_SALE_ID IS NULL THEN
        RAISE_APPLICATION_ERROR(-20040, 'Sale ID is required.');
    END IF;

    SELECT COUNT(*)
      INTO V_SALE_EXISTS
      FROM SALES
     WHERE SALE_ID = P_SALE_ID;

    IF V_SALE_EXISTS = 0 THEN
        RAISE_APPLICATION_ERROR(-20041, 'Sale ID was not found.');
    END IF;

    SELECT NVL(SUM(QUANTITY * UNIT_PRICE), 0)
      INTO V_TOTAL
      FROM SALE_DETAILS
     WHERE SALE_ID = P_SALE_ID;

    RETURN V_TOTAL;

EXCEPTION
    WHEN VALUE_ERROR THEN
        RAISE_APPLICATION_ERROR(-20042, 'Unable to calculate the sale total because of an invalid value.');

    WHEN OTHERS THEN
        RAISE;
END FN_CALCULATE_SALE_TOTAL;
/
