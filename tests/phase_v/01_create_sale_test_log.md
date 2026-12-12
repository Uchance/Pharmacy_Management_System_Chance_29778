# Test Log — PRC_CREATE_SALE

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

| Test | Input/action | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal | Customer 22, cashier 2, medicine 20, quantity 1 | Create sale and detail; reduce stock | Temporary sale ID 23; detail total 350; stock changed from 10 to 9 | PASS |
| Invalid quantity | Quantity 0 | Reject non-positive quantity | ORA-20001 | PASS |
| Insufficient stock | Request more than available stock | Reject sale without retaining partial changes | ORA-20005; sale count and stock remained unchanged in the verification | PASS |
| Rollback | Roll back the successful temporary test | Restore prior sale and stock state | Sale count returned to 551 and stock returned to 0 | PASS |

The procedure compiled VALID. It uses a savepoint and leaves final COMMIT/ROLLBACK control to its caller.
