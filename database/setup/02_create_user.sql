-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Run as SYS or a suitably privileged account after connecting to the PDB.
-- CHANCE_ADMIN is created as the PDB administrator during PDB creation.
-- This script configures that existing account; it does not create a duplicate user.

ALTER SESSION SET CONTAINER = TUE_29778_CHANCE_PHARM_DB;

GRANT DBA TO CHANCE_ADMIN;

ALTER USER CHANCE_ADMIN
  DEFAULT TABLESPACE PHARM_DATA
  TEMPORARY TABLESPACE PHARM_TEMP;

ALTER USER CHANCE_ADMIN QUOTA UNLIMITED ON PHARM_DATA;
ALTER USER CHANCE_ADMIN QUOTA UNLIMITED ON PHARM_IDX;

-- Verify account settings and DBA role.
SELECT username, account_status, default_tablespace, temporary_tablespace
FROM dba_users
WHERE username = 'CHANCE_ADMIN';

SELECT granted_role
FROM dba_role_privs
WHERE grantee = 'CHANCE_ADMIN'
  AND granted_role = 'DBA';
