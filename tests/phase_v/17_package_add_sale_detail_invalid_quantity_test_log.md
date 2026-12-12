# Package ADD_SALE_DETAIL Invalid-Quantity Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.ADD_SALE_DETAIL  
**Test type:** Invalid quantity / exception handling

## Test
Called `PKG_SALES.ADD_SALE_DETAIL` with sale ID 25, medicine ID 20, and quantity 0.

## Expected result
The package should reject a zero quantity with ORA-20011, and the calling block should catch and display the exception.

## Actual SQL*Plus output
```text
Expected error caught: ORA-20011: Quantity must be greater than zero.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The package rejected the invalid quantity and the exception was caught.
