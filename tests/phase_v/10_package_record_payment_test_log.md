# Package Test Log — PKG_SALES.RECORD_PAYMENT

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Package:** `PKG_SALES`  
**Operation:** `RECORD_PAYMENT`

## Preconditions

- Sale ID 25 exists with total amount 100.
- Sale 25 has no existing payment record.
- Payment method: CASH.
- Transaction reference: NULL (permitted for this payment method).

## Execution

A savepoint named `BEFORE_PACKAGE_PAYMENT_TEST` was created. `PKG_SALES.RECORD_PAYMENT` was called for sale 25 using CASH and a NULL transaction reference. The package returned payment ID 582.

## Results

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| Payment amount | 100 | 100 | PASS |
| Payment status | PAID | PAID | PASS |
| Payment row remaining after rollback | 0 | 0 | PASS |

## Transaction verification

`ROLLBACK TO BEFORE_PACKAGE_PAYMENT_TEST` was executed. A follow-up count for payment ID 582 returned zero, confirming that the test payment was removed.

## Conclusion

The package-level `RECORD_PAYMENT` operation successfully recorded the expected amount and PAID status, returned an output payment ID, and allowed the caller to roll back the test record. The test passed and left no payment record behind.
