# Package GET_PAYMENT_STATUS Invalid-Input Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.GET_PAYMENT_STATUS  
**Test type:** Invalid sale ID / exception handling

## Test
Called `PKG_SALES.GET_PAYMENT_STATUS(999999)`, using an ID for which no payment record exists.

## Expected result
The function should raise the package's user-defined exception for a sale with no payment record (ORA-20071), and the calling block should catch and display it.

## Actual SQL*Plus output
```text
Testing invalid sale ID...
Expected error caught: ORA-20071: No payment record was found for this sale.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The expected ORA-20071 exception was raised and caught by the test block.
