-- ============================================================
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: TUE
-- Project Name: Banking Database
-- Task: 4 - Check Archive Logging
-- ============================================================

-- ARCHIVELOG is a CDB-level setting and cannot be enabled for only one PDB.
-- A PDB does not have an independent archive log mode.
-- Enabling ARCHIVELOG requires SYSDBA privileges and restarting the CDB.
-- Do not change ARCHIVELOG mode on the shared lab server.

ALTER SESSION SET CONTAINER = CDB$ROOT;

SELECT log_mode
FROM v$database;

-- On a private local installation only, ARCHIVELOG may be enabled
-- with SYSDBA privileges and the required database restart steps.
-- Do NOT execute those steps on the shared lab server.
