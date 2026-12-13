# Pharmacy Management System — Interactive Interface

**Student:** Uwamahoro Chance | **Student ID:** 29778 | **Group:** TUE

The Streamlit application in \`app.py\` provides a browser interface connected to
\`TUE_29778_CHANCE_PHARM_DB\`. It includes an Add Record form and a records table
for each of the seven project tables:

- SUPPLIER
- MEDICINE
- CUSTOMER
- CASHIER
- SALES
- SALE_DETAILS
- PAYMENT

## Database installation

Connect as \`CHANCE_ADMIN\` to the project PDB and run these scripts in order:

\`\`\`sql
@plsql/packages/03_pkg_dashboard_entry.sql
@innovation/02_grant_dashboard_interface.sql
\`\`\`

The package script creates \`PKG_DASHBOARD_ENTRY\`. The grants script gives
\`PHARM_DASHBOARD\` SELECT on the seven tables and EXECUTE on that package.
It does not grant direct INSERT, UPDATE, DELETE, DBA, or unrestricted SQL access.

The package inserts supplier, medicine, customer, and cashier master records.
It delegates sale creation, sale-detail additions, and payment recording to
the existing \`PKG_SALES\` routines. Existing Oracle constraints and triggers
remain active. In particular, cashier insert restrictions are enforced by the
cashier trigger.

## Run the interface

Install dependencies from the repository root:

\`\`\`powershell
py -m pip install -r innovation/requirements.txt
\`\`\`

Set local credentials in PowerShell. Do not commit passwords:

\`\`\`powershell
$env:PHARMACY_DB_USER = "PHARM_DASHBOARD"
$cred = Get-Credential -UserName "PHARM_DASHBOARD" -Message "Enter the existing dashboard password"
$env:PHARMACY_DB_PASSWORD = $cred.GetNetworkCredential().Password
$env:PHARMACY_DB_DSN = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"
.\.venv\Scripts\python.exe -m streamlit run innovation\app.py
\`\`\`

## Interface behaviour

- Overview displays live database metrics and recent sales.
- Each table module displays existing rows and its own Add Record form.
- Medicines require an existing supplier.
- Sales require a cashier and an in-stock medicine; customer is optional.
- Sale Details require an existing sale and in-stock medicine.
- Payments can be recorded for sales that do not yet have a payment.
- Generated identity values are returned after successful sale/payment operations.
- Oracle errors are displayed so that constraint, stock, trigger, and business-rule
  rejections are visible.

This is an add-and-view interface, not a general-purpose SQL console. It does not
expose update/delete operations. The application must be tested against the live
project PDB after the two database scripts have been run.
