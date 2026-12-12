-- ============================================================
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: TUE
-- Project Name: Banking Database
-- Task: 3 - Configure Tablespaces
-- ============================================================

ALTER SESSION SET CONTAINER = tue_29570_keza_banking_db;

CREATE TABLESPACE banking_data
DATAFILE 'C:\APP\KEZA\PRODUCT\21C\ORADATA\XE\tue_29570_keza_banking_db\banking_data01.dbf'
SIZE 100M
AUTOEXTEND ON NEXT 10M
MAXSIZE 1G;

CREATE TABLESPACE banking_idx
DATAFILE 'C:\APP\KEZA\PRODUCT\21C\ORADATA\XE\tue_29570_keza_banking_db\banking_idx01.dbf'
SIZE 50M
AUTOEXTEND ON NEXT 10M
MAXSIZE 500M;

CREATE TEMPORARY TABLESPACE banking_temp
TEMPFILE 'C:\APP\KEZA\PRODUCT\21C\ORADATA\XE\tue_29570_keza_banking_db\banking_temp01.dbf'
SIZE 50M
AUTOEXTEND ON NEXT 10M
MAXSIZE 500M;

ALTER USER keza_admin
DEFAULT TABLESPACE banking_data
TEMPORARY TABLESPACE banking_temp;

ALTER USER keza_admin QUOTA UNLIMITED ON banking_data;
ALTER USER keza_admin QUOTA UNLIMITED ON banking_idx;

SELECT username, default_tablespace, temporary_tablespace
FROM dba_users
WHERE username = 'KEZA_ADMIN';

SELECT username, tablespace_name, max_bytes
FROM dba_ts_quotas
WHERE username = 'KEZA_ADMIN';

SELECT tablespace_name, file_name,
       bytes/1024/1024 AS size_mb,
       autoextensible, increment_by,
       maxbytes/1024/1024 AS max_size_mb
FROM dba_data_files
WHERE tablespace_name IN ('BANKING_DATA', 'BANKING_IDX');

SELECT tablespace_name, file_name,
       bytes/1024/1024 AS size_mb,
       autoextensible, increment_by,
       maxbytes/1024/1024 AS max_size_mb
FROM dba_temp_files
WHERE tablespace_name = 'BANKING_TEMP';
