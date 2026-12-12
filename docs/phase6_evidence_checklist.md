# Phase VI Evidence Checklist

**Project:** Pharmacy Management System  
**Student:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**PDB:** TUE_29778_CHANCE_PHARM_DB

## Files currently prepared

- `docs/phase6_report.md` — report answering all eight assignment questions.
- `queries/phase6_evidence_queries.sql` — SQL*Plus script for capturing PDB, trigger, program-unit, audit, privilege, and holiday-calendar evidence.

## Evidence still required

The following evidence must come from the actual Oracle XE session and must not be fabricated:

1. Screenshot showing `CHANCE_ADMIN` connected to `TUE_29778_CHANCE_PHARM_DB`, with trigger/function status.
2. Screenshot of the audit query showing the denied employee attempts and the allowed weekend operation.
3. Screenshot of the `PHARM_EMP` access-denied tests for `AUDIT_LOG`, `HOLIDAYS`, and `PHASE6_TEST_CONTROL`.
4. Screenshot of the bind-variable SQL injection test showing the normal value returns the cashier row and the SQL-like value returns no rows.
5. Screenshot of the TKPROF output for Transaction 1.
6. Screenshot of the TKPROF output for Transaction 2.

## Trace report files

The report describes the two TKPROF captures using the measurements observed during testing. The expected repository artifacts are:

- `trace/phase6_transaction1.prf`
- `trace/phase6_transaction2.prf`
- `trace/phase6_transactions.prf` (combined supplementary report)

A repository check on 12 December 2026 did not find these exact paths on the current `main` branch. Re-add the actual generated files from the local project folder; do not recreate or invent TKPROF output.

## Capture instructions

1. Connect as `CHANCE_ADMIN` in SQL*Plus to the PDB named above.
2. Run `@queries/phase6_evidence_queries.sql` from the project directory (or run its statements in SQL*Plus).
3. Capture the result windows with the PDB name visible.
4. Capture the employee access-denied tests and the two TKPROF reports.
5. Save screenshots in `screenshots/phase6/` using descriptive names.
6. Add the original TKPROF `.prf` files to `trace/`.
7. Export the final report as `docs/phase6_report.pdf` after reviewing the Markdown report.

## Accuracy and scope notes

- The verified trigger coverage is currently `CASHIER` and `SALE_DETAILS`; do not state that every operational table is protected unless further triggers are added and tested.
- The holiday table is administrator-maintained. The temporary test holiday was removed, and the current calendar should be checked before claiming official holiday dates are loaded.
- The test date override should remain NULL outside controlled tests.
- Audit timestamps record the actual event timestamp, while the override controls the date classification used by the triggers.
