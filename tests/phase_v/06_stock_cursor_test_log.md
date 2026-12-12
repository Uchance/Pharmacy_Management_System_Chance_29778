# Test Log — PRC_REPORT_MEDICINE_STOCK

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Script:** `plsql/procedures/05_medicine_stock_cursor.sql`

| Test | Expected result | Observed result | Status |
|---|---|---|---|
| Compile procedure | Procedure is VALID | `PRC_REPORT_MEDICINE_STOCK` compiled VALID | PASS |
| Execute cursor report | Fetch and display all medicine rows in batches | Procedure displayed 12 medicines (IDs 20–31) and completed successfully | PASS |
| Bulk fetch implementation | Explicit cursor uses bulk collection | Script uses `BULK COLLECT` with `LIMIT 5` | PASS |
| Batch-boundary execution | 12 rows are fetched in batches of 5, including a partial batch and final empty fetch | `COUNT(*)` returned 12; procedure displayed all 12 medicine IDs 20–31 and completed successfully | PASS |

The report was read-only. The observed stock quantity for each of the 12 displayed medicines was zero at test time.
