# Package RESTOCK_MEDICINE Invalid-Quantity Test Log

**Project:** Pharmacy Management System  
**Student ID:** 29778  
**Group:** TUE  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Object tested:** PKG_SALES.RESTOCK_MEDICINE  
**Test type:** Invalid restock quantity / exception handling

## Test
Called `PKG_SALES.RESTOCK_MEDICINE` for medicine ID 20 with restock quantity 0.

## Expected result
The package should reject a zero restock quantity with ORA-20031, and the calling block should catch and display the exception.

## Actual SQL*Plus output
```text
Expected error caught: ORA-20031: Restock quantity must be greater than zero.

PL/SQL procedure successfully completed.
```

## Result
**PASSED.** The package rejected the invalid restock quantity and the exception was caught.
