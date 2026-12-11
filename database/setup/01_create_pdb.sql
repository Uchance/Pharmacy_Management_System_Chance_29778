-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Run as SYSDBA from CDB$ROOT on a fresh installation only.
-- This PDB already exists in the submitted environment; do NOT rerun this script there.
-- Check SHOW PARAMETER db_create_file_dest. If OMF is not configured, add a
-- FILE_NAME_CONVERT clause using the actual PDB$SEED datafile directory.

SHOW CON_NAME;
-- Expected container: CDB$ROOT

ACCEPT admin_password CHAR PROMPT 'Enter the lab password for CHANCE_ADMIN: ' HIDE

CREATE PLUGGABLE DATABASE TUE_29778_CHANCE_PHARM_DB
  ADMIN USER CHANCE_ADMIN IDENTIFIED BY "&admin_password"
  ROLES = (PDB_DBA);

ALTER PLUGGABLE DATABASE TUE_29778_CHANCE_PHARM_DB OPEN READ WRITE;

ALTER PLUGGABLE DATABASE TUE_29778_CHANCE_PHARM_DB
  SAVE STATE;

-- Verify creation and open mode.
SELECT name, open_mode
FROM v$pdbs
WHERE name = 'TUE_29778_CHANCE_PHARM_DB';

SELECT con_name, state
FROM dba_pdb_saved_states
WHERE con_name = 'TUE_29778_CHANCE_PHARM_DB';
