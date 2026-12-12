
-- Name: KEZA Christa Clea
-- Student ID: 29570
-- Group: B
-- Project: Loan Management System
-- Phase VI: GUARANTOR restriction trigger

CREATE OR REPLACE EDITIONABLE TRIGGER "KEZA_ADMIN"."TRG_GUARANTOR_RESTRICTION"
BEFORE INSERT OR UPDATE OR DELETE ON GUARANTOR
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
            'GUARANTOR',
            V_OPERATION,
            'DENIED',
            'DML blocked on a weekday or public holiday.'
        );

        RAISE_APPLICATION_ERROR(
            -20004,
            'DML on GUARANTOR is not permitted on weekdays or public holidays.'
        );
    ELSE
        PR_LOG_AUDIT(
            'GUARANTOR',
            V_OPERATION,
            'ALLOWED',
            'DML permitted on a non-holiday weekend.'
        );
    END IF;
END;
/
