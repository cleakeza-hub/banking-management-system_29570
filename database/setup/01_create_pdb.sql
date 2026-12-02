-- ============================================================
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: TUE
-- Project Name: Banking Database
-- Task: 1 - Create the Pluggable Database
-- ============================================================

-- Run this script from CDB$ROOT as SYSDBA.
SHOW CON_NAME;

CREATE PLUGGABLE DATABASE tue_29570_keza_banking_db
    ADMIN USER keza_admin IDENTIFIED BY keza
    FILE_NAME_CONVERT = (
        'C:\APP\KEZA\PRODUCT\21C\ORADATA\XE\PDBSEED\',
        'C:\APP\KEZA\PRODUCT\21C\ORADATA\XE\tue_29570_keza_banking_db\'
    );

ALTER PLUGGABLE DATABASE tue_29570_keza_banking_db OPEN;

ALTER PLUGGABLE DATABASE tue_29570_keza_banking_db SAVE STATE;

SELECT name, open_mode
FROM v$pdbs
WHERE name = 'TUE_29570_KEZA_BANKING_DB';
