-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Phase VI: Audit Log Queries

-- 1. Display all audit records
SELECT
    AUDIT_ID,
    DB_USER,
    EVENT_TIMESTAMP,
    TABLE_NAME,
    OPERATION,
    RESULT,
    DETAILS
FROM AUDIT_LOG
ORDER BY AUDIT_ID;

-- 2. Count allowed and denied operations
SELECT
    RESULT,
    COUNT(*) AS TOTAL_ATTEMPTS
FROM AUDIT_LOG
GROUP BY RESULT
ORDER BY RESULT;

-- 3. Count operations by table
SELECT
    TABLE_NAME,
    OPERATION,
    RESULT,
    COUNT(*) AS TOTAL
FROM AUDIT_LOG
GROUP BY TABLE_NAME, OPERATION, RESULT
ORDER BY TABLE_NAME, OPERATION, RESULT;

-- 4. Display denied operations only
SELECT *
FROM AUDIT_LOG
WHERE RESULT = 'DENIED'
ORDER BY EVENT_TIMESTAMP DESC;