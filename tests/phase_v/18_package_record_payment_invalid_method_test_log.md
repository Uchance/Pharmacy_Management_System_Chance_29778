# Package RECORD_PAYMENT Invalid-Method Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.RECORD_PAYMENT  
**Test type:** Invalid payment method / exception handling

## Test
Called `PKG_SALES.RECORD_PAYMENT` for sale ID 25 using payment method `CHEQUE` and transaction reference `INVALID-TEST`.

## Expected result
The package should reject the unsupported method with ORA-20080 and the calling block should catch and display the exception.

## Actual SQL*Plus output
```text
Expected error caught: ORA-20080: Invalid payment method. Use CASH, BANK_TRANSFER, or MOBILE_MONEY.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The invalid payment method was rejected and the exception was caught.
