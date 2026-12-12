
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Script: 03_running_total_loan_amounts.sql
-- Purpose: Calculate the running total of requested loan amounts.

SELECT
    APPLICATION_ID,
    APPLICANT_ID,
    APP_DATE,
    REQUESTED_AMOUNT,
    SUM(REQUESTED_AMOUNT) OVER (
        ORDER BY APP_DATE, APPLICATION_ID
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS RUNNING_TOTAL
FROM LOAN_APPLICATION
ORDER BY APP_DATE, APPLICATION_ID;
