# Package Test Log — PKG_SALES.GET_SALE_TOTAL Boundary Case

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** TUE_29778_CHANCE_PHARM_DB  
**Package:** `PKG_SALES`  
**Operation:** `GET_SALE_TOTAL`

## Preconditions

- Sale ID 25 exists.
- Sale 25 has no sale-detail rows after the earlier test was rolled back.

## Execution

The package function was called directly:

```sql
V_TOTAL := PKG_SALES.GET_SALE_TOTAL(25);
```

## Results

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| Total for a sale with no detail rows | 0 | 0 | PASS |

## Conclusion

`PKG_SALES.GET_SALE_TOTAL` correctly returned zero for a valid sale with no sale-detail rows. The boundary test passed. No data was modified.
