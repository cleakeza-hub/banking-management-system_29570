-- ============================================================
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: TUE
-- Project Name: Banking Database
-- Task: 2 - Create/Configure the PDB Admin User
-- ============================================================

ALTER SESSION SET CONTAINER = tue_29570_keza_banking_db;

GRANT DBA TO keza_admin;

SELECT username,
       account_status,
       default_tablespace,
       temporary_tablespace
FROM dba_users
WHERE username = 'KEZA_ADMIN';

SELECT grantee, granted_role
FROM dba_role_privs
WHERE grantee = 'KEZA_ADMIN';
