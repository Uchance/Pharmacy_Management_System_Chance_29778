# Oracle Pharmacy Management Interface

**Owner:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System  
**PDB:** `TUE_29778_CHANCE_PHARM_DB`

## Purpose

The Streamlit application in `app.py` is an interactive interface for browsing all seven implemented tables and adding records through Oracle. It includes Overview, Add Records, Inventory, Sales & Payments, Cashier Operations, and Browse Tables modules.

## Technology

- Python 3
- Streamlit
- python-oracledb (Thin mode)
- pandas
- Oracle Database 21c XE

## 1. Compile the controlled entry package

Connect as `CHANCE_ADMIN` to `TUE_29778_CHANCE_PHARM_DB` in SQL*Plus, then run:

```sql
@innovation/pkg_dashboard_entry.sql
```

This creates `PKG_DASHBOARD_ENTRY`, which provides controlled insert operations for SUPPLIER, MEDICINE, CUSTOMER, and CASHIER. New medicines start with zero stock; stock receipts use the existing `PKG_SALES.RESTOCK_MEDICINE` procedure.

Sales, sale details, and payments use the existing `PKG_SALES` package. The sales procedure creates the sale and its first detail row, calculates the amount from the medicine price, and deducts stock. Additional detail rows update the sale total and stock. Payments take their amount from the sale total.

## 2. Grant dashboard privileges

After the package compiles successfully, run as `CHANCE_ADMIN`:

```sql
@innovation/grant_dashboard_entry.sql
```

This grants SELECT for interface browsing and EXECUTE on the two PL/SQL packages. It does **not** grant INSERT, UPDATE, DELETE, DBA, or direct table DML privileges to `PHARM_DASHBOARD`.

Check package status:

```sql
SELECT OBJECT_NAME, OBJECT_TYPE, STATUS
FROM USER_OBJECTS
WHERE OBJECT_NAME IN ('PKG_DASHBOARD_ENTRY','PKG_SALES')
ORDER BY OBJECT_NAME, OBJECT_TYPE;
```

Both package specification and body should be VALID.

## 3. Install dependencies

From the repository root:

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r innovation\requirements.txt
```

## 4. Configure local connection

Set the credentials in a local PowerShell session only. Do not commit passwords or secrets:

```powershell
$env:PHARMACY_DB_USER = "PHARM_DASHBOARD"
$env:PHARMACY_DB_DSN = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"
$cred = Get-Credential -UserName "PHARM_DASHBOARD" -Message "Enter your existing dashboard password"
$env:PHARMACY_DB_PASSWORD = $cred.GetNetworkCredential().Password
```

## 5. Run the application

```powershell
.\.venv\Scripts\python.exe -m streamlit run innovation\app.py
```

Open the local URL printed by Streamlit. Keep the terminal open while using the application.

## Interface modules

| Module | Functions |
|---|---|
| Overview | Sales count, revenue, average sale, stock indicator, sales trend and recent sales |
| Add Records — SUPPLIER | Add supplier contact information |
| Add Records — MEDICINE | Add a medicine linked to a supplier; new stock starts at zero |
| Add Records — CUSTOMER | Add customer contact information |
| Add Records — CASHIER | Add cashier information; database trigger restrictions remain active |
| Add Records — SALES | Create a sale and its first medicine detail using `PKG_SALES.CREATE_SALE` |
| Add Records — SALE_DETAILS | Add another medicine to an existing sale using `PKG_SALES.ADD_SALE_DETAIL` |
| Add Records — PAYMENT | Record payment using `PKG_SALES.RECORD_PAYMENT` |
| Inventory | Receive stock using `PKG_SALES.RESTOCK_MEDICINE` and browse inventory |
| Sales & Payments | Browse sales, details, and payment records |
| Cashier Operations | Browse cashier records |
| Browse Tables | Browse all seven core tables |

## Security and business rules

- The application checks that the connected PDB is exactly `TUE_29778_CHANCE_PHARM_DB`; it stops if the connection points elsewhere.
- `PHARM_DASHBOARD` receives SELECT and package EXECUTE privileges only. It has no direct table INSERT, UPDATE, or DELETE privileges.
- Supplier, medicine, customer, and cashier records are inserted through the definer-rights `PKG_DASHBOARD_ENTRY` package.
- Sales, sale details, payments, and stock receipts use existing `PKG_SALES` procedures. These routines validate references, stock availability, quantities, payment methods, and amounts.
- Oracle primary keys, foreign keys, unique constraints, check constraints, and triggers remain active.
- The cashier and sale-detail triggers may deny operations for the dashboard session on restricted days. The interface reports the Oracle error and does not attempt a bypass.
- The interface currently provides record creation and browsing, not arbitrary update/delete controls.
- Database credentials are read from local environment variables and are not stored in GitHub.

## Live validation checklist

Run the package scripts in the project PDB, start the application, and test each form with approved test data. Verify the generated records in SQL*Plus. Save genuine screenshots under `screenshots/phase_vii/` showing the project PDB and interface. Do not claim live database testing until it has been completed on the local Oracle installation.
