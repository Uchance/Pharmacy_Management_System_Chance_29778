# Package GET_PAYMENT_STATUS Pending-Status Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.GET_PAYMENT_STATUS  
**Test type:** Boundary / pending-payment status

## Test
Called `PKG_SALES.GET_PAYMENT_STATUS(100103)` for a sale previously verified to have a PENDING payment.

## Expected result
The function should return `PENDING`.

## Actual SQL*Plus output
```text
Expected status: PENDING
Actual status: PENDING
PACKAGE GET PAYMENT STATUS BOUNDARY TEST PASSED

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The package function returned the expected PENDING status.
