-- Name: Uwamahoro Chance
-- Student ID: 29778
-- Group: TUE
-- Project: Pharmacy Management System

-- ARCHIVELOG is configured at the CDB level, not the PDB level.
-- A PDB shares the redo log infrastructure of its container database.
-- Changing archive log mode affects the entire CDB.
-- It cannot be enabled independently for one PDB.
-- ARCHIVELOG was already enabled on this local XE database, so no change was needed.

SELECT name, log_mode
FROM v$database;
