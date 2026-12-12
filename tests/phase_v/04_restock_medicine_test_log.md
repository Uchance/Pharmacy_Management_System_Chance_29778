# Test Log — PRC_RESTOCK_MEDICINE

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB

## Compilation

- Procedure: `PRC_RESTOCK_MEDICINE`
- Compilation result: `VALID`
- Compiler diagnostics: No errors.

## Test results

| Test | Input | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal restocking | Medicine 20; add 5 | OUT parameter and stored stock become 5 | OUT parameter printed `Updated stock: 5`; query showed stock 5 before rollback | PASS |
| Invalid quantity | Medicine 20; add 0 | Reject with ORA-20031 | `ORA-20031: Restock quantity must be greater than zero.` | PASS |
| Nonexistent medicine | Medicine 99999; add 5 | Reject with ORA-20032 | `ORA-20032: Medicine ID was not found.` | PASS |
| Minimum positive quantity boundary | Medicine 20; add exactly 1 | Stock and OUT parameter increase by 1 | Stock 0 to 1; OUT parameter 1; rollback restored stock to 0 | PASS |
| Data integrity after tests | Medicine 20 | Original stock restored to 0 | `ROLLBACK TO BEFORE_RESTOCK_TEST` completed; final query returned stock 0 | PASS |

## Transaction evidence

1. Created savepoint `BEFORE_RESTOCK_TEST`.
2. Called the procedure for medicine 20 (Paracetamol 500mg), adding 5 units.
3. The OUT parameter returned 5 and a SELECT query confirmed stock 5.
4. Executed `ROLLBACK TO BEFORE_RESTOCK_TEST`.
5. Final SELECT confirmed stock returned to 0.

This demonstrates that the procedure's normal update can be rolled back by the calling session and that the test left the original data unchanged.

## Conclusion

`PRC_RESTOCK_MEDICINE` compiled successfully and passed the normal, invalid-quantity and nonexistent-medicine tests. Transaction rollback was verified.
