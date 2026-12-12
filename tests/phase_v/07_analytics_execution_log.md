# Test Log — Phase V Window-Function Analytics

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

| Script | Expected result | Observed result | Status |
|---|---|---|---|
| `01_medicine_sales_ranking.sql` | Rank medicines by units sold and revenue | Returned 12 medicine rows; Paracetamol 500mg ranked first by units; Salbutamol Inhaler ranked first by revenue | PASS |
| `02_monthly_sales_trend.sql` | Compare monthly revenue with prior month | Returned 12 monthly rows using `LAG()`; June had the highest revenue in the returned period | PASS |
| `03_running_sales_total.sql` | Calculate cumulative revenue by sale date | Returned 552 rows; final cumulative revenue was `3,421,950` | PASS |
| `04_cashier_performance_ranking.sql` | Rank cashiers by revenue and assign unique positions | Returned 6 cashiers; Cashier 06 ranked first with revenue `775,050` | PASS |

All four scripts executed successfully in SQL*Plus. The results describe the data present at the time of execution; they are not a guarantee of future rankings or totals.
