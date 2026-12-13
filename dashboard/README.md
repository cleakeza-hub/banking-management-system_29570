# Loan Management Dashboard

Responsive front-end interface for the Banking / Loan Management System coursework.

## Open
Open `index.html` in a modern browser. No build step is required.

## Included screens
- Overview dashboard and portfolio summary
- Loan application form
- Customer workspace
- Repayment workspace
- Smart loan monitoring alerts
- Reports and system information

## Oracle innovation reflected in the UI
- Alert table: `LOAN_MONITOR_ALERTS`
- Procedure: `PR_MONITOR_PENDING_LOANS`
- Scheduler job: `JOB_DAILY_LOAN_MONITOR`
- Daily schedule at 08:00
- Demonstration threshold: pending applications older than 30 days

## Integration limitation
This is a frontend prototype with sample values. It does not connect to Oracle Database and form submission does not insert database records. Live integration requires a secure backend/API. Do not expose database credentials in browser code.

Project: KEZA Christa Clea · Student ID 29570 · Group B
Database: Oracle 21c XE · PDB: `TUE_29570_KEZA_BANKING_DB`
