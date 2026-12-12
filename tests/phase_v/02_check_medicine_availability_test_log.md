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
| Invalid quantity | Medicine ID 20, required quantity 0 | ORA-20051: Required quantity must be greater than zero. | ORA-20051 returned | PASS |
| Nonexistent medicine | Medicine ID 99999, required quantity 1 | ORA-20052: Medicine ID was not found. | ORA-20052 returned | PASS |
| Missing medicine ID | NULL medicine ID, required quantity 1 | ORA-20050: Medicine ID is required. | ORA-20050 returned | PASS |

## Data integrity

The function is read-only. The tests did not insert, update, or delete database records. The medicine stock values remained unchanged.

## Conclusion

All four executed tests passed. The function correctly reports insufficient stock and handles invalid, nonexistent, and missing medicine IDs with the expected application errors.
