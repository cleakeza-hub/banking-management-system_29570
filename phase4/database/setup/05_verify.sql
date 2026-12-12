-- ============================================================
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: TUE
-- Project Name: Banking Database
-- Task: 6 - Final Verification
-- ============================================================

SET LINESIZE 180
SET PAGESIZE 100

ALTER SESSION SET CONTAINER = CDB$ROOT;

SELECT name, open_mode
FROM v$pdbs
WHERE name = 'TUE_29570_KEZA_BANKING_DB';

SELECT log_mode
FROM v$database;

ALTER SESSION SET CONTAINER = TUE_29570_KEZA_BANKING_DB;

SELECT username, account_status,
       default_tablespace, temporary_tablespace
FROM dba_users
WHERE username = 'KEZA_ADMIN';

SELECT grantee, granted_role
FROM dba_role_privs
WHERE grantee = 'KEZA_ADMIN';

SELECT username, tablespace_name, max_bytes
FROM dba_ts_quotas
WHERE username = 'KEZA_ADMIN';

SELECT tablespace_name, file_name,
       ROUND(bytes/1024/1024,2) AS size_mb,
       autoextensible,
       ROUND(increment_by * 8 / 1024,2) AS next_mb,
       ROUND(maxbytes/1024/1024,2) AS max_size_mb
FROM dba_data_files
WHERE tablespace_name IN ('BANKING_DATA', 'BANKING_IDX');

SELECT tablespace_name, file_name,
       ROUND(bytes/1024/1024,2) AS size_mb,
       autoextensible,
       ROUND(increment_by * 8 / 1024,2) AS next_mb,
       ROUND(maxbytes/1024/1024,2) AS max_size_mb
FROM dba_temp_files
WHERE tablespace_name = 'BANKING_TEMP';

SELECT tablespace_name, status, contents
FROM dba_tablespaces
WHERE tablespace_name IN
('BANKING_DATA', 'BANKING_IDX', 'BANKING_TEMP');
