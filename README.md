# Pharmacy Management System

## Project identity

| Item | Details |
|---|---|
| Project | Pharmacy Management System |
| Student | Uwamahoro Chance |
| Student ID | 29778 |
| Group | TUE |
| Oracle PDB | `TUE_29778_CHANCE_PHARM_DB` |
| Database administrator | `CHANCE_ADMIN` |
| Repository | [Pharmacy Management System – GitHub](https://github.com/Uchance/Pharmacy_Management_System_Chance_29778) |

## 1. Project overview

The Pharmacy Management System is an Oracle Database project for organizing pharmacy sales, medicine records, customer information, supplier information, cashier activity, and payment records. It combines relational database design, data preparation, PL/SQL programming, auditing, access control, and performance analysis.

### Problem statement

Pharmacy operations depend on accurate records of medicines, sales, payments, suppliers, and stock. Disconnected or duplicated records can make it difficult to retrieve reliable information, monitor transactions, and maintain accountability. The project addresses these challenges through a centralized relational database with integrity constraints, reusable PL/SQL logic, controlled access, and audit records.

### Objectives

- Organize pharmacy data in a normalized Oracle relational database.
- Maintain consistent records for medicines, suppliers, customers, cashiers, sales, sale details, and payments.
- Support common pharmacy operations through PL/SQL procedures, functions, packages, and analytical queries.
- Apply database constraints, indexes, and appropriate referential actions.
- Enforce selected business rules with triggers and restrict employee privileges.
- Record relevant database activity and demonstrate security and performance evidence.
- Provide a user-friendly dashboard interface as the Phase VII innovation.

## 2. Dataset and data preparation

- **Source:** [Pharmacy Sample Database](https://databasesample.com/datasets/pharmacy-sample-database)
- **Licence:** CC0 1.0 Public Domain, as stated by the dataset provider and recorded in the dataset card.
- **Project raw file:** [pharmacy_management_dataset.csv](data/raw/pharmacy_management_dataset.csv)
- **Dataset card:** [dataset_card.md](data/raw/dataset_card.md)
- **Size:** 171,394 bytes; 600 data records; 34 columns.
- **Record meaning:** One pharmacy sale record, with up to three medicine-item groups represented in the source row.

The project keeps the downloaded raw CSV unchanged. The dataset card documents its structure, quality observations, and preparation. Reported quality issues include duplicate rows, missing sale dates, and blank cells. The source dataset is an adapted sample and does not represent verified live pharmacy transactions. The implemented database uses a focused seven-table model; fields outside that model are not treated as implemented features.

## 3. Business process

The modeled process covers a customer requesting medicine, pharmacist verification and availability checking, cashier sales and payment processing, bank/payment-system confirmation, and stock replenishment involving the stock manager and supplier.

**Actors:** Customer, Pharmacist, Cashier, Bank/Payment System, Stock Manager, and Supplier.

**Modeling tool:** Lucidchart.

- [Open the published BPMN / business-process diagram](https://lucid.app/lucidchart/aef4b385-84f8-42f5-95aa-d7b96af15c2a/edit?viewport_loc=-510%2C-3093%2C1765%2C859%2C0_0&invitationId=inv_3cd323df-fc41-43ce-bddb-dc41315d385e)
- [Business-process PDF in the repository](docs/Business_process/Business_process_diagram.pdf)

## 4. Database design

The implemented relational model contains seven core tables:

1. `SUPPLIER`
2. `MEDICINE`
3. `CUSTOMER`
4. `CASHIER`
5. `SALES`
6. `SALE_DETAILS`
7. `PAYMENT`

The `SALE_DETAILS` table resolves the many-to-many relationship between sales and medicines. The design uses primary keys, foreign keys, unique and check constraints, and documented delete rules.

- [ERD image](docs/design/erd.png)
- [Editable ERD source](docs/design/erd.drawio)
- [Data dictionary](docs/design/data_dictionary.md)
- [Relational schema](docs/design/relational_schema.md)
- [Normalization notes](docs/design/normalization.md)

## 5. Oracle environment

The project was implemented and tested on Oracle Database 21c Express Edition using the PDB:

`TUE_29778_CHANCE_PHARM_DB`

The schema owner used for project administration is `CHANCE_ADMIN`. A separate employee account, `PHARM_EMP`, is used for restricted-access demonstrations. **Do not commit database passwords, connection secrets, or private configuration files to GitHub.**

### Connect to the existing PDB

Open SQL*Plus and connect using the credentials configured on the local Oracle installation:

```sql
CONNECT CHANCE_ADMIN@localhost:1521/TUE_29778_CHANCE_PHARM_DB
SHOW USER;
SELECT SYS_CONTEXT('USERENV', 'CON_NAME') AS PDB_NAME FROM DUAL;
```

Enter the password only at the SQL*Plus prompt. Do not put it in the command, source files, or repository.

### Fresh-environment setup order

The setup scripts are in `database/setup/`. Run them only in an appropriate Oracle administrative session and follow the comments in each script. A PDB creation script is for a fresh environment; do not rerun it against the already-created project PDB.

1. `database/setup/01_create_pdb.sql` — create the project PDB in a fresh environment.
2. `database/setup/02_create_user.sql` — create/configure the project administrator in the PDB.
3. `database/setup/03_tablespaces.sql` — create/configure project tablespaces.
4. `database/setup/04_archive_log.sql` — configure the archive/logging requirement described in the script.
5. `database/setup/05_verify.sql` — verify the setup.

After setup, connect as `CHANCE_ADMIN` to the project PDB. Run the database build scripts in this order:

1. DDL: `database/ddl/01_create_tables.sql`
2. Constraints: `database/ddl/02_constraints.sql`
3. Indexes: `database/ddl/03_indexes.sql`
4. Views: `database/ddl/04_views.sql`
5. DML preparation/loading: review and run the scripts under `database/dml/` in sequence: `00_seed_existing_suppliers.sql`, `05_staging_load.sql`, `06_clean.sql`, and `07_load_tables.sql`.

Then compile the PL/SQL source files in dependency order: functions and procedures, package specification before package body, analytics, and trigger definitions. Run the test scripts and evidence queries after compilation. Review each script's header and comments before execution; some scripts are phase-specific and may assume that earlier objects and data already exist. For the exact current phase evidence, use [Phase VI evidence queries](queries/phase6_evidence_queries.sql) and [Phase VI evidence checklist](docs/phase6_evidence_checklist.md).

**Important:** The repository contains both older capitalized folders (`Database/`, `Data/`, and `Docs/`) and newer lowercase folders (`database/` and `docs/`). Paths are case-sensitive on some systems. Use the exact paths shown in the repository.

## 6. PL/SQL implementation

The project includes reusable procedures and functions for sales, sale details, payments, restocking, medicine availability, stock retrieval, sale totals, and payment status. It also includes a sales package and analytical SQL using window functions, including medicine-sales ranking, monthly sales trends, running sales totals, and cashier-performance ranking.

The Phase V implementation was compiled and tested in the project PDB. The Phase V report and evidence are retained in the repository's phase documentation and test folders.

## 7. Triggers, security, and auditing

Phase VI implements three enabled triggers:

- `TRG_CASHIER_BEFORE_DML`
- `TRG_CASHIER_AFTER_DML`
- `TRG_SALE_DETAILS_COMPOUND`

The implementation includes restricted-day checking, an autonomous audit-writing procedure, and an employee account with limited object privileges. Tests demonstrated denied employee operations being recorded in `AUDIT_LOG`, an allowed test operation, privilege restrictions, and bind-variable handling to prevent SQL injection through the demonstrated query.

The current enforcement scope is limited to the tables covered by the implemented triggers; it should not be interpreted as universal enforcement across every operational table. The holiday calendar was empty in the final evidence run, and the test-date override was reset to NULL. See the [Phase VI report](docs/phase6_report.md), [PDF report](docs/Phase_VI_Report_Pharmacy_Management.pdf), and [evidence checklist](docs/phase6_evidence_checklist.md) for test results and limitations.

## 8. Phase VII innovation: interactive pharmacy management interface

The innovation is an **Oracle-connected Streamlit application** with a graphical interface for viewing and adding records across all seven tables. The source application is in [innovation/app.py](innovation/app.py), with dependencies in [innovation/requirements.txt](innovation/requirements.txt), setup instructions in [innovation/README.md](innovation/README.md), the restricted PL/SQL package in [plsql/packages/03_pkg_dashboard_entry.sql](plsql/packages/03_pkg_dashboard_entry.sql), and dashboard grants in [innovation/02_grant_dashboard_interface.sql](innovation/02_grant_dashboard_interface.sql).

The interface provides an Add Record form and a records table for SUPPLIER, MEDICINE, CUSTOMER, CASHIER, SALES, SALE_DETAILS, and PAYMENT. It connects to `TUE_29778_CHANCE_PHARM_DB` using `PHARM_DASHBOARD`. This account receives SELECT privileges and EXECUTE on a restricted definer-rights package, but no direct INSERT, UPDATE, or DELETE privileges. Master-data inserts use the package; sales, sale-detail, and payment operations delegate to the existing `PKG_SALES` routines. Database constraints and triggers remain active. The live database setup and end-to-end interface test must still be completed on the local Oracle installation.

## 9. Data pipeline

The project pipeline is:

**Raw sample CSV → data profiling and quality assessment → staging and cleaning → relational mapping and loading → Oracle tables and constraints → PL/SQL operations and analytics → trigger-based controls and audit records → dashboard and final results.**

The detailed pipeline diagram is a Phase VII deliverable and will be stored at `docs/pipeline/data_pipeline.png` when completed.

## 10. Challenges and limitations

- The source CSV contains duplicate records, missing dates, and blank values that require documented cleaning decisions.
- The source is an adapted sample dataset, not a live pharmacy production database.
- The implemented seven-table schema intentionally focuses on core pharmacy sales and payment operations.
- Trigger enforcement is currently limited to the tables covered by the Phase VI triggers.
- The holiday reference table was not populated with an official holiday calendar in the final evidence run.
- The dashboard must be tested against the actual PDB and must respect database access controls.

## 11. Future work

- Complete the local Oracle setup and end-to-end validation of the seven-table Streamlit interface.
- Expand trigger coverage where additional business rules require database-level enforcement.
- Load and maintain an authoritative holiday calendar if restricted-day rules are retained.
- Add richer inventory movement and expiry reporting, supported by suitable source data and schema changes.
- Improve automated deployment, repeatable testing, and backup/recovery documentation.

## 12. Repository structure

| Location | Contents |
|---|---|
| `data/raw/` | Canonical raw CSV dataset and dataset card (original copies retained in `Data/Raw/`) |
| `docs/research/` and `docs/proposal/` | Research log and project proposal (original copies retained under `Docs/Research/`) |
| `docs/business_process/` | Phase VII business-process documentation location; published PDF remains in `docs/Business_process/` |
| `docs/design/` | ERD, relational schema, and data dictionary |
| `database/setup/` | PDB, user, tablespace, archive/log, and verification scripts |
| `database/ddl/` | Tables, constraints, indexes, and views |
| `database/dml/` | Staging, cleaning, and loading scripts |
| `plsql/` | Procedures, functions, packages, analytics, and trigger source location |
| `queries/` | Reporting and phase evidence queries |
| `tests/` and `screenshots/` | Test and implementation evidence |
| `docs/` | Design, reports, evidence, pipeline, and presentation documentation |
| `innovation/` | Streamlit dashboard source, setup, dependencies, and instructions |
| `trace/` | SQL Trace and TKPROF output evidence |

## 13. Selected references (APA style)

- Microsoft. (n.d.). *Database design basics*. https://support.microsoft.com/en-us/access/database-design-basics
- National Bank of Rwanda. (2021). *Law governing the payment system*. https://www.bnr.rw/documents/Law_governing_the_Payment_system_2021.pdf
- Oracle. (n.d.). *Oracle Database 19c SQL language reference: Constraints*. https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/constraint.html
- Oracle. (n.d.). *Oracle Database 19c SQL language reference: CREATE INDEX*. https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/CREATE-INDEX.html
- Rwanda Food and Drugs Authority. (2024). *Regulations governing good storage and distribution practices of medical products*. https://www.rwandafda.gov.rw/fileadmin/user_upload/RwandaFDA/E-Library/Regulations/Regulations_governing_Good_Storage_and_Distribution_Practices_of_Medical_Products_23.04.2024.pdf
- World Health Organization. (2014). *WHO Expert Committee on Specifications for Pharmaceutical Preparations: Technical Report Series No. 986, Module V: Distribution*. https://www.who.int/docs/default-source/medicines/norms-and-standards/guidelines/quality-control/trs986-annex3-who-model-quality-assurance-system-for-procurement-agencies.pdf
- World Health Organization. (2020). *Good storage and distribution practices for medical products*. https://www.who.int/publications/m/item/trs-1025-annex-7

---

**Project repository:** [Uchance/Pharmacy_Management_System_Chance_29778](https://github.com/Uchance/Pharmacy_Management_System_Chance_29778)
