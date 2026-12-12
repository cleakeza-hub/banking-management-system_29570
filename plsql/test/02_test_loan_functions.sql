
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Script: 02_test_loan_functions.sql
-- Purpose: Test the four loan management functions.

-- Test 1: Validate loan term
SELECT FN_VALIDATE_LOAN_TERM(12) AS VALID_TERM_RESULT
FROM DUAL;

-- Test 2: Calculate monthly repayment
SELECT FN_MONTHLY_REPAYMENT(1000000, 12, 12)
       AS MONTHLY_REPAYMENT
FROM DUAL;

-- Test 3: Calculate total loan interest
SELECT FN_TOTAL_LOAN_INTEREST(1000000, 12, 12)
       AS TOTAL_INTEREST
FROM DUAL;

-- Test 4: Count applications for an applicant
SELECT FN_APPLICANT_LOAN_COUNT(1)
       AS APPLICATION_COUNT
FROM DUAL;
