-- File: 01_create_sale.sql
-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Database: Oracle XE / TUE_29778_CHANCE_PHARM_DB
--
-- Creates a sale header and its first sale-detail row as one unit.
-- The caller controls COMMIT or ROLLBACK.

CREATE OR REPLACE PROCEDURE PRC_CREATE_SALE (
    P_CUSTOMER_ID IN SALES.CUSTOMER_ID%TYPE,
    P_CASHIER_ID  IN SALES.CASHIER_ID%TYPE,
    P_MEDICINE_ID IN SALE_DETAILS.MEDICINE_ID%TYPE,
    P_QUANTITY    IN SALE_DETAILS.QUANTITY%TYPE,
    P_SALE_ID     OUT SALES.SALE_ID%TYPE
)
AS
    V_CUSTOMER_COUNT PLS_INTEGER;
    V_CASHIER_COUNT  PLS_INTEGER;
    V_UNIT_PRICE     MEDICINE.UNIT_PRICE%TYPE;
    V_STOCK          MEDICINE.QUANTITY_IN_STOCK%TYPE;
    V_TOTAL          SALES.TOTAL_AMOUNT%TYPE;
BEGIN
    IF P_QUANTITY IS NULL OR P_QUANTITY <= 0 THEN
        RAISE_APPLICATION_ERROR(-20001, 'Quantity must be greater than zero.');
    END IF;

    SAVEPOINT SP_CREATE_SALE;

    SELECT COUNT(*)
      INTO V_CASHIER_COUNT
      FROM CASHIER
     WHERE CASHIER_ID = P_CASHIER_ID;

    IF V_CASHIER_COUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20002, 'The specified cashier does not exist.');
    END IF;

    IF P_CUSTOMER_ID IS NOT NULL THEN
        SELECT COUNT(*)
          INTO V_CUSTOMER_COUNT
          FROM CUSTOMER
         WHERE CUSTOMER_ID = P_CUSTOMER_ID;

        IF V_CUSTOMER_COUNT = 0 THEN
            RAISE_APPLICATION_ERROR(-20003, 'The specified customer does not exist.');
        END IF;
    END IF;

    BEGIN
        SELECT UNIT_PRICE, QUANTITY_IN_STOCK
          INTO V_UNIT_PRICE, V_STOCK
          FROM MEDICINE
         WHERE MEDICINE_ID = P_MEDICINE_ID
           FOR UPDATE;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20004, 'The specified medicine does not exist.');
    END;

    IF V_STOCK < P_QUANTITY THEN
        RAISE_APPLICATION_ERROR(-20005, 'Insufficient medicine stock for this sale.');
    END IF;

    V_TOTAL := V_UNIT_PRICE * P_QUANTITY;

    INSERT INTO SALES (
        CUSTOMER_ID,
        CASHIER_ID,
        SALE_DATE,
        TOTAL_AMOUNT
    )
    VALUES (
        P_CUSTOMER_ID,
        P_CASHIER_ID,
        SYSDATE,
        V_TOTAL
    )
    RETURNING SALE_ID INTO P_SALE_ID;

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

EXCEPTION
    WHEN DUP_VAL_ON_INDEX THEN
        ROLLBACK TO SP_CREATE_SALE;
        RAISE_APPLICATION_ERROR(
            -20006,
            'The sale could not be created because a duplicate value was detected.'
        );
    WHEN OTHERS THEN
        ROLLBACK TO SP_CREATE_SALE;
        RAISE;
END PRC_CREATE_SALE;
/
