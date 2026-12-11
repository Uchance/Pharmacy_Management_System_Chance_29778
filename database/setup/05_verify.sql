-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Run the PDB-level checks while connected to TUE_29778_CHANCE_PHARM_DB.
-- Run the ARCHIVELOG check from a container where V$DATABASE is accessible.

-- PDB exists and is open (run from CDB$ROOT).
SELECT name, open_mode
FROM v$pdbs
WHERE name = 'TUE_29778_CHANCE_PHARM_DB';

-- PDB saved state (run from CDB$ROOT).
SELECT con_name, state
FROM dba_pdb_saved_states
WHERE con_name = 'TUE_29778_CHANCE_PHARM_DB';

-- Admin account settings (run in the PDB).
SELECT username, account_status, default_tablespace, temporary_tablespace
FROM dba_users
WHERE username = 'CHANCE_ADMIN';

-- DBA role (run in the PDB).
SELECT granted_role
FROM dba_role_privs
WHERE grantee = 'CHANCE_ADMIN'
  AND granted_role = 'DBA';

-- Unlimited quotas (run in the PDB).
SELECT tablespace_name, max_bytes
FROM dba_ts_quotas
WHERE username = 'CHANCE_ADMIN'
ORDER BY tablespace_name;

-- Project tablespace sizes and autoextend settings (run in the PDB).
SELECT tablespace_name, contents, status,
       ROUND(bytes / 1024 / 1024) AS size_mb,
       autoextensible,
       ROUND(maxbytes / 1024 / 1024) AS max_size_mb
FROM (
    SELECT tablespace_name, 'PERMANENT' AS contents,
           status, bytes, autoextensible, maxbytes
    FROM dba_data_files
    UNION ALL
    SELECT tablespace_name, 'TEMPORARY' AS contents,
           status, bytes, autoextensible, maxbytes
    FROM dba_temp_files
)
WHERE tablespace_name IN ('PHARM_DATA', 'PHARM_IDX', 'PHARM_TEMP')
ORDER BY tablespace_name;

-- ARCHIVELOG mode (run where V$DATABASE is accessible).
SELECT name, log_mode
FROM v$database;

-- HTTPS port configured for EM Express (run in the PDB).
SELECT DBMS_XDB_CONFIG.GETHTTPSPORT() AS https_port
FROM dual;
