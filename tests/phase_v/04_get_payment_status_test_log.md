# Function 4 Test Log — FN_GET_PAYMENT_STATUS

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Script:** `plsql/functions/04_get_payment_status.sql`

## Compilation

- Function created successfully in Oracle.
- `SHOW ERRORS FUNCTION FN_GET_PAYMENT_STATUS`: No errors.
- `USER_OBJECTS` status: `VALID`.

## Test results

| Test | Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| Existing payment | Sale ID 100038 | Return PAID | Returned PAID | PASS |
| Sale without payment record | Sale ID 999999 | ORA-20071: No payment record was found for this sale. | ORA-20071 returned | PASS |
| Missing sale ID | NULL | ORA-20070: Sale ID is required. | ORA-20070 returned | PASS |

## Data integrity

The function is read-only. Tests used SELECT statements and did not insert, update, or delete database records.

## Conclusion

All three executed tests passed. The function retrieves an existing sale's payment status and reports the expected application errors for missing payment records and NULL sale IDs.
