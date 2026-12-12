# Package GET_SALE_TOTAL NULL-Input Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.GET_SALE_TOTAL  
**Test type:** NULL input / exception handling

## Test
Called `PKG_SALES.GET_SALE_TOTAL(NULL)`.

## Expected result
The function should reject a missing sale ID with ORA-20040, and the calling block should catch and display the exception.

## Actual SQL*Plus output
```text
Expected error caught: ORA-20040: Sale ID is required.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The expected ORA-20040 exception was raised and caught.
