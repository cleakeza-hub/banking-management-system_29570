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
