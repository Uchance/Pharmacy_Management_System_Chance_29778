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
| Normal restocking | Medicine 20; add 5 | OUT parameter and stored stock become 5 | Final verification after rollback showed stock returned to 0. The procedure output and pre-rollback stock=5 were not provided in the captured test output. | Evidence incomplete |
| Invalid quantity | Medicine 20; add 0 | Reject with ORA-20031 | `ORA-20031: Restock quantity must be greater than zero.` | PASS |
| Nonexistent medicine | Medicine 99999; add 5 | Reject with ORA-20032 | `ORA-20032: Medicine ID was not found.` | PASS |
| Data integrity after rejected requests | Medicine 20 | Stock remains 0 | Query returned medicine 20, Paracetamol 500mg, quantity 0 | PASS |

## Transaction note

The normal test was intended to use a savepoint and rollback. The final query confirms the original stock value is 0. To mark the normal test fully passed, retain evidence showing the procedure returned 5 and the stock query showed 5 before rollback.

## Conclusion

The procedure compiles successfully. The invalid-quantity and nonexistent-medicine tests passed, and the final stock verification confirms no stock change remained after the tests. Normal restocking still needs its pre-rollback output captured.
