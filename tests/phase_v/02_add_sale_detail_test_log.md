# Test Log — PRC_ADD_SALE_DETAIL

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

| Test | Input/action | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal | Sale 100038, medicine 20, quantity 2 | Insert detail, deduct stock and update sale total | Sale total changed from 1200 to 1900; stock changed from 10 to 8 | PASS |
| Invalid quantity | Quantity 0 | Reject non-positive quantity | ORA-20011 | PASS |
| Insufficient stock | Request more than available stock | Reject operation without retaining detail/total/stock changes | ORA-20014; verified no detail, total or stock change | PASS |
| Rollback | Roll back successful temporary test | Restore prior total and stock | Sale total returned to 1200 and stock returned to 0 | PASS |

The procedure compiled VALID. It checks for an existing sale, valid medicine, sufficient stock and duplicate medicine detail. It does not commit the caller's transaction.
