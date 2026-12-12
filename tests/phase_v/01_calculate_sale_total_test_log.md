# Test Log — FN_CALCULATE_SALE_TOTAL

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Function:** `FN_CALCULATE_SALE_TOTAL`

| Test | Input | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal | Sale ID `100039` | Return calculated sum of detail quantity × unit price | Function returned `6100`; independent detail SUM also returned `6100` | PASS |
| Invalid ID | Sale ID `999999` | User-defined error for a sale that does not exist | ORA-20041 | PASS |
| Null input | `NULL` | User-defined error for null sale ID | ORA-20040 | PASS |
| Empty sale boundary | Existing sale with no details | Return zero | Not executed/verified | NOT VERIFIED |

The function compiled with status `VALID`. The empty-sale boundary case remains outstanding and is not counted as a passing test.
