<<<<<<< HEAD
BANKING MANAGEMENT SYSTEM
Group B – Oracle Database Project

Project: Banking Management System  
Focus: Personal Loan Application and Management  
Database Platform: Oracle Database  
Pluggable Database (PDB): `TUE_29570_KEZA_BANKING_DB`  
Group:Group B  

---

## 1. Project Overview

The Banking Management System is an Oracle Database project developed to support the management of personal loan applications within a banking environment.
=======
\# Loan Management System — Banking Database Project



\## 1. Project identity



\- \*\*Project:\*\* Loan Management System

\- \*\*Student:\*\* KEZA Christa Clea

\- \*\*Student ID:\*\* 29570

\- \*\*Group:\*\* B

\- \*\*Database:\*\* Oracle Database 21c XE

\- \*\*PDB:\*\* `TUE\_29570\_KEZA\_BANKING\_DB`

\- \*\*Schema:\*\* `KEZA\_ADMIN`



\## 2. Problem statement



Many banks face challenges managing customer records, accounts, deposits, withdrawals, loans and transactions manually. Manual processes can cause delays, errors, duplicated information and inefficient service.



\## 3. Proposed solution



This project develops a database-driven banking and loan management system that securely manages customer information, loan applications and related banking operations. It aims to improve accuracy, efficiency, consistency and accountability through relational database design, SQL, PL/SQL, security controls and automated monitoring.



\### Main objective



To design and implement a secure Oracle database system that supports the management and monitoring of banking and loan operations.



\### Specific objectives



\- Design a structured relational database and reduce data redundancy through normalization.

\- Store and manage loan applications and related records.

\- Use SQL and PL/SQL procedures, functions and packages to support business operations.

\- Apply database rules, triggers, access controls and audit logging.

\- Analyse loan data using SQL queries and analytical functions.

\- Automate monitoring of pending loan applications using Oracle Scheduler.



\## 4. Data source



The project uses the dataset documented in:



\- Dataset card: `data/dataset\_card.md`

\- Raw data location: `data/raw/`

\- Dataset source/link: \*\*\[Insert the actual dataset source link]\*\*

\- Licence: \*\*\[Copy the licence from the dataset card]\*\*

\- Dataset size: \*\*\[Copy the record count and file size from the dataset card]\*\*



The raw source files should be preserved unchanged. Data cleaning and transformation are documented in the project's data-loading scripts and dataset documentation.



\## 5. Business process modelling — Phase I



The project models the personal loan approval process.



A customer submits a loan application. The loan officer checks the application, and a credit analyst assesses the applicant using credit information. Depending on the requested amount and approval authority, the loan officer or branch manager approves or rejects the application. Approved loans proceed to contracting, signing, disbursement and archiving.



A clear process helps the bank make consistent decisions, reduce lending risks and maintain an audit trail.



\- \*\*Modelling tool:\*\* Lucidchart

\- \*\*Published business-process diagram:\*\*  

&#x20; https://lucid.app/lucidchart/1d1ab8d4-ff13-4bd3-b36d-f9683081d190/edit?viewport\_loc=356%2C1013%2C2105%2C1007%2C0\_0\&invitationId=inv\_3af8b073-4284-4395-b07b-a2375186f2fc



\## 6. Database design — Phase II



The database design follows relational modelling and normalization principles, with the aim of reducing redundancy and improving data integrity.



\- ERD image: `docs/design/erd.png` \*\*\[Confirm that this file exists]\*\*

\- Normalization documentation: `docs/design/normalization.md`

\- Data dictionary: `docs/design/data\_dictionary.md`

\- Main loan application table: `LOAN\_APPLICATION`

\- Other related tables include applicant, officer, guarantor, collateral, loan product, loan purpose and application status tables.



\## 7. Database environment — Phase III



The project runs on Oracle Database 21c XE using the following pluggable database:



`TUE\_29570\_KEZA\_BANKING\_DB`



The database setup scripts are stored in `database/setup/`. Run the scripts in their numbered order, from `01\_create\_pdb.sql` through `05\_verify.sql`, using an account with the required Oracle administrative privileges. Connect to the correct container before executing schema-level scripts.



\## 8. Data cleaning and loading — Phase IV



The project includes staging tables for loan application data, including:



\- `STG\_LOAN\_APPLICATION`

\- `STG\_LOAN\_APPLICATION\_RAW`



The raw data is staged before being transformed and loaded into the final relational tables. Refer to the Phase IV scripts and dataset card for the actual cleaning, validation and loading steps.



\## 9. SQL and PL/SQL business logic — Phase V



The project uses SQL and PL/SQL to support banking and loan management operations.



The PL/SQL source code is organised under `plsql/`, including procedures, functions, packages, analytics and triggers where implemented.



The database also uses SQL queries for reporting and analysis of loan application information.



\## 10. Triggers, security and auditing — Phase VI



Phase VI introduces a restriction that prevents employees from inserting, updating or deleting records on weekdays and public holidays on the protected operational tables.



Implemented components include:



\- `HOLIDAYS`: stores public holiday dates.

\- `AUDIT\_LOG`: records the database user, timestamp, table, operation, result and details.

\- `FN\_IS\_RESTRICTED\_DAY`: checks whether a date is a weekday or a recorded public holiday.

\- `PR\_LOG\_AUDIT`: records allowed and denied operations using an autonomous transaction.

\- Five simple row triggers and one compound trigger protect six operational tables.

\- `LOAN\_EMPLOYEE\_ROLE`: provides role-based access to selected loan data and operations.

\- Bind variables are used in SQL queries to treat user input as data rather than executable SQL.



The triggers were verified as enabled, and the database contained no invalid objects during final verification.



The holiday table must be maintained with the relevant holiday dates. A real weekday DML trigger test was not completed during the recorded tests; this should be acknowledged during the demonstration.



The SQL injection demonstration used a bind variable. It demonstrates the safer approach but is not a complete penetration test.



The detailed report is available at `docs/phase6\_report.pdf`.



\## 11. Innovation — Phase VII



\### Smart Loan Monitoring using Oracle Scheduler



The innovation is a database-native scheduled monitoring feature connected to the project's own Oracle PDB.



It identifies pending loan applications that have remained pending for more than 30 days and records alerts for staff review.



\*\*Components implemented:\*\*



\- Alert table: `LOAN\_MONITOR\_ALERTS`

\- Monitoring procedure: `PR\_MONITOR\_PENDING\_LOANS`

\- Scheduled job: `JOB\_DAILY\_LOAN\_MONITOR`

\- Scheduler frequency: Daily at 08:00 database time.



The monitoring procedure was executed successfully and generated 21 alerts from the project's real loan application records. The Scheduler job was enabled, manually executed and recorded with status `SUCCEEDED`.



The 30-day threshold is a demonstration rule and can be adjusted to the bank's approved service policy.



Documentation and screenshots are stored in `innovation/`.



\## 12. Data pipeline — Phase VII



The project's data pipeline follows these stages:



1\. \*\*Data source:\*\* raw loan data and its dataset documentation.

2\. \*\*Quality checks and design:\*\* data-quality assessment, normalization, ERD and data dictionary.

3\. \*\*Database:\*\* Oracle 21c XE PDB, schema and tablespaces.

4\. \*\*Cleaning and loading:\*\* staging, validation, transformation and loading into relational tables.

5\. \*\*Business logic:\*\* SQL and PL/SQL procedures, functions, packages and analytical queries.

6\. \*\*Rules and security:\*\* triggers, access controls and audit logging.

7\. \*\*Innovation:\*\* Oracle Scheduler executes the pending-loan monitoring procedure.

8\. \*\*Final results:\*\* loan records, analytical query results and alerts for pending applications.



The diagram will be available at `docs/pipeline/data\_pipeline.png`.



\## 13. Challenges encountered



The project involved configuring Oracle Database and the correct pluggable database, creating tablespaces and users, resolving SQL and PL/SQL errors, testing triggers and ensuring that denied operations were recorded in the audit log.



Other challenges included organizing the project scripts, working with staging data, configuring SQL Trace and TKPROF, and setting up Oracle Scheduler.



These challenges were addressed through incremental testing, database metadata checks, SQL\*Plus verification and correction of scripts.



\## 14. Future improvements



\- Build a user interface for bank employees to view and manage loan applications.

\- Add email or application notifications for newly generated alerts.

\- Integrate a secure API for approved external access.

\- Improve holiday management through a maintained calendar.

\- Add more advanced loan-risk analysis and reporting.

\- Test access control using a separate restricted employee account.

\- Expand automated testing and monitoring.



\## 15. How to run the project



1\. Install and configure Oracle Database 21c XE.

2\. Run the numbered scripts in `database/setup/` in order, using the required administrative account.

3\. Connect to `TUE\_29570\_KEZA\_BANKING\_DB`.

4\. Run the Phase II schema and database design scripts.

5\. Run the Phase IV data-cleaning and loading scripts.

6\. Run the Phase V PL/SQL procedures, functions, packages and analytics scripts in their documented order.

7\. Run the Phase VI function, audit procedure and trigger scripts.

8\. Run the Phase VI test scripts and audit queries.

9\. Run the Phase VII innovation setup scripts in `innovation/`.

10\. Execute `PR\_MONITOR\_PENDING\_LOANS` and verify the generated alerts.

11\. Verify the Scheduler job and its execution history.



Check the individual script headers and phase documentation for the exact execution order and required privileges. Never commit database passwords or other connection secrets.



\## 16. Repository structure



The repository contains the work for the different project phases, including:



\- `data/` — raw data and dataset documentation.

\- `database/setup/` — Oracle database setup scripts.

\- `plsql/` — procedures, functions, packages, analytics and triggers.

\- `queries/` — audit and reporting queries.

\- `tests/` — test scripts and evidence.

\- `trace/` — TKPROF output.

\- `docs/` — project reports, design documents, pipeline and presentation.

\- `innovation/` — smart loan monitoring implementation and documentation.

\- `screenshots/` — database and project evidence.



\## 17. References



\- Oracle. (n.d.). \*Oracle Database documentation\*. https://docs.oracle.com/en/database/

\- Lucid Software. (n.d.). \*Lucidchart\*. https://www.lucidchart.com/

\- Investopedia. (n.d.). \*Personal loan: Definition, types, and how to apply\*. https://www.investopedia.com/personal-loan-5076027

\- \*\*\[Add the actual dataset citation and licence details in APA format.]\*\*


>>>>>>> 84fcf44 (phase 7)

The project models the loan application process, organizes banking data, implements database operations and business rules, and provides mechanisms for monitoring, security, auditing, and reporting.

The system follows a phased development approach, with each phase contributing to the design, implementation, testing, and documentation of the database solution.

## 2. Project Objectives

The main objectives are to:

- Model the personal loan application and approval business process.
- Design and organize a relational database.
- Apply database normalization and maintain data integrity.
- Implement SQL queries and PL/SQL program units.
- Automate important banking operations.
- Apply database restrictions, security controls, and auditing.
- Generate useful reports for loan management.
- Introduce an automated loan-monitoring innovation.

## 3. Business Process

The system focuses on the personal loan approval process.

The process begins when a customer submits a loan application. The application is reviewed by the responsible loan officer, assessed by the relevant credit personnel, and approved or rejected according to the bank's procedures.

Approved applications proceed through loan contracting and disbursement. Application information is retained to support reporting and accountability.

The business process model is documented in the Phase I materials.

## 4. Project Development Phases

### Phase I – Business Process Modeling

This phase documents the personal loan approval process and explains the activities involved in processing a loan application.

The repository includes the Phase I business process documentation.

### Phase II – Dataset, Normalization, ERD and Data Dictionary

This phase focuses on preparing and organizing the loan application data.

The work includes:

- Dataset preparation.
- Database normalization.
- Entity Relationship Diagram (ERD).
- Data dictionary.

The related materials are stored in `loan-application-phase2/`.

### Phase III – Database Design and Implementation

The repository contains a dedicated `phase3/` directory for Phase III deliverables.

Refer to the files in that directory for the submitted phase documentation and implementation evidence.

### Phase IV – Database Development

The repository contains a dedicated `phase4/` directory for Phase IV deliverables.

Refer to the files in that directory for the submitted phase documentation and implementation evidence.

### Phase V – Documentation

The Phase V deliverables should be consulted in the relevant project files and documentation. The current repository root does not show a dedicated `phase5/` folder, so its exact file location should be confirmed.

### Phase VI – Advanced Database Implementation

The repository includes SQL and PL/SQL implementation materials, queries, tests, screenshots, and trace files.

These materials support the database implementation and verification work, including database restrictions and related evidence.

Important directories include:

- `plsql/`
- `queries/`
- `screenshots/`
- `tests/`
- `trace/`

 Phase VII – Documentation, Innovation and Final Presentation

Phase VII brings the project together through final documentation, innovation, and presentation.

The main innovation is the **Loan Monitoring and Alert System**, which identifies loan applications that remain pending for an extended period and generates alerts for staff review.

The innovation uses:

- Procedure: `PR_MONITOR_PENDING_LOANS`
- Alert table: `LOAN_MONITOR_ALERTS`
- Scheduler job: `JOB_DAILY_LOAN_MONITOR`

The scheduler is configured to run daily at 08:00.

The latest recorded execution was successful, with zero recorded failures. The monitoring procedure identifies pending applications older than 30 days and avoids inserting duplicate alerts for the same application.

Recorded verification results include:

- 21 eligible pending applications.
- 21 generated alert records.
- 29 valid loan-related database objects.

The matching application and alert counts are a useful verification result; individual application-to-alert matching should also be checked during final testing.

 5. Database Environment

The project is implemented using Oracle Database.

**Project PDB:**

`TUE_29570_KEZA_BANKING_DB`

The database contains loan-related tables, views, indexes, procedures, functions, packages, triggers, and scheduled jobs.

6. Loan Management and Reporting

The loan management implementation includes database objects for registering applications, assigning loan officers, updating loan status, validating loan terms, and generating loan-related information.

Examples of implemented objects include:

**Procedures**
- `PR_REGISTER_LOAN`
- `PR_ASSIGN_LOAN_OFFICER`
- `PR_UPDATE_LOAN_STATUS`
- `PR_MONITOR_PENDING_LOANS`

**Functions**
- `FN_APPLICANT_LOAN_COUNT`
- `FN_TOTAL_LOAN_INTEREST`
- `FN_VALIDATE_LOAN_TERM`

**Package**
- `PKG_LOAN_MANAGEMENT`

**Views**
- `VW_LOAN_APPLICATION_REPORT`
- `VW_LOAN_STATUS_SUMMARY`

These objects support loan processing and reporting.

 7. Innovation: Loan Monitoring and Alert System

The innovation addresses the problem of loan applications remaining pending without timely staff attention.

The procedure `PR_MONITOR_PENDING_LOANS` checks applications with pending status that have been waiting for more than 30 days. Eligible applications are recorded in `LOAN_MONITOR_ALERTS` so staff can identify cases requiring review.

The scheduler job `JOB_DAILY_LOAN_MONITOR` is configured to execute the procedure daily at 08:00.

This provides an automated monitoring mechanism and reduces the need for staff to identify overdue applications manually.

8. Security, Restrictions and Auditing

Database restrictions and security controls are important to protect banking information and enforce business rules.

The project repository includes restriction-trigger evidence and supporting implementation materials.

The final demonstration should show the implemented controls, including:

- A restricted database operation being blocked.
- The corresponding denied attempt being recorded in an audit log.
- An unauthorized user being prevented from accessing protected resources.
- Protection against SQL injection through safe query implementation, such as bind variables.

Only controls that have been implemented and successfully tested should be presented as completed.

 9. Data Pipeline

The project's data pipeline can be presented using the following stages:

1. **Data Source:** Loan application data.
2. **Quality Check and Design:** Data validation, normalization, ERD, and data dictionary.
3. **Database:** Oracle Database and the project PDB.
4. **Cleaning and Loading:** Preparing and loading data into database tables.
5. **Business Logic:** SQL, PL/SQL procedures, functions, and packages.
6. **Rules, Security and Auditing:** Triggers, restrictions, access controls, and audit records.
7. **Innovation:** Automated loan monitoring and alert generation.
8. **Final Results:** Loan reports, status summaries, and monitoring alerts.

 10. Repository Structure

The current repository is organized as follows:

```text
banking-management-system_29570/
│
├── docs/
│
├── loan-application-phase2/
│
├── phase 1/
│   └── docs/
│       └── business process/
│
├── phase3/
│
├── phase4/
│
├── plsql/
│
├── queries/
│
├── screenshots/
│
├── tests/
│
├── trace/
│
├── 06_ALL_RESTRICTION_TRIGGERS.png
│
└── README.md
```

The repository may be expanded with additional documentation and presentation folders as the final submission is organized. Existing project files should be preserved.

 11. How to Access the Project

1. Clone or download the repository.
2. Open Oracle SQL Developer or another compatible Oracle SQL client.
3. Connect to the project PDB: `TUE_29570_KEZA_BANKING_DB`.
4. Review the SQL and PL/SQL scripts in the relevant folders.
5. Execute scripts in the documented order and under the appropriate database user.
6. Review the screenshots, tests, and trace evidence.
7. Run the loan-monitoring procedure and inspect the generated alert records.

Repository: 
https://github.com/cleakeza-hub/banking-management-system_29570

12. Challenges and Future Improvements

Potential areas for further improvement include:

- Improving the monitoring and notification process.
- Adding a dashboard for loan officers.
- Introducing more detailed loan performance analytics.
- Improving automated testing and validation.
- Expanding audit reporting and access monitoring.
- Integrating the database with a banking application interface.

The final project report should describe the actual challenges encountered during development and the improvements proposed by the group.

 13. Conclusion

The Banking Management System demonstrates the application of Oracle Database concepts to a personal loan management process.

Through business process modeling, database design, SQL and PL/SQL implementation, security controls, reporting, and automated loan monitoring, the project provides a structured foundation for managing loan applications.

The Phase VII innovation adds an automated approach to identifying long-pending applications and generating alerts for staff review.

---

Developed by: Group B
Project: Banking Management System 
Database: Oracle
