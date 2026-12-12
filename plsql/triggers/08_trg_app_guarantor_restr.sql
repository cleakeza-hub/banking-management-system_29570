
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Phase VI: APPLICATION_GUARANTOR restriction trigger

CREATE OR REPLACE EDITIONABLE TRIGGER "KEZA_ADMIN"."TRG_APP_GUARANTOR_RESTR"
BEFORE INSERT OR UPDATE OR DELETE ON APPLICATION_GUARANTOR
FOR EACH ROW
DECLARE
    V_OPERATION VARCHAR2(10);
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
            'APPLICATION_GUARANTOR',
            V_OPERATION,
            'DENIED',
            'DML blocked on a weekday or public holiday.'
        );

        RAISE_APPLICATION_ERROR(
            -20006,
            'DML on APPLICATION_GUARANTOR is not permitted on weekdays or public holidays.'
        );
    ELSE
        PR_LOG_AUDIT(
            'APPLICATION_GUARANTOR',
            V_OPERATION,
            'ALLOWED',
            'DML permitted on a non-holiday weekend.'
        );
    END IF;
END;
/
