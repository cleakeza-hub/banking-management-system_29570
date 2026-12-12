
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Script: 04_latest_applications_per_applicant.sql
-- Purpose: Identify each applicant's most recent loan application.

SELECT
    APPLICATION_ID,
    APPLICANT_ID,
    APP_DATE,
    REQUESTED_AMOUNT,
    APPLICATION_RANK
FROM (
    SELECT
        APPLICATION_ID,
        APPLICANT_ID,
        APP_DATE,
        REQUESTED_AMOUNT,
        ROW_NUMBER() OVER (
            PARTITION BY APPLICANT_ID
            ORDER BY APP_DATE DESC, APPLICATION_ID DESC
        ) AS APPLICATION_RANK
    FROM LOAN_APPLICATION
)
WHERE APPLICATION_RANK = 1
ORDER BY APPLICANT_ID;
