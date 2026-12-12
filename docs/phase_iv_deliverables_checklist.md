# Phase IV GitHub Deliverables Checklist

**Project:** Pharmacy Management System  
**Student:** Uwamahoro Chance | **ID:** 29778 | **Group:** TUE

## Files added

- [x] Phase IV report: docs/phase_iv_report.md (original Docs/phase_iv_report.md retained).
- [x] ERD image: docs/design/erd.png.
- [x] Editable ERD source: docs/design/erd.drawio.
- [x] Data dictionary: docs/design/data_dictionary.md.
- [x] Table creation: database/ddl/01_create_tables.sql.
- [x] Constraints: database/ddl/02_constraints.sql.
- [x] Indexes: database/ddl/03_indexes.sql.
- [x] Views: database/ddl/04_views.sql.
- [x] Staging DDL/import instructions: database/dml/05_staging_load.sql.
- [x] SQL*Loader control file: database/dml/load_pharmacy.ctl.
- [x] Cleaning: database/dml/06_clean.sql.
- [x] Original supplier seed data: database/dml/00_seed_existing_suppliers.sql.
- [x] Main-table load: database/dml/07_load_tables.sql.
- [x] Constraint tests: database/tests/08_constraint_tests.sql.
- [x] Delete-rule tests: database/tests/09_cascade_tests.sql.
- [x] Validation: database/tests/10_validation.sql.
- [x] Reporting queries: queries/phase_iv_reporting.sql.

## Screenshots still required

Add genuine SQL*Plus screenshots to screenshots/phase_iv/:
1. SQL*Loader import: 600 rows loaded.
2. Cleaning: 588 clean rows, 12 exact duplicates removed, 37 missing dates.
3. Final seven-table counts.
4. Constraint tests and expected Oracle errors.
5. CASCADE, SET NULL, and NO ACTION tests.
6. Index list and execution-plan comparison.
7. View counts: 1,134, 6, and 12.
8. Final validation: zero orphans, zero sales/payment mismatches, zero invalid quantities/prices.

Do not create simulated screenshots. Capture genuine output from Oracle.

## Execution notes

- DDL and data-load scripts are one-time scripts; do not rerun them against the populated database.
- The recorded project database had ten baseline suppliers before the five source suppliers were added.
- The raw CSV remains unchanged. Twelve exact duplicate rows were removed in the clean copy. Thirty-seven undated records remain in staging and are excluded from transaction tables.
- Approved placeholders are documented: customer emails, cashier phones, internal medicine barcodes, stock quantity zero, and NULL expiry dates. Payment dates use sale dates; transaction references remain NULL.
- Never commit database passwords to GitHub.
