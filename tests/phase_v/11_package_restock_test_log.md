# Package Test Log — PKG_SALES.RESTOCK_MEDICINE

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Package:** `PKG_SALES`  
**Operation:** `RESTOCK_MEDICINE`

## Preconditions

- Medicine ID 20 exists.
- Initial stock: 0.
- Boundary restock quantity: 1.

## Execution

A savepoint named `BEFORE_PACKAGE_RESTOCK_TEST` was created. `PKG_SALES.RESTOCK_MEDICINE` was called for medicine 20 with a restock quantity of 1.

## Results

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| OUT parameter updated stock | 1 | 1 | PASS |
| Table stock after restock | 1 | 1 | PASS |
| Table stock after rollback | 0 | 0 | PASS |

## Transaction verification

`ROLLBACK TO BEFORE_PACKAGE_RESTOCK_TEST` was executed. A follow-up query confirmed that medicine 20 stock returned to 0.

## Conclusion

The package-level `RESTOCK_MEDICINE` operation correctly handled the one-unit boundary, returned the updated stock through its OUT parameter, and allowed the caller to roll back the test update. The test passed and left the original stock unchanged.
