
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Phase VI: LOAN_APPLICATION compound restriction trigger

CREATE OR REPLACE EDITIONABLE TRIGGER "KEZA_ADMIN"."TRG_LOAN_APP_COMPOUND"
FOR INSERT OR UPDATE OR DELETE ON LOAN_APPLICATION
COMPOUND TRIGGER

    V_OPERATION VARCHAR2(10);

    BEFORE STATEMENT IS
    BEGIN
        IF INSERTING THEN
            V_OPERATION := 'INSERT';
        ELSIF UPDATING THEN
            V_OPERATION := 'UPDATE';
        ELSE
            V_OPERATION := 'DELETE';
        END IF;

        IF FN_IS_RESTRICTED_DAY(SYSDATE) = 'Y' THEN
            PR_LOG_AUDIT(
                'LOAN_APPLICATION',
                V_OPERATION,
                'DENIED',
                'Statement blocked on a weekday or public holiday.'
            );

            RAISE_APPLICATION_ERROR(
                -20002,
                'DML on LOAN_APPLICATION is not permitted on weekdays or public holidays.'
            );
        END IF;
    END BEFORE STATEMENT;

    AFTER STATEMENT IS
    BEGIN
        PR_LOG_AUDIT(
            'LOAN_APPLICATION',
            V_OPERATION,
            'ALLOWED',
            'Statement completed on a non-holiday weekend.'
        );
    END AFTER STATEMENT;

END TRG_LOAN_APP_COMPOUND;
/
