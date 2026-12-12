/*
  Name: Uwamahoro Chance
  File: 01_medicine_sales_ranking.sql
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Purpose: Rank medicines by units sold and sales revenue using analytic window functions.
*/

SET PAGESIZE 100;
SET LINESIZE 180;

WITH MEDICINE_TOTALS AS (
    SELECT
        M.MEDICINE_ID,
        M.MEDICINE_NAME,
        NVL(SUM(SD.QUANTITY), 0) AS TOTAL_UNITS_SOLD,
        NVL(SUM(SD.QUANTITY * SD.UNIT_PRICE), 0) AS TOTAL_REVENUE
    FROM MEDICINE M
    LEFT JOIN SALE_DETAILS SD
        ON SD.MEDICINE_ID = M.MEDICINE_ID
    GROUP BY
        M.MEDICINE_ID,
        M.MEDICINE_NAME
)
SELECT
    MEDICINE_ID,
    MEDICINE_NAME,
    TOTAL_UNITS_SOLD,
    TOTAL_REVENUE,
    RANK() OVER (
        ORDER BY TOTAL_UNITS_SOLD DESC
    ) AS UNITS_SOLD_RANK,
    DENSE_RANK() OVER (
        ORDER BY TOTAL_REVENUE DESC
    ) AS REVENUE_RANK
FROM MEDICINE_TOTALS
ORDER BY UNITS_SOLD_RANK, MEDICINE_ID;
