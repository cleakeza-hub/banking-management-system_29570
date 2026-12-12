
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- File: 03_fn_validate_loan_term.sql
-- Purpose: Validate a requested loan term against product limits.

CREATE OR REPLACE FUNCTION FN_VALIDATE_LOAN_TERM (
    P_PRODUCT_ID IN LOAN_PRODUCT.PRODUCT_ID%TYPE,
    P_TERM_MONTHS IN LOAN_APPLICATION.TERM_MONTHS%TYPE
)
RETURN NUMBER
IS
    V_MAX_TERM LOAN_PRODUCT.MAX_TERM_MONTHS%TYPE;

BEGIN
    IF P_TERM_MONTHS IS NULL OR P_TERM_MONTHS <= 0 THEN
        RETURN 0;
    END IF;

    SELECT MAX_TERM_MONTHS
    INTO V_MAX_TERM
    FROM LOAN_PRODUCT
    WHERE PRODUCT_ID = P_PRODUCT_ID;

    IF P_TERM_MONTHS <= V_MAX_TERM THEN
        RETURN 1;
    ELSE
        RETURN 0;
    END IF;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20046,
            'The selected loan product does not exist.');

    WHEN TOO_MANY_ROWS THEN
        RAISE_APPLICATION_ERROR(-20047,
            'Multiple matching loan products were found.');

    WHEN OTHERS THEN
        RAISE;
END;
/
