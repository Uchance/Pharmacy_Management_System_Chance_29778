# Phase V — PL/SQL Development

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** Oracle XE / `TUE_29778_CHANCE_PHARM_DB`

## Scope

Phase V adds PL/SQL business logic and analytical queries to the existing Phase IV schema. It uses these seven tables: `SUPPLIER`, `MEDICINE`, `CUSTOMER`, `CASHIER`, `SALES`, `SALE_DETAILS`, and `PAYMENT`. It does not create a replacement database or duplicate the Phase IV tables.

## Implemented components

### Procedures

| Script | Procedure | Purpose | Key behavior |
|---|---|---|---|
| `01_create_sale.sql` | `PRC_CREATE_SALE` | Creates a sale and its initial detail | Validates customer, cashier, quantity and stock; returns sale ID; updates stock |
| `02_add_sale_detail.sql` | `PRC_ADD_SALE_DETAIL` | Adds a medicine to an existing sale | Checks sale, medicine, duplicate detail and stock; updates detail, stock and sale total |
| `03_record_payment.sql` | `PRC_RECORD_PAYMENT` | Records a sale payment | Validates payment method and transaction reference; returns payment ID |
| `04_restock_medicine.sql` | `PRC_RESTOCK_MEDICINE` | Increases medicine stock | Validates input and medicine; returns updated stock |
| `05_medicine_stock_cursor.sql` | `PRC_REPORT_MEDICINE_STOCK` | Reports stock for multiple medicines | Uses an explicit cursor and `BULK COLLECT` with a fetch limit |

All five procedures were compiled and reported `VALID`. They use savepoints and exception handling for their operations and do not issue a `COMMIT`; the calling program controls the final transaction decision.

### Functions

| Script | Function | Purpose |
|---|---|---|
| `01_calculate_sale_total.sql` | `FN_CALCULATE_SALE_TOTAL` | Calculates a sale total from its details |
| `02_check_medicine_availability.sql` | `FN_CHECK_MEDICINE_AVAILABILITY` | Checks whether available stock meets a requested quantity |
| `03_get_medicine_stock.sql` | `FN_GET_MEDICINE_STOCK` | Returns current stock for a medicine |
| `04_get_payment_status.sql` | `FN_GET_PAYMENT_STATUS` | Returns the payment status for a sale |

All four functions were compiled and reported `VALID`. They are read-only lookups/calculations and use column-anchored types such as `%TYPE`.

### Package

- Specification: `packages/01_pkg_sales_spec.sql`
- Body: `packages/02_pkg_sales_body.sql`
- Package: `PKG_SALES`

The package specification and body both compiled as `VALID`. Its public operations include sale creation, adding sale details, recording payments, restocking, retrieving sale totals and retrieving payment status. The body contains a private payment-method validation helper that is not exposed in the package specification.

### Explicit cursor and bulk processing

`PRC_REPORT_MEDICINE_STOCK` uses an explicit cursor, fetches batches with `BULK COLLECT ... LIMIT 5`, reports each medicine and closes the cursor. It executed successfully and displayed all 12 medicines present in the test database. A repeat run verified the `BULK COLLECT LIMIT 5` batch boundary: 12 rows were returned across batches of 5, 5 and 2, followed by the terminating empty fetch.

### Window-function analytics

| Script | Business question | Analytic functions |
|---|---|---|
| `01_medicine_sales_ranking.sql` | Which medicines lead in units sold and revenue? | `RANK()`, `DENSE_RANK()` |
| `02_monthly_sales_trend.sql` | How does each month's revenue compare with the previous month? | `LAG()` |
| `03_running_sales_total.sql` | How does cumulative sales revenue build over time? | `SUM() OVER (...)` |
| `04_cashier_performance_ranking.sql` | How do cashiers compare by sales revenue and sales count? | `DENSE_RANK()`, `ROW_NUMBER()` |

All four analytics scripts were executed successfully. Observed results included Paracetamol 500mg leading in units sold, Salbutamol Inhaler leading in revenue, June having the highest monthly revenue in the returned period, and Cashier 06 ranking first by recorded revenue. December's monthly result contains only one sale, so it should be interpreted cautiously.

## Design questions

### 1. What business problem does each procedure/function solve, and why should the logic live in the database?

The sale procedures coordinate sale headers, details, stock and payments while enforcing business rules close to the data. The restock procedure updates inventory in a controlled way, and the cursor procedure reports stock across medicines. The functions centralize sale-total calculation, stock checks, stock lookup and payment-status lookup. Database-side logic can be reused by different application clients and reduces the risk of inconsistent validation.

### 2. How will the code survive compatible column datatype or size changes?

Parameters and variables use column-anchored declarations such as `SALES.SALE_ID%TYPE` and `MEDICINE.QUANTITY_IN_STOCK%TYPE`. This avoids repeating column datatypes and sizes in PL/SQL declarations. A schema change can still require recompilation and review if it changes meaning or compatibility.

### 3. Which values might change, and how is hardcoding avoided?

IDs, quantities and transaction references are supplied as parameters or retrieved from tables. Prices and totals are read from sale-detail data rather than duplicated as constants. Payment methods are validated centrally in the package helper. If administrators later need to change allowed methods or business thresholds without code deployment, these values should move into controlled configuration/reference tables; the current schema does not contain such a configuration table.

### 4. Which Oracle errors can occur, and how are they presented?

The subprograms handle expected conditions including missing rows (`NO_DATA_FOUND`), duplicate values (`DUP_VAL_ON_INDEX`), invalid values (`VALUE_ERROR`) and business-rule failures through named `RAISE_APPLICATION_ERROR` codes. Error messages identify the failed operation and expected correction. Unexpected errors are not silently ignored; transaction work is rolled back to the relevant savepoint and the error is propagated.

### 5. Where should COMMIT happen, and why?

The caller controls `COMMIT` or full `ROLLBACK` so multiple related operations can form one business transaction. The procedures establish savepoints for local recovery but do not commit each step. This prevents an early step from becoming permanent when a later step in the same sale/payment workflow fails.

### 6. What do the window-function results mean for business decisions?

Medicine rankings help identify products with high demand or revenue and can inform stock-planning reviews. `LAG` highlights changes between consecutive months for further investigation. A running total tracks cumulative revenue. Cashier rankings summarize recorded sales volume and revenue; they should be interpreted alongside shift and workload context, not as a standalone judgement of staff performance.

### 7. How is successful compilation proved?

Objects were compiled in SQL*Plus and checked through Oracle's object metadata. The procedures, functions, package specification and package body were observed with status `VALID`; `SHOW ERRORS PACKAGE BODY PKG_SALES` returned no errors. Final evidence should include a fresh `USER_OBJECTS` / `USER_ERRORS` verification and screenshots of compilation and test output.

### 8. What naming convention is used?

- Procedures: `PRC_`
- Functions: `FN_`
- Packages: `PKG_`
- Parameters: `P_`
- Local variables: `V_`
- Cursors: descriptive cursor names (for example, `CUR_MEDICINE_STOCK`)
- User-defined exceptions: `EX_`

Uppercase snake case and descriptive business terms make object purpose and dependencies easier to recognize.

## Testing and transaction evidence

Normal, invalid-input and selected boundary/error cases were executed for the procedures, functions and package operations. Observed successful checks include:

- Sale creation and adding a sale detail updated totals/stock during the test; rollback restored the tested values.
- Invalid quantities and insufficient stock were rejected with application errors.
- Payment recording returned a payment ID; invalid payment methods and duplicate payment attempts were rejected. The optional-reference boundary also passed: sale 25 accepted a CASH payment of 100 with a NULL transaction reference (payment ID 581), and rollback was verified by a follow-up count of zero.
- Restocking increased stock during the test; rollback restored the previous stock. The one-unit boundary passed for medicine 20: stock increased from 0 to 1, the OUT parameter returned 1, and rollback restored stock to 0.
- Function tests returned expected totals, stock, availability and payment status for the tested IDs; `FN_GET_PAYMENT_STATUS` was verified for both `PAID` (sale 100038) and `PENDING` (sale 100103), while missing IDs and null/invalid inputs raised the expected application errors. The PENDING-status boundary check explicitly compared the returned value with `PENDING` and passed. `FN_GET_MEDICINE_STOCK(20)` also passed a zero-stock lower-boundary check, returning 0 as expected. `FN_CHECK_MEDICINE_AVAILABILITY` also passed the exact-stock boundary: temporary stock 5 and requested quantity 5 returned 1; rollback restored medicine 20 to stock 0, confirmed by a follow-up query.
- Package functions returned the expected sale total and payment status; package restock was rolled back; invalid package inputs were rejected. `PKG_SALES.GET_SALE_TOTAL(25)` also passed the empty-detail boundary test by returning 0 for a valid sale with no detail rows. Package `CREATE_SALE`, `ADD_SALE_DETAIL`, `RECORD_PAYMENT` and `RESTOCK_MEDICINE` successful-path tests passed with rollback verification. `ADD_SALE_DETAIL` changed sale 25 from 100 to 450, reduced medicine 20 stock from 1 to 0, and inserted one detail; rollback restored total 100, stock 0 and detail count 0. `RECORD_PAYMENT` recorded amount 100 with status `PAID` for sale 25, returned payment ID 582, and rollback removed the test payment.
- All four analytics scripts and the explicit-cursor report executed successfully.

Test logs are stored under `tests/phase_v/`. The empty-sale boundary case for `FN_CALCULATE_SALE_TOTAL` was verified: a temporary sale with no detail rows returned zero, and rollback was confirmed by a follow-up count of zero. Test outputs must be recorded with expected and actual results; do not infer a passing case that was not executed. At least one rollback test demonstrates that a failed or deliberately reversed operation does not leave its tested changes in place.


### Package-level successful sale test — 2026-12-12

`PKG_SALES.CREATE_SALE` was tested with customer 22, cashier 2, medicine 20 (Paracetamol 500mg), and quantity 1. Medicine 20 had stock 0 and unit price 350 before the test. Inside a savepoint, stock was temporarily set to 1 and the package operation completed successfully.

| Check | Expected | Actual | Result |
|---|---:|---:|---|
| Sale total | 350 | 350 | PASS |
| Stock after sale | 0 | 0 | PASS |
| Matching sale detail rows | 1 | 1 | PASS |
| Sale rows after rollback | 0 | 0 | PASS |
| Stock after rollback | 0 | 0 | PASS |

The generated sale ID was 42. `ROLLBACK TO BEFORE_PACKAGE_CREATE_TEST` removed the temporary sale and detail and restored stock to 0. No test records were left behind. Full execution evidence is recorded in `tests/phase_v/08_package_create_sale_test_log.md`.

### Package-level successful add-detail test — 2026-12-12

`PKG_SALES.ADD_SALE_DETAIL` was tested using existing sale 25 (initial total 100), medicine 20 (stock 0, unit price 350), and quantity 1. Stock was temporarily set to 1 inside a savepoint. The package inserted one detail, increased the sale total to 450, and reduced stock to 0. `ROLLBACK TO BEFORE_PACKAGE_ADD_DETAIL` restored the sale total to 100 and stock to 0; the matching detail count returned to 0. No test detail remained. Full execution evidence is recorded in `tests/phase_v/09_package_add_sale_detail_test_log.md`.

### Package-level successful payment test — 2026-12-12

`PKG_SALES.RECORD_PAYMENT` was tested on sale 25 (total 100), which had no existing payment. The package recorded a CASH payment with a NULL transaction reference, returned payment ID 582, and stored amount 100 with status `PAID`. `ROLLBACK TO BEFORE_PACKAGE_PAYMENT_TEST` removed the test payment; the follow-up payment count for ID 582 was 0. Full execution evidence is recorded in `tests/phase_v/10_package_record_payment_test_log.md`.

### Package-level one-unit restock boundary test — 2026-12-12

`PKG_SALES.RESTOCK_MEDICINE` was tested for medicine 20, whose initial stock was 0, using a restock quantity of 1. The OUT parameter returned 1 and the table showed stock 1. `ROLLBACK TO BEFORE_PACKAGE_RESTOCK_TEST` restored stock to 0. Full execution evidence is recorded in `tests/phase_v/11_package_restock_test_log.md`.

## Script headers and organization

SQL scripts are numbered in dependency/order sequence and include the required student ID, group and project identification in their comment headers. Code is organized under:

- `plsql/procedures/`
- `plsql/functions/`
- `plsql/packages/`
- `plsql/analytics/`
- `tests/phase_v/`
- `screenshots/phase_v/`

## Final verification checklist

- [x] Five procedures implemented and compiled.
- [x] Four functions implemented and compiled.
- [x] Package specification and body compiled.
- [x] Private package helper implemented.
- [x] Explicit cursor and `BULK COLLECT` implemented and executed.
- [x] Four window-function analytics implemented and executed.
- [x] Exception handling and savepoint-based rollback behavior implemented.
- [x] Capture and commit final screenshots.
- [x] Run and record the final consolidated object-validity query: 11 objects VALID; no rows in USER_ERRORS.
- [x] Complete normal, boundary and invalid-input tests for the public procedures/functions and package operations; see the individual test logs under `tests/phase_v/`.

### Package GET_PAYMENT_STATUS invalid-input test
- Called `PKG_SALES.GET_PAYMENT_STATUS(999999)` for an ID without a payment record.
- Expected and received **ORA-20071: No payment record was found for this sale.**
- The exception was caught and displayed by the test block; the block completed successfully.
- Evidence: [`tests/phase_v/13_package_get_payment_status_invalid_test_log.md`](../tests/phase_v/13_package_get_payment_status_invalid_test_log.md).

### Package GET_PAYMENT_STATUS pending-status test
- Called `PKG_SALES.GET_PAYMENT_STATUS(100103)` for a sale with a PENDING payment.
- Expected and received **PENDING**.
- Evidence: [`tests/phase_v/14_package_get_payment_status_pending_test_log.md`](../tests/phase_v/14_package_get_payment_status_pending_test_log.md).

### Package GET_SALE_TOTAL invalid-input test
- Called `PKG_SALES.GET_SALE_TOTAL(999999)` using a nonexistent sale ID.
- Expected and received **ORA-20041: Sale ID was not found.**
- The exception was caught by the test block.
- Evidence: [`tests/phase_v/15_package_get_sale_total_invalid_test_log.md`](../tests/phase_v/15_package_get_sale_total_invalid_test_log.md).

### Package GET_SALE_TOTAL NULL-input test
- Called `PKG_SALES.GET_SALE_TOTAL(NULL)`.
- Expected and received **ORA-20040: Sale ID is required.**
- The exception was caught by the test block.
- Evidence: [`tests/phase_v/16_package_get_sale_total_null_test_log.md`](../tests/phase_v/16_package_get_sale_total_null_test_log.md).

### Package ADD_SALE_DETAIL invalid-quantity test
- Called `PKG_SALES.ADD_SALE_DETAIL` for sale 25 and medicine 20 with quantity `0`.
- Expected and received **ORA-20011: Quantity must be greater than zero.**
- The exception was caught by the test block.
- Evidence: [`tests/phase_v/17_package_add_sale_detail_invalid_quantity_test_log.md`](../tests/phase_v/17_package_add_sale_detail_invalid_quantity_test_log.md).

### Package RECORD_PAYMENT invalid-method test
- Called `PKG_SALES.RECORD_PAYMENT` for sale 25 using unsupported method `CHEQUE`.
- Expected and received **ORA-20080: Invalid payment method. Use CASH, BANK_TRANSFER, or MOBILE_MONEY.**
- The exception was caught by the test block.
- Evidence: [`tests/phase_v/18_package_record_payment_invalid_method_test_log.md`](../tests/phase_v/18_package_record_payment_invalid_method_test_log.md).

### Package RESTOCK_MEDICINE invalid-quantity test
- Called `PKG_SALES.RESTOCK_MEDICINE` for medicine 20 with quantity `0`.
- Expected and received **ORA-20031: Restock quantity must be greater than zero.**
- The exception was caught by the test block.
- Evidence: [`tests/phase_v/19_package_restock_medicine_invalid_quantity_test_log.md`](../tests/phase_v/19_package_restock_medicine_invalid_quantity_test_log.md).


## Final compilation verification — 2026-12-12

The final SQL*Plus verification queried `USER_OBJECTS` for all five procedures, four functions, the `PKG_SALES` specification and its body. All **11 objects** returned status `VALID`. A subsequent query of `USER_ERRORS` returned **no rows selected**. This confirms that no compilation errors are currently recorded for these PL/SQL objects.

The package-level test evidence also includes:
- `GET_PAYMENT_STATUS`: invalid sale/payment lookup raised and caught ORA-20071; sale 100103 returned the expected `PENDING` status.
- `GET_SALE_TOTAL`: sale 25 with no detail rows returned 0; nonexistent sale ID raised and caught ORA-20041; NULL sale ID raised and caught ORA-20040.
- `ADD_SALE_DETAIL`: zero quantity raised and caught ORA-20011.
- `RECORD_PAYMENT`: unsupported method `CHEQUE` raised and caught ORA-20080.
- `RESTOCK_MEDICINE`: zero restock quantity raised and caught ORA-20031.

Final SQL*Plus output was checked directly during the verification session. The test logs and screenshots are maintained in the repository.

## Final deliverables audit — 2026-12-12

The Phase V repository contents were checked on the `main` branch.

| Deliverable | Verified contents | Audit |
|---|---:|---|
| Procedure scripts | 5 numbered SQL files | PASS |
| Function scripts | 4 numbered SQL files | PASS |
| Package scripts | Specification and body (2 SQL files) | PASS |
| Analytics scripts | 4 numbered SQL files | PASS |
| Test evidence logs | 19 Markdown logs in `tests/phase_v/` | PASS |
| Screenshots | 9 PNG files in `screenshots/phase_v/` | PASS |
| Design and implementation documentation | This `README.md`, including all 8 design-question answers | PASS |
| SQL script identity headers | Student ID, group and project checked across all 15 Phase V SQL scripts | PASS |

During the audit, the explicit-cursor script header was completed to include the project member name, student ID, group and project. All required Phase V implementation and evidence folders contain their expected files.

**Oracle runtime verification:** 11 relevant PL/SQL objects reported `VALID`; `USER_ERRORS` returned no rows. These results were observed in SQL*Plus on 2026-12-12.

**Audit conclusion:** The Phase V deliverable structure, implementation scripts, test logs, screenshots and documentation are present in the repository. The Oracle compilation verification passed. The SQL*Plus execution evidence is recorded in the test logs; the database itself is not part of this GitHub file audit.
