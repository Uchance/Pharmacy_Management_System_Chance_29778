-- File: 02_add_sale_detail.sql
-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Database: Oracle XE / TUE_29778_CHANCE_PHARM_DB
--
-- Adds another medicine to an existing sale.
-- Inserts the detail, reduces stock, and updates the sale total atomically.
-- The caller controls COMMIT or ROLLBACK.

CREATE OR REPLACE PROCEDURE PRC_ADD_SALE_DETAIL (
    P_SALE_ID    IN SALES.SALE_ID%TYPE,
    P_MEDICINE_ID IN SALE_DETAILS.MEDICINE_ID%TYPE,
    P_QUANTITY   IN SALE_DETAILS.QUANTITY%TYPE
)
AS
    V_SALE_COUNT  PLS_INTEGER;
    V_DETAIL_COUNT PLS_INTEGER;
    V_UNIT_PRICE  MEDICINE.UNIT_PRICE%TYPE;
    V_STOCK       MEDICINE.QUANTITY_IN_STOCK%TYPE;
BEGIN
    SAVEPOINT SP_ADD_SALE_DETAIL;

    IF P_QUANTITY IS NULL OR P_QUANTITY <= 0 THEN
        RAISE_APPLICATION_ERROR(-20011, 'Quantity must be greater than zero.');
    END IF;

    -- Lock the sale row to prevent concurrent changes to its total.
    BEGIN
        SELECT COUNT(*)
          INTO V_SALE_COUNT
          FROM SALES
         WHERE SALE_ID = P_SALE_ID;

        IF V_SALE_COUNT = 0 THEN
            RAISE_APPLICATION_ERROR(-20012, 'The specified sale does not exist.');
        END IF;

        SELECT SALE_ID
          INTO V_SALE_COUNT
          FROM SALES
         WHERE SALE_ID = P_SALE_ID
           FOR UPDATE;
    END;

    -- Lock the medicine row while checking and deducting stock.
    BEGIN
        SELECT UNIT_PRICE, QUANTITY_IN_STOCK
          INTO V_UNIT_PRICE, V_STOCK
          FROM MEDICINE
         WHERE MEDICINE_ID = P_MEDICINE_ID
           FOR UPDATE;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20013, 'The specified medicine does not exist.');
    END;

    IF V_STOCK < P_QUANTITY THEN
        RAISE_APPLICATION_ERROR(-20014, 'Insufficient medicine stock for this sale.');
    END IF;

    -- The schema permits only one detail row per medicine in each sale.
    SELECT COUNT(*)
      INTO V_DETAIL_COUNT
      FROM SALE_DETAILS
     WHERE SALE_ID = P_SALE_ID
       AND MEDICINE_ID = P_MEDICINE_ID;

    IF V_DETAIL_COUNT > 0 THEN
        RAISE_APPLICATION_ERROR(
            -20015,
            'This medicine is already included in the specified sale.'
        );
    END IF;

    INSERT INTO SALE_DETAILS (
        SALE_ID,
        MEDICINE_ID,
        QUANTITY,
        UNIT_PRICE
    )
    VALUES (
        P_SALE_ID,
        P_MEDICINE_ID,
        P_QUANTITY,
        V_UNIT_PRICE
    );

    UPDATE MEDICINE
       SET QUANTITY_IN_STOCK = QUANTITY_IN_STOCK - P_QUANTITY
     WHERE MEDICINE_ID = P_MEDICINE_ID;

    UPDATE SALES
       SET TOTAL_AMOUNT = TOTAL_AMOUNT + (V_UNIT_PRICE * P_QUANTITY)
     WHERE SALE_ID = P_SALE_ID;

EXCEPTION
    WHEN DUP_VAL_ON_INDEX THEN
        ROLLBACK TO SP_ADD_SALE_DETAIL;
        RAISE_APPLICATION_ERROR(
            -20016,
            'A duplicate sale detail was detected; no changes were retained.'
        );
    WHEN OTHERS THEN
        ROLLBACK TO SP_ADD_SALE_DETAIL;
        RAISE;
END PRC_ADD_SALE_DETAIL;
/
