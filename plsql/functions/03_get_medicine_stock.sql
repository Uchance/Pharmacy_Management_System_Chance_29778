/*
  Name: Uwamahoro Chance
  File: 03_get_medicine_stock.sql
  Function: FN_GET_MEDICINE_STOCK
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Database: TUE_29778_CHANCE_PHARM_DB

  Purpose:
    Retrieve the current quantity in stock for a medicine.
  Transaction policy:
    Read-only function; performs no DML and no COMMIT.
*/

CREATE OR REPLACE FUNCTION FN_GET_MEDICINE_STOCK (
    P_MEDICINE_ID IN MEDICINE.MEDICINE_ID%TYPE
)
RETURN MEDICINE.QUANTITY_IN_STOCK%TYPE
IS
    V_STOCK MEDICINE.QUANTITY_IN_STOCK%TYPE;
BEGIN
    IF P_MEDICINE_ID IS NULL THEN
        RAISE_APPLICATION_ERROR(-20060, 'Medicine ID is required.');
    END IF;

    SELECT QUANTITY_IN_STOCK
      INTO V_STOCK
      FROM MEDICINE
     WHERE MEDICINE_ID = P_MEDICINE_ID;

    RETURN V_STOCK;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20061, 'Medicine ID was not found.');

    WHEN VALUE_ERROR THEN
        RAISE_APPLICATION_ERROR(-20062, 'Invalid value supplied when retrieving medicine stock.');

    WHEN OTHERS THEN
        RAISE;
END FN_GET_MEDICINE_STOCK;
/
