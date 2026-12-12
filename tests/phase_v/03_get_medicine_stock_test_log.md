# Function 3 Test Log — FN_GET_MEDICINE_STOCK

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Script:** `plsql/functions/03_get_medicine_stock.sql`

## Compilation

- Function created successfully in Oracle.
- `SHOW ERRORS FUNCTION FN_GET_MEDICINE_STOCK`: No errors.
- `USER_OBJECTS` status: `VALID`.

## Test results

| Test | Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| Existing medicine | Medicine ID 20 | Return current stock (0) | Returned 0 | PASS |
| Nonexistent medicine | Medicine ID 99999 | ORA-20061: Medicine ID was not found. | ORA-20061 returned | PASS |
| Missing medicine ID | NULL | ORA-20060: Medicine ID is required. | ORA-20060 returned | PASS |

## Data integrity

The function is read-only. All tests used SELECT statements and did not insert, update, or delete database records.

## Conclusion

All three executed tests passed. The function retrieves the current stock quantity for an existing medicine and reports the expected application errors for nonexistent and missing medicine IDs.
