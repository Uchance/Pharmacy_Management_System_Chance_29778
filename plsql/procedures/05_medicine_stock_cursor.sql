/*
  File: 05_medicine_stock_cursor.sql
  Name: Uwamahoro Chance
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Purpose: Demonstrate an explicit cursor with BULK COLLECT and LIMIT.
*/

CREATE OR REPLACE PROCEDURE PRC_REPORT_MEDICINE_STOCK
IS
    CURSOR C_MEDICINES IS
        SELECT MEDICINE_ID,
               MEDICINE_NAME,
               QUANTITY_IN_STOCK
        FROM MEDICINE
        ORDER BY MEDICINE_ID;

    TYPE T_MEDICINE_TAB IS TABLE OF C_MEDICINES%ROWTYPE;
    V_MEDICINES T_MEDICINE_TAB;
BEGIN
    DBMS_OUTPUT.PUT_LINE('MEDICINE STOCK REPORT');
    DBMS_OUTPUT.PUT_LINE('---------------------');

    OPEN C_MEDICINES;

    LOOP
        FETCH C_MEDICINES
        BULK COLLECT INTO V_MEDICINES
        LIMIT 5;

        EXIT WHEN V_MEDICINES.COUNT = 0;

        FOR I IN 1 .. V_MEDICINES.COUNT LOOP
            DBMS_OUTPUT.PUT_LINE(
                'ID: ' || V_MEDICINES(I).MEDICINE_ID ||
                ' | Medicine: ' || V_MEDICINES(I).MEDICINE_NAME ||
                ' | Stock: ' || V_MEDICINES(I).QUANTITY_IN_STOCK
            );
        END LOOP;
    END LOOP;

    CLOSE C_MEDICINES;
EXCEPTION
    WHEN OTHERS THEN
        IF C_MEDICINES%ISOPEN THEN
            CLOSE C_MEDICINES;
        END IF;
        RAISE_APPLICATION_ERROR(
            -20090,
            'Unable to generate medicine stock report: ' || SQLERRM
        );
END;
/
