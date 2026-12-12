# Package Test Log — PKG_SALES.ADD_SALE_DETAIL

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Package:** `PKG_SALES`  
**Operation:** `ADD_SALE_DETAIL`

## Preconditions

- Sale ID 25 exists with total amount 100.
- Sale 25 initially has no detail for medicine 20.
- Medicine ID 20 has stock 0 and unit price 350.
- Test quantity: 1.

## Execution

A savepoint named `BEFORE_PACKAGE_ADD_DETAIL` was created. Medicine 20 stock was temporarily updated to 1, then `PKG_SALES.ADD_SALE_DETAIL` was called for sale 25, medicine 20 and quantity 1.

## Results

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| Sale total after adding detail | 450 | 450 | PASS |
| Medicine stock after adding detail | 0 | 0 | PASS |
| Matching detail rows after operation | 1 | 1 | PASS |
| Sale total after rollback | 100 | 100 | PASS |
| Medicine stock after rollback | 0 | 0 | PASS |
| Matching detail rows after rollback | 0 | 0 | PASS |

## Transaction verification

`ROLLBACK TO BEFORE_PACKAGE_ADD_DETAIL` was executed. Follow-up queries confirmed that sale 25 returned to total 100, medicine 20 stock returned to 0, and no sale-detail row for sale 25 and medicine 20 remained.

## Conclusion

The package-level `ADD_SALE_DETAIL` operation inserted the detail, increased the sale total by the medicine price, deducted stock, and allowed the caller to roll back all test changes. The test passed and left no test detail behind.
