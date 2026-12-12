/*
  Name: Uwamahoro Chance
  File: 02_check_medicine_availability.sql
  Function: FN_CHECK_MEDICINE_AVAILABILITY
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Database: TUE_29778_CHANCE_PHARM_DB

  Purpose:
    Return 1 when the requested quantity of a medicine is available;
    return 0 when the stock is insufficient.
  Transaction policy:
    Read-only function; performs no DML and no COMMIT.
*/

CREATE OR REPLACE FUNCTION FN_CHECK_MEDICINE_AVAILABILITY (
    P_MEDICINE_ID       IN MEDICINE.MEDICINE_ID%TYPE,
    P_REQUIRED_QUANTITY IN MEDICINE.QUANTITY_IN_STOCK%TYPE
)
RETURN NUMBER
IS
    V_STOCK MEDICINE.QUANTITY_IN_STOCK%TYPE;
BEGIN
    IF P_MEDICINE_ID IS NULL THEN
        RAISE_APPLICATION_ERROR(-20050, 'Medicine ID is required.');
    END IF;

    IF P_REQUIRED_QUANTITY IS NULL OR P_REQUIRED_QUANTITY <= 0 THEN
        RAISE_APPLICATION_ERROR(-20051, 'Required quantity must be greater than zero.');
    END IF;

    SELECT QUANTITY_IN_STOCK
      INTO V_STOCK
      FROM MEDICINE
     WHERE MEDICINE_ID = P_MEDICINE_ID;

    IF V_STOCK >= P_REQUIRED_QUANTITY THEN
        RETURN 1;
    ELSE
        RETURN 0;
    END IF;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20052, 'Medicine ID was not found.');

    WHEN VALUE_ERROR THEN
        RAISE_APPLICATION_ERROR(-20053, 'Invalid value supplied when checking medicine availability.');

    WHEN OTHERS THEN
        RAISE;
END FN_CHECK_MEDICINE_AVAILABILITY;
/
