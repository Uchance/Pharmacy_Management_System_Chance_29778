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

## Project overview

The Pharmacy Management System is an Oracle Database project for organizing pharmacy sales, medicine records, customer information, supplier information, cashier activity, and payment records. It combines relational database design, data preparation, PL/SQL programming, auditing, access control, and performance analysis.

The seven core tables are SUPPLIER, MEDICINE, CUSTOMER, CASHIER, SALES, SALE_DETAILS, and PAYMENT. The `SALE_DETAILS` table resolves the many-to-many relationship between sales and medicines.

## Phase VII innovation — Interactive management interface

The project includes an Oracle-connected Streamlit interface in [innovation/app.py](innovation/app.py). It provides:
- Overview and reporting dashboard.
- Add-record forms for all seven tables.
- Inventory receiving/restocking.
- Sales and payment browsing.
- Cashier record browsing.
- A table browser for the seven core tables.

The interface uses the actual Oracle schema and controlled PL/SQL APIs. `PKG_DASHBOARD_ENTRY` handles supplier, medicine, customer, and cashier creation. Existing `PKG_SALES` routines handle sales, sale details, payments, and stock receiving. The dashboard account receives SELECT and EXECUTE privileges only; it does not receive direct INSERT, UPDATE, DELETE, or DBA privileges. Oracle constraints and triggers remain authoritative and may reject restricted operations.

### Enable the interface's data-entry features

Connect as `CHANCE_ADMIN` to `TUE_29778_CHANCE_PHARM_DB` and run these scripts in order:

1. `@innovation/pkg_dashboard_entry.sql`
2. Confirm `PKG_DASHBOARD_ENTRY` and `PKG_SALES` are VALID.
3. `@innovation/grant_dashboard_entry.sql`

Then follow [innovation/README.md](innovation/README.md) for local installation, secure environment configuration, and launch instructions. Never commit database passwords.

## Dataset and data preparation

- Source: [Pharmacy Sample Database](https://databasesample.com/datasets/pharmacy-sample-database)
- Licence: CC0 1.0 Public Domain, as recorded by the dataset provider and dataset card.
- Raw file: [pharmacy_management_dataset.csv](data/raw/pharmacy_management_dataset.csv)
- Dataset card: [dataset_card.md](data/raw/dataset_card.md)
- Size: 171,394 bytes; 600 records; 34 columns.

The raw CSV is retained unchanged. The dataset card documents quality observations and preparation decisions. The source is an adapted sample, not verified live pharmacy transactions.

## Business process

The modeled process includes customer medicine requests, pharmacist verification and availability checking, cashier sales and payment processing, bank/payment-system confirmation, and stock replenishment involving the stock manager and supplier.

- [Business-process PDF](docs/Business_process/Business_process_diagram.pdf)
- [Published Lucidchart diagram](https://lucid.app/lucidchart/aef4b385-84f8-42f5-95aa-d7b96af15c2a/edit?viewport_loc=-510%2C-3093%2C1765%2C859%2C0_0&invitationId=inv_3cd323df-fc41-43ce-bddb-dc41315d385e)

## Database design

- [ERD image](docs/design/erd.png)
- [Editable ERD](docs/design/erd.drawio)
- [Data dictionary](docs/design/data_dictionary.md)
- [Relational schema](docs/design/relational_schema.md)
- [Normalization notes](docs/design/normalization.md)

The database uses primary keys, foreign keys, unique constraints, check constraints, identity columns, and documented delete rules.

## Oracle environment and setup

The project PDB is `TUE_29778_CHANCE_PHARM_DB`; the schema owner is `CHANCE_ADMIN`. Do not commit passwords, connection secrets, or private configuration files.

Fresh-environment scripts are in `database/setup/`; table, constraint, index, and view scripts are in `database/ddl/`; staging, cleaning, and loading scripts are in `database/dml/`. Review each script header and execute in the documented phase/dependency order. Do not rerun PDB creation scripts against an existing project PDB.

Connect to the existing PDB in SQL*Plus:

```sql
CONNECT CHANCE_ADMIN@localhost:1521/TUE_29778_CHANCE_PHARM_DB
SHOW USER;
SELECT SYS_CONTEXT('USERENV','CON_NAME') AS PDB_NAME FROM DUAL;
```

## PL/SQL, triggers, security and audit

The project includes procedures, functions, packages and analytical queries for sales, sale details, payments, restocking, medicine availability, stock retrieval, sale totals and payment status.

Phase VI implements three enabled triggers:
- `TRG_CASHIER_BEFORE_DML`
- `TRG_CASHIER_AFTER_DML`
- `TRG_SALE_DETAILS_COMPOUND`

The project demonstrates restricted-day checks, autonomous audit writing, limited employee privileges, denied operations, and bind-variable use. Trigger enforcement applies to the tables covered by the implemented triggers; it is not universal across every table. See [Phase VI report](docs/phase6_report.md), [PDF report](docs/Phase_VI_Report_Pharmacy_Management.pdf), and [evidence checklist](docs/phase6_evidence_checklist.md).

## Data pipeline

The project pipeline follows the stages shown below, from the raw sample CSV through quality checks, staging and cleaning, relational mapping and loading, Oracle constraints, PL/SQL analytics, trigger-based controls and audit, and the Streamlit dashboard.

![Pharmacy Management System data pipeline](docs/pipeline/data_pipeline.svg)

- [Open the data pipeline diagram](docs/pipeline/data_pipeline.svg)
- [Browse the pipeline deliverables](docs/pipeline/)

## Repository map

| Location | Contents |
|---|---|
| `data/raw/` | Raw CSV and dataset card |
| `docs/research/`, `docs/proposal/` | Research and proposal |
| `docs/business_process/`, `docs/design/` | Business process and database design |
| `database/setup/`, `database/ddl/`, `database/dml/` | Oracle setup, schema and data scripts |
| `plsql/` | Procedures, functions, packages, analytics and triggers |
| `queries/`, `tests/`, `trace/` | Reports, tests and performance evidence |
| `innovation/` | Streamlit application, PL/SQL entry package, grants and setup guide |
| `docs/pipeline/`, `docs/presentation/` | Phase VII pipeline and presentation deliverables |

## Selected references

- Oracle. (n.d.). *Oracle Database SQL Language Reference*. https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/
- Oracle. (n.d.). *python-oracledb documentation*. https://python-oracledb.readthedocs.io/
- Streamlit. (n.d.). *Streamlit documentation*. https://docs.streamlit.io/
- World Health Organization. (2020). *Good storage and distribution practices for medical products*. https://www.who.int/publications/m/item/trs-1025-annex-7

**Project repository:** [Uchance/Pharmacy_Management_System_Chance_29778](https://github.com/Uchance/Pharmacy_Management_System_Chance_29778)
