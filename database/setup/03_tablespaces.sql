-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System
-- Run inside TUE_29778_CHANCE_PHARM_DB as SYS or a suitably privileged account.
-- Fresh-setup script: do not rerun CREATE TABLESPACE statements where the
-- corresponding tablespace already exists.
-- Physical datafile names below reflect this environment; adjust paths for another PC.

ALTER SESSION SET CONTAINER = TUE_29778_CHANCE_PHARM_DB;

CREATE TABLESPACE PHARM_DATA
  DATAFILE 'C:\APP\CHANCE\ORADATA\XE\PROJ_DATA01.DBF'
  SIZE 100M
  AUTOEXTEND ON NEXT 10M MAXSIZE 1G;

CREATE TABLESPACE PHARM_IDX
  DATAFILE 'C:\APP\CHANCE\ORADATA\XE\PROJ_INDEX.DBF'
  SIZE 50M
  AUTOEXTEND ON NEXT 10M MAXSIZE 500M;

CREATE TEMPORARY TABLESPACE PHARM_TEMP
  TEMPFILE 'C:\APP\CHANCE\ORADATA\XE\PHARM_TEMP01.DBF'
  SIZE 50M
  AUTOEXTEND ON NEXT 10M MAXSIZE 500M;

ALTER USER CHANCE_ADMIN
  DEFAULT TABLESPACE PHARM_DATA
  TEMPORARY TABLESPACE PHARM_TEMP;

ALTER USER CHANCE_ADMIN QUOTA UNLIMITED ON PHARM_DATA;
ALTER USER CHANCE_ADMIN QUOTA UNLIMITED ON PHARM_IDX;

-- Verify project tablespaces and file settings.
SELECT tablespace_name, status
FROM dba_tablespaces
WHERE tablespace_name IN ('PHARM_DATA', 'PHARM_IDX', 'PHARM_TEMP')
ORDER BY tablespace_name;

SELECT tablespace_name, file_name, bytes, autoextensible, maxbytes, increment_by
FROM dba_data_files
WHERE tablespace_name IN ('PHARM_DATA', 'PHARM_IDX')
UNION ALL
SELECT tablespace_name, file_name, bytes, autoextensible, maxbytes, increment_by
FROM dba_temp_files
WHERE tablespace_name = 'PHARM_TEMP';
