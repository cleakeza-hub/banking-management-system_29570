
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- File: 04_fn_applicant_loan_count.sql
-- Purpose: Count loan applications submitted by an applicant.

CREATE OR REPLACE FUNCTION FN_APPLICANT_LOAN_COUNT (
    P_APPLICANT_ID IN APPLICANT.APPLICANT_ID%TYPE
)
RETURN NUMBER
IS
    V_APPLICANT_COUNT NUMBER;
    V_LOAN_COUNT NUMBER;

BEGIN
    SELECT COUNT(*)
    INTO V_APPLICANT_COUNT
    FROM APPLICANT
    WHERE APPLICANT_ID = P_APPLICANT_ID;

    IF V_APPLICANT_COUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20048,
            'The selected applicant does not exist.');
    END IF;

    SELECT COUNT(*)
    INTO V_LOAN_COUNT
    FROM LOAN_APPLICATION
    WHERE APPLICANT_ID = P_APPLICANT_ID;

    RETURN V_LOAN_COUNT;

EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END;
/
