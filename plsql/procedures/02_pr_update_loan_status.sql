
-- Student Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- File: 02_pr_update_loan_status.sql
-- Purpose: Update the status of an existing loan application.

CREATE OR REPLACE PROCEDURE PR_UPDATE_LOAN_STATUS (
    P_APPLICATION_ID   IN LOAN_APPLICATION.APPLICATION_ID%TYPE,
    P_NEW_STATUS_NAME IN OUT APPLICATION_STATUS.STATUS_NAME%TYPE
)
IS
    V_STATUS_ID APPLICATION_STATUS.STATUS_ID%TYPE;
    V_STATUS_NAME APPLICATION_STATUS.STATUS_NAME%TYPE;
    V_APP_COUNT NUMBER;

    E_APPLICATION_NOT_FOUND EXCEPTION;
    E_INVALID_STATUS EXCEPTION;

BEGIN
    -- Check whether the application exists.
    SELECT COUNT(*)
    INTO V_APP_COUNT
    FROM LOAN_APPLICATION
    WHERE APPLICATION_ID = P_APPLICATION_ID;

    IF V_APP_COUNT = 0 THEN
        RAISE E_APPLICATION_NOT_FOUND;
    END IF;

    -- Find the requested status without depending on letter case.
    BEGIN
        SELECT STATUS_ID, STATUS_NAME
        INTO V_STATUS_ID, V_STATUS_NAME
        FROM APPLICATION_STATUS
        WHERE UPPER(TRIM(STATUS_NAME)) =
              UPPER(TRIM(P_NEW_STATUS_NAME));

    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE E_INVALID_STATUS;

        WHEN TOO_MANY_ROWS THEN
            RAISE_APPLICATION_ERROR(
                -20012,
                'More than one matching application status was found.'
            );
    END;

    -- Update the application.
    UPDATE LOAN_APPLICATION
    SET STATUS_ID = V_STATUS_ID
    WHERE APPLICATION_ID = P_APPLICATION_ID;

    IF SQL%ROWCOUNT = 0 THEN
        RAISE E_APPLICATION_NOT_FOUND;
    END IF;

    -- Return the official status spelling to the caller.
    P_NEW_STATUS_NAME := V_STATUS_NAME;

EXCEPTION
    WHEN E_APPLICATION_NOT_FOUND THEN
        RAISE_APPLICATION_ERROR(
            -20010,
            'The loan application does not exist.'
        );

    WHEN E_INVALID_STATUS THEN
        RAISE_APPLICATION_ERROR(
            -20011,
            'Invalid status. Please select an existing application status.'
        );

    WHEN OTHERS THEN
        RAISE;
END;
/
