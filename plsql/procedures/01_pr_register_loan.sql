
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- File: 01_pr_register_loan.sql
-- Purpose: Register a new loan application.

CREATE OR REPLACE PROCEDURE PR_REGISTER_LOAN (
    P_APPLICANT_ID     IN  APPLICANT.APPLICANT_ID%TYPE,
    P_PRODUCT_ID       IN  LOAN_PRODUCT.PRODUCT_ID%TYPE,
    P_PURPOSE_ID       IN  LOAN_PURPOSE.PURPOSE_ID%TYPE,
    P_BRANCH_ID        IN  BRANCH.BRANCH_ID%TYPE,
    P_REQUESTED_AMOUNT IN  LOAN_APPLICATION.REQUESTED_AMOUNT%TYPE,
    P_TERM_MONTHS      IN  LOAN_APPLICATION.TERM_MONTHS%TYPE,
    P_DECLARED_INCOME  IN  LOAN_APPLICATION.DECLARED_INCOME%TYPE,
    P_EXISTING_DEBT    IN  LOAN_APPLICATION.EXISTING_DEBT%TYPE,
    P_CHANNEL          IN  LOAN_APPLICATION.CHANNEL%TYPE,
    P_CREDIT_SCORE     IN  LOAN_APPLICATION.CREDIT_SCORE%TYPE,
    P_APPLICATION_ID   OUT LOAN_APPLICATION.APPLICATION_ID%TYPE
)
IS
    V_BASE_RATE       LOAN_PRODUCT.BASE_RATE_PCT%TYPE;
    V_MAX_TERM        LOAN_PRODUCT.MAX_TERM_MONTHS%TYPE;
    V_PENDING_STATUS  APPLICATION_STATUS.STATUS_ID%TYPE;
    V_COUNT           NUMBER;

    E_INVALID_AMOUNT  EXCEPTION;
    E_INVALID_TERM    EXCEPTION;
    E_INVALID_INCOME  EXCEPTION;
    E_TERM_EXCEEDED   EXCEPTION;

BEGIN
    -- Validate requested amount.
    IF P_REQUESTED_AMOUNT <= 0 THEN
        RAISE E_INVALID_AMOUNT;
    END IF;

    -- Validate loan term.
    IF P_TERM_MONTHS <= 0 THEN
        RAISE E_INVALID_TERM;
    END IF;

    -- Validate income and existing debt.
    IF P_DECLARED_INCOME < 0 OR P_EXISTING_DEBT < 0 THEN
        RAISE E_INVALID_INCOME;
    END IF;

    -- Check that the applicant exists.
    SELECT COUNT(*)
    INTO V_COUNT
    FROM APPLICANT
    WHERE APPLICANT_ID = P_APPLICANT_ID;

    IF V_COUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20001, 'Applicant does not exist.');
    END IF;

    -- Retrieve product interest rate and maximum term.
    SELECT BASE_RATE_PCT, MAX_TERM_MONTHS
    INTO V_BASE_RATE, V_MAX_TERM
    FROM LOAN_PRODUCT
    WHERE PRODUCT_ID = P_PRODUCT_ID;

    -- Check product term limit.
    IF P_TERM_MONTHS > V_MAX_TERM THEN
        RAISE E_TERM_EXCEEDED;
    END IF;

    -- Check that the loan purpose exists.
    SELECT COUNT(*)
    INTO V_COUNT
    FROM LOAN_PURPOSE
    WHERE PURPOSE_ID = P_PURPOSE_ID;

    IF V_COUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20002, 'Loan purpose does not exist.');
    END IF;

    -- Check that the branch exists.
    SELECT COUNT(*)
    INTO V_COUNT
    FROM BRANCH
    WHERE BRANCH_ID = P_BRANCH_ID;

    IF V_COUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20003, 'Branch does not exist.');
    END IF;

    -- Retrieve Pending status ID.
    SELECT STATUS_ID
    INTO V_PENDING_STATUS
    FROM APPLICATION_STATUS
    WHERE STATUS_NAME = 'Pending';

    -- Insert the application.
    -- APPLICATION_ID is generated automatically by Oracle.
    INSERT INTO LOAN_APPLICATION (
        APP_DATE,
        REQUESTED_AMOUNT,
        TERM_MONTHS,
        CHANNEL,
        DECLARED_INCOME,
        EXISTING_DEBT,
        CREDIT_SCORE,
        APPLICANT_ID,
        PRODUCT_ID,
        PURPOSE_ID,
        STATUS_ID,
        BRANCH_ID,
        INTEREST_RATE_PCT
    )
    VALUES (
        SYSDATE,
        P_REQUESTED_AMOUNT,
        P_TERM_MONTHS,
        P_CHANNEL,
        P_DECLARED_INCOME,
        P_EXISTING_DEBT,
        P_CREDIT_SCORE,
        P_APPLICANT_ID,
        P_PRODUCT_ID,
        P_PURPOSE_ID,
        V_PENDING_STATUS,
        P_BRANCH_ID,
        V_BASE_RATE
    )
    RETURNING APPLICATION_ID INTO P_APPLICATION_ID;

EXCEPTION
    WHEN E_INVALID_AMOUNT THEN
        RAISE_APPLICATION_ERROR(-20004,
            'Requested loan amount must be greater than zero.');

    WHEN E_INVALID_TERM THEN
        RAISE_APPLICATION_ERROR(-20005,
            'Loan term must be greater than zero.');

    WHEN E_INVALID_INCOME THEN
        RAISE_APPLICATION_ERROR(-20006,
            'Income and existing debt cannot be negative.');

    WHEN E_TERM_EXCEEDED THEN
        RAISE_APPLICATION_ERROR(-20007,
            'Requested term exceeds the maximum allowed for this product.');

    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20008,
            'The selected loan product or Pending status was not found.');

    WHEN TOO_MANY_ROWS THEN
        RAISE_APPLICATION_ERROR(-20009,
            'A reference lookup returned more than one record.');

    WHEN OTHERS THEN
        RAISE;
END;
/
