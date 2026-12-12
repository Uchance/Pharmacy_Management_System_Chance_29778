# Oracle Pharmacy Dashboard

**Owner:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

## Purpose

This innovation is a graphical, read-only Streamlit dashboard connected to the project's Oracle PDB, `TUE_29778_CHANCE_PHARM_DB`. It displays live sales totals and trends, cashier summaries, medicine stock, top-selling medicines, and recent sale details.

The dashboard is a monitoring and presentation layer. It does not create sales, change stock, record payments, or modify audit records. Business rules remain in Oracle PL/SQL and database triggers.

## Technology

- Python 3
- Streamlit
- python-oracledb (Thin mode; no Oracle Client installation is normally required)
- pandas
- Oracle Database 21c XE

## 1. Create a least-privilege dashboard account

Connect to the project PDB using an authorized database administrator or `CHANCE_ADMIN`, then run:

```sql
@innovation/setup_dashboard_user.sql
```

The script prompts for a password without displaying it. It creates `PHARM_DASHBOARD`, grants `CREATE SESSION`, and grants SELECT only on the data objects used by the dashboard. It does not grant DML, DBA, or access to `AUDIT_LOG`.

If the user already exists, do not rerun the CREATE USER statement. An authorized administrator should inspect and grant only the missing privileges.

## 2. Install the application

From the repository root:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
py -m pip install -r innovation/requirements.txt
```

## 3. Configure local connection variables

Set the password in the local terminal session. Do not put it in GitHub or in source code.

```powershell
$env:PHARMACY_DB_USER = "PHARM_DASHBOARD"
$env:PHARMACY_DB_PASSWORD = "your-local-password"
$env:PHARMACY_DB_DSN = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"
```

The application uses these environment variables and does not require a committed secrets file.

## 4. Start the dashboard

From the repository root:

```powershell
py -m streamlit run innovation/app.py
```

Streamlit prints the local address to open in a browser. Keep the terminal running while using the dashboard.

## Dashboard features

- Confirms the connected database, PDB, and session user.
- Refuses to display project data if the connection is to a different PDB.
- Filters sales and reports by a selected date range.
- Displays sales count, sales revenue, and average sale.
- Shows daily sales trend, cashier performance, medicine stock, top-selling medicines, and recent sale details.
- Uses bind variables for date filters.

The low-stock indicator is a dashboard-only threshold of 10 units; it is not represented as an implemented Oracle reorder rule.

## Security design

- Dedicated `PHARM_DASHBOARD` account with SELECT-only privileges on required objects.
- No INSERT, UPDATE, DELETE, or EXECUTE privileges are granted by the setup script.
- No database password is stored in the repository.
- No transaction-writing controls are exposed in the interface.
- The dashboard does not read `AUDIT_LOG`; audit evidence remains available to the administrator through the Phase VI evidence queries.
- Existing Oracle triggers and PL/SQL routines remain authoritative for database business rules.

## Validation and evidence

The dashboard source and setup script are committed, but a live connection test must be completed on the student's computer against the actual PDB. Save screenshots under `screenshots/phase_vii/` showing the connected PDB name, dashboard metrics, inventory, and sales view. Do not label screenshots as live evidence until the app has successfully connected to the local database.
