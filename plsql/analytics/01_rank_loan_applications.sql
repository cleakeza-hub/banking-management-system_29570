
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Script: 01_rank_loan_applications.sql
-- Purpose: Rank loan applications by requested amount.

SELECT
    APPLICATION_ID,
    APPLICANT_ID,
    APP_DATE,
    REQUESTED_AMOUNT,
    RANK() OVER (
        ORDER BY REQUESTED_AMOUNT DESC
    ) AS AMOUNT_RANK
FROM LOAN_APPLICATION
ORDER BY AMOUNT_RANK, APPLICATION_ID;
