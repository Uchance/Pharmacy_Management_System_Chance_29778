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
| Empty sale boundary | Temporary sale ID `100589`, with no matching `SALE_DETAILS` rows | Return zero | Function returned `0`; temporary sale was rolled back; follow-up COUNT returned `0` | PASS |

The function compiled with status `VALID`. The empty-sale boundary test used a positive `TOTAL_AMOUNT` to satisfy `CK_SALES_TOTAL` (`TOTAL_AMOUNT > 0`). The temporary row was rolled back, and a subsequent query confirmed that sale ID `100589` no longer exists. No existing sale data or constraints were changed.
