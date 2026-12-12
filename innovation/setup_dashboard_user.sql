-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Phase: VII - Innovation
-- Purpose: Create a dedicated read-only account for the Streamlit dashboard.
-- Run as an authorized DBA or CHANCE_ADMIN with user/grant privileges
-- while connected to TUE_29778_CHANCE_PHARM_DB.
--
-- IMPORTANT: Set a strong password locally when prompted. Never commit it.

ACCEPT dashboard_password CHAR PROMPT 'Enter a strong password for PHARM_DASHBOARD: ' HIDE

CREATE USER PHARM_DASHBOARD IDENTIFIED BY "&dashboard_password";
GRANT CREATE SESSION TO PHARM_DASHBOARD;

GRANT SELECT ON CHANCE_ADMIN.SALES TO PHARM_DASHBOARD;
GRANT SELECT ON CHANCE_ADMIN.VW_SALES_REPORT TO PHARM_DASHBOARD;
GRANT SELECT ON CHANCE_ADMIN.VW_SALES_SUMMARY TO PHARM_DASHBOARD;
GRANT SELECT ON CHANCE_ADMIN.VW_MEDICINE_READONLY TO PHARM_DASHBOARD;

UNDEFINE dashboard_password

PROMPT Dashboard account created. Verify grants before connecting the application.
