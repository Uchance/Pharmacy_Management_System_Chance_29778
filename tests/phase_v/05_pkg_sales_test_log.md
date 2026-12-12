# Test Log — PKG_SALES

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

## Compilation and interface checks

| Test | Expected result | Observed result | Status |
|---|---|---|---|
| Compile package specification | `VALID` | `PKG_SALES` PACKAGE reported VALID | PASS |
| Compile package body | `VALID` | `PKG_SALES` PACKAGE BODY reported VALID; `SHOW ERRORS PACKAGE BODY PKG_SALES` reported no errors | PASS |
| Inspect public operations | Public operations visible in package interface | CREATE_SALE, ADD_SALE_DETAIL, RECORD_PAYMENT, RESTOCK_MEDICINE, GET_SALE_TOTAL and GET_PAYMENT_STATUS visible | PASS |
| Inspect private helper | Helper not exposed publicly | `VALIDATE_PAYMENT_METHOD` is private to the package body | PASS |

## Functional and error tests

| Test | Input/action | Expected result | Observed result | Status |
|---|---|---|---|---|
| Sale total lookup | Sale ID `100038` | Return its total | `1200` | PASS |
| Payment status lookup | Sale ID `100038` | Return payment status | `PAID` | PASS |
| Restock and rollback | Restock medicine `20` by `5`; rollback to savepoint | Stock temporarily becomes 5, then returns to original 0 | Stock was 5 before rollback and 0 after rollback | PASS |
| Invalid restock | Quantity `0` | Reject non-positive quantity | ORA-20031 | PASS |
| Invalid create-sale input | Quantity `0` | Reject invalid quantity | ORA-20001 | PASS |
| Invalid add-detail input | Quantity `0` | Reject invalid quantity | ORA-20011 | PASS |
| Invalid payment method | Method `CHEQUE` | Reject unsupported method | ORA-20080 | PASS |

A successful package-level sale/payment transaction using available stock was not attempted because the medicines in the test database had zero stock. No claim is made that this particular success path was tested. The package specification and body remained VALID after testing.
