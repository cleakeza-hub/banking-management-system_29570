# Phase V — PL/SQL Development
## Loan Management System

**Student Name:** KEZA Christa Clea  
**Student ID:** 29570  
**Group:** B  
**Project:** Loan Management System  
**Course:** INSY 8311 – Database Development with PL/SQL

---

## 1. Design Questions

### 1.1 Business problems solved by the procedures and functions

The Loan Management System needs database logic to register applications, update application statuses, assign loan officers and process groups of pending applications. Keeping these operations in the database helps maintain consistent business rules and protects the data regardless of which application or user performs the operation.

**Planned procedures**

| Procedure | Business problem | Parameters |
|---|---|---|
| `PR_REGISTER_LOAN` | Registers a new loan application after checking the applicant, product, purpose, branch and other required information. | IN parameters for application details; OUT parameter for the new application ID. |
| `PR_UPDATE_LOAN_STATUS` | Changes an application's status after checking that the application and requested status exist. | IN application ID; IN OUT status name, returned in its standard form. |
| `PR_ASSIGN_LOAN_OFFICER` | Assigns a valid loan officer to an application. | IN application ID and IN officer ID. |
| `PR_BULK_ASSIGN_PENDING` | Assigns an officer to eligible pending applications in a specified branch using bulk processing. | IN branch ID and IN officer ID; OUT parameter for the number processed. |

**Planned functions**

| Function | Business problem | Return value |
|---|---|---|
| `FN_MONTHLY_REPAYMENT` | Calculates the estimated monthly loan repayment using the principal, annual interest rate and repayment term. | Monthly repayment amount. |
| `FN_TOTAL_LOAN_INTEREST` | Calculates the estimated total interest payable over the loan term. | Total interest amount. |
| `FN_VALIDATE_LOAN_TERM` | Checks whether a requested loan term is within the maximum term allowed for the selected loan product. | A validation result. |
| `FN_APPLICANT_LOAN_COUNT` | Finds how many loan applications belong to a particular applicant. | Number of applications. |

These operations belong in the database because they use the system's stored records and business rules. Centralizing the logic reduces inconsistent updates and makes it easier to validate data.

### 1.2 Adapting to changes in column data types or sizes

I will use `%TYPE` to declare variables and parameters based on existing table columns. Where a complete row is needed, I will use `%ROWTYPE`.

For example, a variable holding an application ID can use `LOAN_APPLICATION.APPLICATION_ID%TYPE`. If the column's data type or size changes, the declaration can adapt automatically when the code is recompiled.

I will also use table-based lookups instead of duplicating reference data in the code.

### 1.3 Avoiding hardcoded values

Values that may change will be obtained from database tables or supplied as parameters.

Examples include:

- Status IDs and names will be retrieved from `APPLICATION_STATUS`.
- Product interest rates and maximum terms will be retrieved from `LOAN_PRODUCT`.
- Applicant, branch and officer information will be checked against their respective tables.
- Application IDs will use the ID-generation method configured in the database, after verifying the available sequence or trigger.
- Interest rates and repayment terms will come from application or product data rather than arbitrary fixed values.

This makes the system easier to maintain when business rules or reference data change.

### 1.4 Oracle errors and user-friendly messages

Each subprogram will include exception handling. Expected errors will be handled specifically where appropriate, and unexpected errors will be reported with a clear message.

Examples include:

| Oracle error or condition | Meaning | User-friendly response |
|---|---|---|
| `NO_DATA_FOUND` | A requested applicant, product, status, application or officer does not exist. | The requested record could not be found. |
| `TOO_MANY_ROWS` | A lookup unexpectedly returns multiple records. | The lookup returned more than one record. Please check the data. |
| `DUP_VAL_ON_INDEX` | A unique or primary key value is duplicated. | The record already exists or conflicts with an existing record. |
| `VALUE_ERROR` | A value cannot be assigned or converted correctly. | One or more supplied values are invalid. |
| `INVALID_NUMBER` | A numeric conversion fails. | Please provide a valid numeric value. |
| User-defined exceptions | A business rule is violated, such as an invalid term or an invalid officer assignment. | A clear message explaining the violated business rule. |

For unexpected errors, the code will return a general error message while retaining the Oracle error details for troubleshooting. User-defined errors will use `RAISE_APPLICATION_ERROR` with appropriate application error numbers.

### 1.5 Where COMMIT should happen

The procedures will generally not issue `COMMIT` automatically. The program or script that calls a procedure should decide whether to commit or roll back.

This gives the caller control over a complete transaction. For example, if registering an application requires more than one related database operation, all operations can succeed together or be rolled back together if one fails.

The test scripts will demonstrate `SAVEPOINT`, `ROLLBACK TO SAVEPOINT`, and `ROLLBACK` so that failed operations do not leave unwanted changes.

### 1.6 Meaning of the window-function analyses

The analytics folder will contain four queries:

1. **Ranking loan applications by requested amount:** Uses `RANK()` to identify applications with the highest requested amounts. Management can use this to identify large financing requests.
2. **Comparing an applicant's application with their previous application:** Uses `LAG()` to compare the current requested amount with the applicant's previous application. This can help identify changes in borrowing patterns.
3. **Running total of requested loan amounts:** Uses `SUM() OVER` to show how requested amounts accumulate over application dates. This can help management monitor the volume of loan demand.
4. **Finding each applicant's most recent application:** Uses `ROW_NUMBER()` to number applications from newest to oldest for each applicant. This helps identify the latest application for follow-up.

### 1.7 Proving that database objects compiled successfully

After creating the procedures, functions and package, I will query `USER_OBJECTS` and `USER_ERRORS` to check their compilation status.

Objects should have a status of `VALID`, and the error query should return no compilation errors for the created objects. I will also execute test scripts to confirm that the objects work correctly.

### 1.8 Naming conventions

I will use consistent names to make the code readable and easier to maintain.

| Object or identifier | Naming convention | Example |
|---|---|---|
| Procedures | `PR_` | `PR_REGISTER_LOAN` |
| Functions | `FN_` | `FN_MONTHLY_REPAYMENT` |
| Packages | `PKG_` | `PKG_LOAN_MANAGEMENT` |
| Cursors | `C_` | `C_PENDING_APPLICATIONS` |
| Exceptions | `E_` | `E_INVALID_LOAN_TERM` |
| Parameters | `P_` | `P_APPLICATION_ID` |
| Local variables | `V_` | `V_STATUS_ID` |

A consistent naming convention makes it easier to identify each object and understand how the code is organized.

---

## 2. Testing Plan

Every procedure and function will be tested using normal, boundary and invalid inputs.

| Test category | What will be checked |
|---|---|
| Normal inputs | Valid records and values should be accepted and processed successfully. |
| Boundary inputs | Values at the limits of the business rules should behave correctly. |
| Invalid inputs | Missing records, invalid IDs, invalid terms and other rule violations should be rejected with understandable messages. |
| Expected versus actual | Each test will record the expected result and the actual result. |
| Transaction failure | A test will demonstrate that rolling back a failed operation leaves the original data unchanged. |

Test scripts and results will be stored in the `tests/` directory. Screenshots of important test results will be stored in `screenshots/` and will show the database PDB name.

---

## 3. Planned Project Structure

```text
Loan_Management_System/
│
├── plsql/
│   ├── README.md
│   ├── procedures/
│   ├── functions/
│   ├── packages/
│   └── analytics/
│
├── tests/
│   └── phase_v/
│
└── screenshots/
    └── phase_v/
```

Each PL/SQL script will have a header containing the student name, student ID, group, project name and script name. Scripts will be numbered in the order they should be executed.