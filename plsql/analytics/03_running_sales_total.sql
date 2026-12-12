/*
  Name: Uwamahoro Chance
  File: 03_running_sales_total.sql
  Student ID: 29778
  Group: TUE
  Project: Pharmacy Management System
  Purpose: Calculate a chronological running total of sales revenue.
*/

SET PAGESIZE 100;
SET LINESIZE 180;

SELECT
    SALE_ID,
    SALE_DATE,
    TOTAL_AMOUNT,
    SUM(TOTAL_AMOUNT) OVER (
        ORDER BY SALE_DATE, SALE_ID
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS RUNNING_REVENUE
FROM SALES
ORDER BY SALE_DATE, SALE_ID;
