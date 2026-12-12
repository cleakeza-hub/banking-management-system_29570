
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Script: 02_compare_previous_application.sql
-- Purpose: Compare each application with the applicant's previous application.

SELECT
    APPLICATION_ID,
    APPLICANT_ID,
    APP_DATE,
    REQUESTED_AMOUNT,
    LAG(REQUESTED_AMOUNT) OVER (
        PARTITION BY APPLICANT_ID
        ORDER BY APP_DATE, APPLICATION_ID
    ) AS PREVIOUS_REQUESTED_AMOUNT,
    REQUESTED_AMOUNT - LAG(REQUESTED_AMOUNT) OVER (
        PARTITION BY APPLICANT_ID
        ORDER BY APP_DATE, APPLICATION_ID
    ) AS AMOUNT_DIFFERENCE
FROM LOAN_APPLICATION
ORDER BY APPLICANT_ID, APP_DATE, APPLICATION_ID;
