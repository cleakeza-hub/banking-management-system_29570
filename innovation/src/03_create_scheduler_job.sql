-- Phase VII: Schedule daily loan monitoring at 08:00
-- KEZA Christa Clea | Student ID: 29570 | Group B
BEGIN
    DBMS_SCHEDULER.CREATE_JOB (
        job_name        => 'JOB_DAILY_LOAN_MONITOR',
        job_type        => 'STORED_PROCEDURE',
        job_action      => 'PR_MONITOR_PENDING_LOANS',
        start_date      => SYSTIMESTAMP,
        repeat_interval => 'FREQ=DAILY;BYHOUR=08;BYMINUTE=00;BYSECOND=00',
        enabled         => TRUE,
        comments        => 'Daily monitoring of pending loan applications older than 30 days.'
    );
END;
/
