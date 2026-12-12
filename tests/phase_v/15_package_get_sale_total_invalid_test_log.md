# Package GET_SALE_TOTAL Invalid-Input Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.GET_SALE_TOTAL  
**Test type:** Invalid sale ID / exception handling

## Test
Called `PKG_SALES.GET_SALE_TOTAL(999999)` using a sale ID that does not exist.

## Expected result
The function should raise the user-defined missing-sale exception (ORA-20041), and the calling block should catch and display it.

## Actual SQL*Plus output
```text
Testing invalid sale ID...
Expected error caught: ORA-20041: Sale ID was not found.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The expected ORA-20041 exception was raised and caught.
