# Phase V — PL/SQL Development

**Name:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**Database:** Oracle XE / `TUE_29778_CHANCE_PHARM_DB`

## Purpose and scope

This phase implements database-side business logic on the seven Phase IV tables: `SUPPLIER`, `MEDICINE`, `CUSTOMER`, `CASHIER`, `SALES`, `SALE_DETAILS`, and `PAYMENT`. The existing schema is retained; Phase V does not create a second database or replace the Phase IV tables.

## Planned PL/SQL components

The following is the implementation plan. Each object will be added as a separately numbered script and tested before the next component is accepted.

### Procedures (3–5)

1. **Create a sale** — create a sale header for a customer (optional) and cashier; use `OUT` to return the generated sale ID and `IN` parameters for the related IDs.
2. **Add a sale detail** — add a medicine and quantity to a sale; use `IN` parameters and an `OUT` parameter for the generated detail ID. Validate availability and adjust stock as one logical operation.
3. **Record a payment** — record payment method, amount, status and optional transaction reference for a sale.
4. **Restock medicine** — increase a medicine's stock quantity; use an `IN OUT` parameter where appropriate to return the resulting stock level.

### Functions (3–5)

1. **Calculate sale total** — return the sum of `QUANTITY * UNIT_PRICE` for a sale's details.
2. **Check medicine availability** — return whether the requested quantity can be fulfilled from `MEDICINE.QUANTITY_IN_STOCK`.
3. **Get medicine stock** — return the current stock quantity for a medicine.
4. **Get payment status** — look up the payment status for a sale.

Functions will be called by procedures and reporting/validation queries where their use is appropriate. Functions used in SQL will avoid side effects.

### Package

A sales-and-payment package will group the related public procedures and functions. A private helper in the package body will perform an internal validation/calculation that should not be callable directly by other users. The package specification will expose only the operations needed by callers.

### Explicit cursor and bulk processing

An explicit cursor will process multiple sale details for a sale or a selected batch of sales. The implementation will use `BULK COLLECT` and/or `FORALL` where suitable to reduce row-by-row context switching. Stock availability and transaction consistency will be checked before changes are committed by the calling program.

### Window-function analytics (3–5)

The analytics directory will contain independently runnable queries with the business question and interpretation documented:

1. Rank medicines by quantity sold using `RANK` or `DENSE_RANK`.
2. Compare each sale with the previous sale using `LAG`.
3. Calculate a running sales total using `SUM(...) OVER (...)`.
4. Rank cashier sales performance using an analytic ranking function.

### Exception handling

Every procedure and function will handle relevant predefined Oracle exceptions (for example, `NO_DATA_FOUND`, `TOO_MANY_ROWS`, and `DUP_VAL_ON_INDEX`) and use clearly named application errors for business-rule failures. Error messages will identify the failed operation without exposing credentials or sensitive information. Unexpected errors will be re-raised or translated without silently hiding the failure.

## Design questions

### 1. Which business problem does each procedure and function solve, and why should that logic live in the database rather than in the application?

The sale procedures protect the consistency of sale headers, sale details, medicine stock and payments. The functions centralize calculations and lookups such as sale totals, stock availability and payment status. Keeping these rules in the database makes them reusable by any application or reporting client connected to this schema and places validation close to the data it protects.

### 2. How will your code keep working if the data type or size of a column changes later?

Use `%TYPE` for variables and parameters tied to table columns and `%ROWTYPE` for records representing table rows. This reduces duplicated datatype declarations and allows declarations to follow compatible schema changes. Avoid hard-coding column lengths or numeric precision in PL/SQL declarations when a table column can supply the type.

### 3. Which values in your code might change in the future, and how will you avoid writing them directly into the code?

Medicine IDs, sale IDs, cashier IDs, quantities, prices, payment amounts, dates and transaction references will be supplied as parameters or retrieved from the database. Business thresholds and allowed payment/status values should be centralized and, if administrators need to change them without redeployment, moved to controlled configuration/reference data rather than scattered through program code. The current Phase IV schema has no separate configuration table, so this phase will not pretend one already exists.

### 4. Which Oracle errors can each subprogram raise, and how will you turn them into messages a user can understand?

Expected errors include `NO_DATA_FOUND` for unknown IDs, `TOO_MANY_ROWS` for a lookup that should be unique, `DUP_VAL_ON_INDEX` for duplicate unique values, `VALUE_ERROR` for conversion/size problems, and `ZERO_DIVIDE` where a calculation could divide by zero. Business-rule failures (such as insufficient stock, non-positive quantities, or an invalid payment amount) will use named application errors via `RAISE_APPLICATION_ERROR`. Each subprogram will have an exception section that gives a clear operation-specific message and does not silently suppress unexpected errors.

### 5. Where should each COMMIT happen: inside the procedure or in the program that calls it? Why?

The calling program should normally control `COMMIT` and `ROLLBACK`. This lets the caller treat creating a sale, adding its details, updating stock and recording its payment as one transaction. Procedures will not commit each individual step, because that could leave partial business operations permanently stored if a later step fails. A procedure may use a savepoint only when its documented transaction design requires a recoverable sub-operation; the caller remains responsible for the final transaction decision.

### 6. What does each window-function result tell you about your business, and what decision could someone make from it?

Medicine sales rankings identify high-demand products and can inform replenishment review. `LAG` comparisons show how a sale or period compares with its predecessor and can highlight changes that deserve investigation. Running totals show cumulative sales over time and help monitor progress. Cashier rankings provide a comparison of recorded sales activity and can support operational review; they should be interpreted with workload and shift context, not as a standalone measure of employee quality.

### 7. How will you prove that every object you created compiled without errors?

After compiling each procedure, function and package, query `USER_OBJECTS` for its status and `USER_ERRORS` for compiler diagnostics. The test scripts will also call each public subprogram with normal, boundary and invalid inputs. Screenshots will show the PDB/service context, compilation status and actual test output.

### 8. What naming convention will you use for procedures, functions, packages, cursors, exceptions, parameters and variables, and why does a convention matter?

Use descriptive names with consistent prefixes: procedures `PRC_`, functions `FN_`, packages `PKG_`, cursors `CUR_`, user-defined exceptions `EX_`, parameters `P_`, and local variables `V_`. Use uppercase snake case for Oracle object identifiers and meaningful business terms (for example, `PRC_RECORD_PAYMENT`, `FN_CALCULATE_SALE_TOTAL`, and `PKG_SALES`). Consistent names make dependencies, intent and debugging easier to understand.

## Transaction and testing strategy

Every procedure and function will have normal, boundary and invalid-input tests. Tests will record expected and actual results. At least one controlled failure test will demonstrate that a partially completed business operation is rolled back and leaves the relevant rows and stock quantities unchanged. Transaction tests will explicitly demonstrate `SAVEPOINT`, `ROLLBACK` and caller-controlled `COMMIT`.

## Script order and file headers

Scripts will be numbered in dependency order. Every SQL script will begin with a comment header containing the student's name, student ID, group and project name. Compile and test dependent objects only after their prerequisites exist.
