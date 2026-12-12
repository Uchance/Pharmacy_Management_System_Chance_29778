# Package Test Log — PKG_SALES.CREATE_SALE

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Package:** `PKG_SALES`  
**Operation:** `CREATE_SALE`

## Preconditions

- Customer ID 22 exists.
- Cashier ID 2 exists.
- Medicine ID 20 is Paracetamol 500mg.
- Medicine 20 stock before test: 0.
- Medicine 20 unit price: 350.
- Test quantity: 1.

## Execution

A savepoint named `BEFORE_PACKAGE_CREATE_TEST` was created. Medicine 20 stock was temporarily updated to 1, then `PKG_SALES.CREATE_SALE` was called with customer 22, cashier 2, medicine 20 and quantity 1.

The package returned sale ID 42.

## Results

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| Sale total | 350 | 350 | PASS |
| Stock after sale | 0 | 0 | PASS |
| Matching sale detail rows | 1 | 1 | PASS |
| Sale rows after rollback | 0 | 0 | PASS |
| Stock after rollback | 0 | 0 | PASS |

## Transaction verification

`ROLLBACK TO BEFORE_PACKAGE_CREATE_TEST` was executed. A follow-up query confirmed that sale 42 no longer existed and medicine 20 stock was restored to 0. The test left no sale or sale-detail records behind.

## Conclusion

The package-level `CREATE_SALE` operation successfully created the sale header and detail, calculated the expected total, deducted stock, and allowed the caller to roll back all test changes. The test passed.
