# Test Log — PRC_CREATE_SALE

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

| Test | Input/action | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal | Customer 22, cashier 2, medicine 20, quantity 1 | Create sale and detail; reduce stock | Temporary sale ID 23; detail total 350; stock changed from 10 to 9 | PASS |
| Invalid quantity | Quantity 0 | Reject non-positive quantity | ORA-20001 | PASS |
| Insufficient stock | Request more than available stock | Reject sale without retaining partial changes | ORA-20005; sale count and stock remained unchanged in the verification | PASS |
| Exact-stock boundary | Temporarily set medicine 20 stock to 1; sell quantity 1 | Sale succeeds and stock becomes 0 | Temporary sale ID 41; one matching detail row; stock became 0 | PASS |
| Rollback | Roll back the successful temporary test | Restore prior sale and stock state | Sale count returned to 551 and stock returned to 0 | PASS |
| Exact-stock rollback | Roll back exact-stock test to its savepoint | Remove temporary sale and restore original stock | Sale ID 41 absent after rollback; medicine 20 stock remained 0 | PASS |

The procedure compiled VALID. It uses a savepoint and leaves final COMMIT/ROLLBACK control to its caller. The exact-stock boundary test confirmed that selling the full available quantity is accepted and that rolling back leaves the permanent data unchanged.
