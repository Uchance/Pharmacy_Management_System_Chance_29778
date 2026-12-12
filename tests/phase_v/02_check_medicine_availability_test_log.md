# Function 2 Test Log — FN_CHECK_MEDICINE_AVAILABILITY

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Script:** `plsql/functions/02_check_medicine_availability.sql`

## Compilation

- Function created successfully in Oracle.
- `SHOW ERRORS FUNCTION FN_CHECK_MEDICINE_AVAILABILITY`: No errors.
- `USER_OBJECTS` status: `VALID`.

## Test results

| Test | Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| Insufficient stock | Medicine ID 20, required quantity 1; current stock 0 | Return 0 | Returned 0 | PASS |
| Exact-stock boundary | Temporarily set medicine 20 stock to 5 within a savepoint; request quantity 5 | Return 1 when available stock equals requested quantity | Returned 1 | PASS |
| Invalid quantity | Medicine ID 20, required quantity 0 | ORA-20051: Required quantity must be greater than zero. | ORA-20051 returned | PASS |
| Nonexistent medicine | Medicine ID 99999, required quantity 1 | ORA-20052: Medicine ID was not found. | ORA-20052 returned | PASS |
| Missing medicine ID | NULL medicine ID, required quantity 1 | ORA-20050: Medicine ID is required. | ORA-20050 returned | PASS |

## Data integrity

The function itself is read-only. For the exact-stock boundary test, medicine 20 was temporarily updated to stock 5 outside the function within a savepoint. The function returned 1, then `ROLLBACK TO BEFORE_AVAILABILITY_TEST` restored stock to 0. A follow-up SELECT confirmed medicine 20 (Paracetamol 500mg) had `QUANTITY_IN_STOCK = 0`. No permanent inventory change remained.

## Conclusion

All five executed tests passed. The function correctly reports insufficient stock, returns 1 when requested quantity exactly equals available stock, and handles invalid, nonexistent, and missing medicine IDs with the expected application errors.
