LOAN MANAGEMENT SYSTEM
DATABASE DATA DICTIONARY
Project: Loan Management System
Database / PDB: TUE_29570_KEZA_BANKING_DB
Schema Owner: KEZA_ADMIN
Data Tablespace: BANKING_DATA
Index Tablespace: BANKING_IDX

1. Introduction
This data dictionary documents the structure of the Loan Management System database. It describes the purpose of each table, its columns, data types, nullability, keys, constraints, relationships, identity columns and normalization.
The database contains 13 main operational tables and two staging tables (STG_LOAN_APPLICATION and STG_LOAN_APPLICATION_RAW). The main tables support applicant registration, loan applications, loan products, application decisions, bank branches and officers, guarantors and collateral.
1.1 Key abbreviations
Abbreviation
Meaning
PK
Primary key
FK
Foreign key
UQ
Unique constraint
CK
Check constraint
NOT NULL
A value is required
NULL
A value is optional
Identity
Oracle automatically generates a value when one is not supplied

2. Table and Column Definitions
The nullability and data types below reflect the database structure inspected in Oracle. NOT NULL columns must contain a value. Nullable columns may be left empty when the information is not available or not applicable.
2.1 PROVINCE
Purpose: Stores the provinces in which the banking system operates.
Column
Data type
Null?
Key / constraint
Description
PROVINCE_ID
NUMBER(10)
No
PK; identity
Unique identifier for each province.
PROVINCE_NAME
VARCHAR2(100)
No
UQ
Name of the province. Duplicate province names are not allowed.
2.2 DISTRICT
Purpose: Stores districts and associates each district with a province.
Column
Data type
Null?
Key / constraint
Description
DISTRICT_ID
NUMBER(10)
No
PK; identity
Unique identifier for each district.
DISTRICT_NAME
VARCHAR2(100)
No
—
Name of the district.
PROVINCE_ID
NUMBER(10)
No
FK
Identifies the province in which the district is located. References PROVINCE.PROVINCE_ID.
2.3 BRANCH
Purpose: Stores bank branches and the districts in which they are located.
Column
Data type
Null?
Key / constraint
Description
BRANCH_ID
NUMBER(10)
No
PK; identity
Unique identifier for each bank branch.
BRANCH_NAME
VARCHAR2(120)
No
—
Name of the bank branch.
DISTRICT_ID
NUMBER(10)
No
FK
Identifies the district where the branch is located. References DISTRICT.DISTRICT_ID.
2.4 OFFICER
Purpose: Stores bank officer details for staff members who may be assigned to loan applications.
Column
Data type
Null?
Key / constraint
Description
OFFICER_ID
NUMBER(10)
No
PK; identity
Unique identifier for each officer.
OFFICER_REF
VARCHAR2(30)
No
UQ
Unique reference code assigned to the officer.
FULL_NAME_ANON
VARCHAR2(120)
No
—
Anonymized or masked name used to identify the officer in the dataset.
JOB_ROLE
VARCHAR2(60)
Yes
—
Officer's job title or role, where recorded.
BRANCH_ID
NUMBER(10)
Yes
FK; ON DELETE SET NULL
Branch to which the officer is assigned. References BRANCH.BRANCH_ID; may be empty if no branch is assigned.
2.5 APPLICANT
Purpose: Stores identifying and basic demographic or employment information for people applying for loans.
Column
Data type
Null?
Key / constraint
Description
APPLICANT_ID
NUMBER(10)
No
PK; identity
Unique identifier for each applicant.
APPLICANT_REF
VARCHAR2(30)
No
UQ
Unique applicant reference code.
FULL_NAME_ANON
VARCHAR2(120)
No
—
Anonymized applicant name used in the dataset.
PHONE_MASKED
VARCHAR2(30)
Yes
—
Masked phone number, where available.
BIRTH_YEAR
NUMBER(4)
Yes
—
Applicant's year of birth, where available.
EMPLOYMENT_TYPE
VARCHAR2(50)
Yes
—
Applicant's employment category, where recorded.
DISTRICT_ID
NUMBER(10)
No
FK
Identifies the applicant's district. References DISTRICT.DISTRICT_ID.
2.6 APPLICATION_STATUS
Purpose: Stores the set of statuses used to track the progress and outcome of loan applications.
Column
Data type
Null?
Key / constraint
Description
STATUS_ID
NUMBER(10)
No
PK; identity
Unique identifier for an application status.
STATUS_NAME
VARCHAR2(40)
No
UQ
Status label. Examples in the database include Pending, Under Review, Approved, Rejected and Disbursed.
2.7 LOAN_PRODUCT
Purpose: Stores the loan products offered by the bank and their main lending terms.
Column
Data type
Null?
Key / constraint
Description
PRODUCT_ID
NUMBER(10)
No
PK; identity
Unique identifier for each loan product.
PRODUCT_NAME
VARCHAR2(100)
No
UQ
Name of the loan product.
BASE_RATE_PCT
NUMBER(5,2)
No
—
Base interest rate for the product, expressed as a percentage.
MAX_TERM_MONTHS
NUMBER(5)
No
—
Maximum repayment term for the product, measured in months.
2.8 LOAN_PURPOSE
Purpose: Stores the purposes for which applicants may request loans.
Column
Data type
Null?
Key / constraint
Description
PURPOSE_ID
NUMBER(10)
No
PK; identity
Unique identifier for each loan purpose.
PURPOSE_NAME
VARCHAR2(100)
No
UQ
Description or name of the purpose for which a loan is requested.
2.9 COLLATERAL_TYPE
Purpose: Stores categories of assets that may be pledged as collateral for a loan.
Column
Data type
Null?
Key / constraint
Description
COLLATERAL_TYPE_ID
NUMBER(10)
No
PK; identity
Unique identifier for a collateral category.
TYPE_NAME
VARCHAR2(80)
No
UQ
Name of the collateral category.
2.10 GUARANTOR
Purpose: Stores details of people who guarantee loan applications.
Column
Data type
Null?
Key / constraint
Description
GUARANTOR_ID
NUMBER(10)
No
PK; identity
Unique identifier for each guarantor.
GUARANTOR_REF
VARCHAR2(30)
No
UQ
Unique reference code assigned to the guarantor.
FULL_NAME_ANON
VARCHAR2(120)
No
—
Anonymized guarantor name used in the dataset.
PHONE_MASKED
VARCHAR2(30)
Yes
—
Masked guarantor phone number, where available.
2.11 LOAN_APPLICATION
Purpose: The central transaction table. It stores loan requests, financial information, application dates, decisions and references to the applicant, product, purpose, status, branch and assigned officer.
Column
Data type
Null?
Key / constraint
Description
APPLICATION_ID
NUMBER(10)
No
PK; identity
Unique identifier for each loan application.
APP_DATE
DATE
No
—
Date on which the loan application was submitted.
REQUESTED_AMOUNT
NUMBER(12,2)
No
CK: > 0
Amount of money requested by the applicant. Must be greater than zero.
TERM_MONTHS
NUMBER(5)
No
CK: > 0
Requested repayment period in months. Must be greater than zero.
CHANNEL
VARCHAR2(30)
Yes
—
Channel through which the application was submitted, where recorded.
DECISION_DATE
DATE
Yes
—
Date on which a decision was recorded, where applicable.
APPROVED_AMOUNT
NUMBER(12,2)
Yes
—
Amount approved by the bank, if the application is approved.
INTEREST_RATE_PCT
NUMBER(5,2)
Yes
—
Interest rate applied to the application, where recorded.
REJECTION_REASON
VARCHAR2(250)
Yes
—
Explanation recorded when an application is rejected.
DECLARED_INCOME
NUMBER(12,2)
No
CK: >= 0
Income declared by the applicant. Negative values are not allowed.
EXISTING_DEBT
NUMBER(12,2)
No
CK: >= 0
Existing debt declared by the applicant. Negative values are not allowed.
CREDIT_SCORE
NUMBER(4)
Yes
—
Applicant credit score, where available.
APPLICANT_ID
NUMBER(10)
No
FK
Applicant who submitted the application. References APPLICANT.APPLICANT_ID.
PRODUCT_ID
NUMBER(10)
No
FK
Loan product requested. References LOAN_PRODUCT.PRODUCT_ID.
PURPOSE_ID
NUMBER(10)
No
FK
Purpose of the loan. References LOAN_PURPOSE.PURPOSE_ID.
STATUS_ID
NUMBER(10)
No
FK
Current application status. References APPLICATION_STATUS.STATUS_ID.
BRANCH_ID
NUMBER(10)
No
FK
Branch handling the application. References BRANCH.BRANCH_ID.
OFFICER_ID
NUMBER(10)
Yes
FK; ON DELETE SET NULL
Officer assigned to the application, if one is assigned. References OFFICER.OFFICER_ID.
2.12 COLLATERAL
Purpose: Stores collateral details associated with a loan application. The table design permits at most one collateral record for each application.
Column
Data type
Null?
Key / constraint
Description
APPLICATION_ID
NUMBER(10)
No
PK and FK; ON DELETE CASCADE
Identifies the loan application secured by the collateral. It is both the primary key of this table and a foreign key to LOAN_APPLICATION.APPLICATION_ID.
COLLATERAL_TYPE_ID
NUMBER(10)
No
FK
Identifies the category of collateral. References COLLATERAL_TYPE.COLLATERAL_TYPE_ID.
COLLATERAL_VALUE
NUMBER(12,2)
No
—
Recorded monetary value of the collateral.
Key design note: APPLICATION_ID alone is the primary key of COLLATERAL; it is not a composite key. Therefore, one application can have zero or one collateral record.
2.13 APPLICATION_GUARANTOR
Purpose: Resolves the many-to-many relationship between loan applications and guarantors. It also records the guarantor's relationship to the application.
Column
Data type
Null?
Key / constraint
Description
APPLICATION_ID
NUMBER(10)
No
Composite PK; FK; ON DELETE CASCADE
Identifies the related loan application. Forms part of the composite primary key and references LOAN_APPLICATION.APPLICATION_ID.
GUARANTOR_ID
NUMBER(10)
No
Composite PK; FK
Identifies the guarantor linked to the application. Forms part of the composite primary key and references GUARANTOR.GUARANTOR_ID.
RELATIONSHIP
VARCHAR2(50)
No
—
Describes the guarantor's relationship to the applicant or application.
Key design note: The composite primary key is (APPLICATION_ID, GUARANTOR_ID). This prevents the same guarantor from being linked more than once to the same application while allowing a guarantor to support different applications.
2.14 STG_LOAN_APPLICATION (Staging Table)
Purpose: Provides a staging structure for loan application records in text form before type conversion and validation for the final application table.
Column
Data type
Null?
Key / constraint
Description
APPLICATION_ID
VARCHAR2(50)
Yes
—
Application identifier represented as text before conversion to a numeric value.
APP_DATE
VARCHAR2(50)
Yes
—
Application date represented as text before date conversion.
REQUESTED_AMOUNT
VARCHAR2(50)
Yes
—
Requested amount represented as text before numeric validation and conversion.
TERM_MONTHS
VARCHAR2(50)
Yes
—
Requested term represented as text before numeric conversion.
CHANNEL
VARCHAR2(50)
Yes
—
Application submission channel.
DECISION_DATE
VARCHAR2(50)
Yes
—
Decision date represented as text before date conversion.
APPROVED_AMOUNT
VARCHAR2(50)
Yes
—
Approved amount represented as text before numeric conversion.
INTEREST_RATE_PCT
VARCHAR2(50)
Yes
—
Interest rate represented as text before numeric conversion.
REJECTION_REASON
VARCHAR2(250)
Yes
—
Recorded rejection reason, where applicable.
DECLARED_INCOME
VARCHAR2(50)
Yes
—
Declared income represented as text before numeric conversion.
EXISTING_DEBT
VARCHAR2(50)
Yes
—
Existing debt represented as text before numeric conversion.
CREDIT_SCORE
VARCHAR2(50)
Yes
—
Credit score represented as text before numeric conversion.
APPLICANT_ID
VARCHAR2(50)
Yes
—
Applicant identifier represented as text before conversion and FK validation.
PRODUCT_ID
VARCHAR2(50)
Yes
—
Product identifier represented as text before conversion and FK validation.
PURPOSE_ID
VARCHAR2(50)
Yes
—
Purpose identifier represented as text before conversion and FK validation.
STATUS_ID
VARCHAR2(50)
Yes
—
Status identifier represented as text before conversion and FK validation.
BRANCH_ID
VARCHAR2(50)
Yes
—
Branch identifier represented as text before conversion and FK validation.
OFFICER_ID
VARCHAR2(50)
Yes
—
Officer identifier represented as text before conversion and FK validation.
Staging design note: The STG_LOAN_APPLICATION table has no primary key or foreign keys and its columns are nullable, allowing values to be held before validation. In the current project workflow, the staging table was populated from the existing loan application data. It should therefore not be described as proof of a separate external CSV or raw-file import.

2.15 STG_LOAN_APPLICATION_RAW (Raw Staging Table)
Purpose: Holds the imported CSV representation of loan application records as text so that the values can be checked before comparison with the final LOAN_APPLICATION table.

| Column | Data type | Null? | Key / constraint | Description |
|---|---|---|---|---|
| APPLICATION_ID | VARCHAR2(50) | Yes | — | Application identifier stored as text before numeric conversion. |
| APP_DATE | VARCHAR2(50) | Yes | — | Application date stored as text before date validation. |
| REQUESTED_AMOUNT | VARCHAR2(50) | Yes | — | Requested loan amount stored as text before numeric validation. |
| TERM_MONTHS | VARCHAR2(50) | Yes | — | Requested repayment term stored as text before numeric validation. |
| CHANNEL | VARCHAR2(50) | Yes | — | Application submission channel. |
| DECISION_DATE | VARCHAR2(50) | Yes | — | Decision date stored as text before date validation. |
| APPROVED_AMOUNT | VARCHAR2(50) | Yes | — | Approved amount stored as text before numeric validation. |
| INTEREST_RATE_PCT | VARCHAR2(50) | Yes | — | Interest rate stored as text before numeric validation. |
| REJECTION_REASON | VARCHAR2(250) | Yes | — | Recorded rejection reason, where applicable. |
| DECLARED_INCOME | VARCHAR2(50) | Yes | — | Declared income stored as text before numeric validation. |
| EXISTING_DEBT | VARCHAR2(50) | Yes | — | Existing debt stored as text before numeric validation. |
| CREDIT_SCORE | VARCHAR2(50) | Yes | — | Credit score stored as text before numeric validation. |
| APPLICANT_ID | VARCHAR2(50) | Yes | — | Applicant identifier stored as text before conversion and FK validation. |
| PRODUCT_ID | VARCHAR2(50) | Yes | — | Loan product identifier stored as text before conversion and FK validation. |
| PURPOSE_ID | VARCHAR2(50) | Yes | — | Loan purpose identifier stored as text before conversion and FK validation. |
| STATUS_ID | VARCHAR2(50) | Yes | — | Application status identifier stored as text before conversion and FK validation. |
| BRANCH_ID | VARCHAR2(50) | Yes | — | Branch identifier stored as text before conversion and FK validation. |
| OFFICER_ID | VARCHAR2(50) | Yes | — | Officer identifier stored as text before conversion and FK validation. |

Staging design note: This table has 18 nullable VARCHAR2 columns and no primary-key or foreign-key constraints. It currently contains 107 rows loaded from a reconstructed CSV exported from the existing LOAN_APPLICATION records. It is therefore evidence of a SQL*Loader staging import and validation exercise, but it is not an independent external raw dataset. Validation checks reported 107 distinct application IDs, no duplicate IDs, no invalid required numeric/date values, no missing required values, and no unmatched application IDs or parent references.

3. Relationships Between Tables
The following relationships describe the foreign-key structure and the expected cardinality and optionality.
Parent table
Child table
Relationship and optionality
PROVINCE
DISTRICT
One province may have zero or many districts. Each district must reference one province.
DISTRICT
BRANCH
One district may have zero or many branches. Each branch must reference one district.
DISTRICT
APPLICANT
One district may be referenced by zero or many applicants. Each applicant must reference one district.
BRANCH
OFFICER
One branch may have zero or many officers. An officer may have no branch or one branch because OFFICER.BRANCH_ID is nullable.
BRANCH
LOAN_APPLICATION
One branch may handle zero or many applications. Each application must reference one branch.
APPLICANT
LOAN_APPLICATION
One applicant may submit zero or many applications. Each application must reference one applicant.
LOAN_PRODUCT
LOAN_APPLICATION
One product may be used by zero or many applications. Each application must reference one product.
LOAN_PURPOSE
LOAN_APPLICATION
One purpose may be used by zero or many applications. Each application must reference one purpose.
APPLICATION_STATUS
LOAN_APPLICATION
One status may apply to zero or many applications. Each application must reference one status.
OFFICER
LOAN_APPLICATION
One officer may be associated with zero or many applications. An application may have no officer or one officer because LOAN_APPLICATION.OFFICER_ID is nullable.
LOAN_APPLICATION
COLLATERAL
An application may have zero or one collateral record. Each collateral record must belong to exactly one application.
COLLATERAL_TYPE
COLLATERAL
One collateral type may be used by zero or many collateral records. Each collateral record must reference one type.
LOAN_APPLICATION
APPLICATION_GUARANTOR
One application may have zero or many guarantor-link records. Each link must reference one application.
GUARANTOR
APPLICATION_GUARANTOR
One guarantor may be linked to zero or many applications. Each link must reference one guarantor.
APPLICATION_GUARANTOR is the junction table that resolves the many-to-many relationship between LOAN_APPLICATION and GUARANTOR.

4. Referential Integrity and Delete Rules
Foreign-key constraints prevent child records from referring to parent records that do not exist. The database uses the following delete rules.
4.1 ON DELETE CASCADE
Constraint
Child table and column
Parent table and column
Effect
FK_COLLATERAL_APPLICATION
COLLATERAL.APPLICATION_ID
LOAN_APPLICATION.APPLICATION_ID
Deleting a loan application automatically deletes its related collateral record.
FK_APP_GUARANTOR_APP
APPLICATION_GUARANTOR.APPLICATION_ID
LOAN_APPLICATION.APPLICATION_ID
Deleting a loan application automatically deletes its guarantor-link records.
4.2 ON DELETE SET NULL
Constraint
Child table and column
Parent table and column
Effect
FK_OFFICER_BRANCH
OFFICER.BRANCH_ID
BRANCH.BRANCH_ID
Deleting a branch sets the affected officer's branch reference to NULL.
FK_LOAN_APP_OFFICER
LOAN_APPLICATION.OFFICER_ID
OFFICER.OFFICER_ID
Deleting an officer sets the affected application's officer reference to NULL.
These columns are nullable, which permits Oracle to set them to NULL.
4.3 NO ACTION
The remaining ten foreign keys use the default restrictive behavior (shown as NO ACTION in the project's audit). A referenced parent row cannot be deleted while dependent child rows still refer to it.
Constraint
Child table and column
Parent table and column
FK_DISTRICT_PROVINCE
DISTRICT.PROVINCE_ID
PROVINCE.PROVINCE_ID
FK_BRANCH_DISTRICT
BRANCH.DISTRICT_ID
DISTRICT.DISTRICT_ID
FK_APPLICANT_DISTRICT
APPLICANT.DISTRICT_ID
DISTRICT.DISTRICT_ID
FK_LOAN_APP_APPLICANT
LOAN_APPLICATION.APPLICANT_ID
APPLICANT.APPLICANT_ID
FK_LOAN_APP_PRODUCT
LOAN_APPLICATION.PRODUCT_ID
LOAN_PRODUCT.PRODUCT_ID
FK_LOAN_APP_PURPOSE
LOAN_APPLICATION.PURPOSE_ID
LOAN_PURPOSE.PURPOSE_ID
FK_LOAN_APP_STATUS
LOAN_APPLICATION.STATUS_ID
APPLICATION_STATUS.STATUS_ID
FK_LOAN_APP_BRANCH
LOAN_APPLICATION.BRANCH_ID
BRANCH.BRANCH_ID
FK_COLLATERAL_TYPE
COLLATERAL.COLLATERAL_TYPE_ID
COLLATERAL_TYPE.COLLATERAL_TYPE_ID
FK_APP_GUARANTOR_GUARANTOR
APPLICATION_GUARANTOR.GUARANTOR_ID
GUARANTOR.GUARANTOR_ID
Summary: 2 foreign keys use ON DELETE CASCADE, 2 use ON DELETE SET NULL, and 10 use restrictive NO ACTION behavior.

5. Primary Key and Unique Constraint Design
5.1 Primary keys
Each operational table has a primary key that uniquely identifies each row.
Constraint name
Table
Primary key column(s)
PK_PROVINCE
PROVINCE
PROVINCE_ID
PK_DISTRICT
DISTRICT
DISTRICT_ID
PK_BRANCH
BRANCH
BRANCH_ID
PK_OFFICER
OFFICER
OFFICER_ID
PK_APPLICANT
APPLICANT
APPLICANT_ID
PK_APPLICATION_STATUS
APPLICATION_STATUS
STATUS_ID
PK_LOAN_PRODUCT
LOAN_PRODUCT
PRODUCT_ID
PK_LOAN_PURPOSE
LOAN_PURPOSE
PURPOSE_ID
PK_COLLATERAL_TYPE
COLLATERAL_TYPE
COLLATERAL_TYPE_ID
PK_GUARANTOR
GUARANTOR
GUARANTOR_ID
PK_LOAN_APPLICATION
LOAN_APPLICATION
APPLICATION_ID
PK_COLLATERAL
COLLATERAL
APPLICATION_ID
PK_APPLICATION_GUARANTOR
APPLICATION_GUARANTOR
APPLICATION_ID, GUARANTOR_ID
The COLLATERAL primary key is a single column (APPLICATION_ID). The APPLICATION_GUARANTOR primary key is composite.
5.2 Unique constraints
Unique constraints prevent duplicate business identifiers and names.
Constraint name
Table
Column
UQ_PROVINCE_NAME
PROVINCE
PROVINCE_NAME
UQ_STATUS_NAME
APPLICATION_STATUS
STATUS_NAME
UQ_PRODUCT_NAME
LOAN_PRODUCT
PRODUCT_NAME
UQ_PURPOSE_NAME
LOAN_PURPOSE
PURPOSE_NAME
UQ_COLLATERAL_TYPE_NAME
COLLATERAL_TYPE
TYPE_NAME
UQ_APPLICANT_REF
APPLICANT
APPLICANT_REF
UQ_GUARANTOR_REF
GUARANTOR
GUARANTOR_REF
UQ_OFFICER_REF
OFFICER
OFFICER_REF

6. CHECK Constraints and Data Validation Rules
The LOAN_APPLICATION table contains four named business-level CHECK constraints.
Constraint name
Table
Rule
Purpose
CK_LOAN_APP_REQUESTED_AMOUNT
LOAN_APPLICATION
REQUESTED_AMOUNT > 0
Ensures that a requested loan amount is greater than zero.
CK_LOAN_APP_TERM_MONTHS
LOAN_APPLICATION
TERM_MONTHS > 0
Ensures that the repayment term is greater than zero months.
CK_LOAN_APP_DECLARED_INCOME
LOAN_APPLICATION
DECLARED_INCOME >= 0
Prevents negative declared income values.
CK_LOAN_APP_EXISTING_DEBT
LOAN_APPLICATION
EXISTING_DEBT >= 0
Prevents negative existing debt values.
The mandatory columns listed as NOT NULL in Section 2 are also enforced by Oracle NOT NULL constraints. The database constraint tests demonstrated that invalid inserts are rejected for primary key, unique, NOT NULL, foreign key and CHECK rules.
Validation status: All four named business CHECK constraints were verified as ENABLED and VALIDATED. The project's constraint audit also reported the key constraints as enabled and validated.
6.1 DEFAULT constraints
No separate named DEFAULT constraints were confirmed in the inspected schema. Identity columns are documented separately in Section 7; identity generation is not described here as a DEFAULT constraint.

7. Identity Columns and Automatic ID Generation
The following eleven identifier columns were verified in Oracle as identity columns using GENERATED BY DEFAULT AS IDENTITY.
Table
Identity column
Generation type
PROVINCE
PROVINCE_ID
BY DEFAULT
DISTRICT
DISTRICT_ID
BY DEFAULT
BRANCH
BRANCH_ID
BY DEFAULT
OFFICER
OFFICER_ID
BY DEFAULT
APPLICANT
APPLICANT_ID
BY DEFAULT
APPLICATION_STATUS
STATUS_ID
BY DEFAULT
LOAN_PRODUCT
PRODUCT_ID
BY DEFAULT
LOAN_PURPOSE
PURPOSE_ID
BY DEFAULT
COLLATERAL_TYPE
COLLATERAL_TYPE_ID
BY DEFAULT
GUARANTOR
GUARANTOR_ID
BY DEFAULT
LOAN_APPLICATION
APPLICATION_ID
BY DEFAULT
With BY DEFAULT identity generation, Oracle supplies an identifier when an insert omits that column. An explicitly supplied identifier is also permitted. The inspected identity settings showed a starting value of 1, increment of 1, minimum value of 1, no cycling, and a cache size of 20.
The junction table and collateral table use their foreign-key-based primary keys rather than separate identity columns.

8. Database Normalization
The Loan Management System is structured to follow the principles of Third Normal Form (3NF). The tables separate major subjects into related entities to reduce unnecessary duplication and improve consistency.
8.1 First Normal Form (1NF)
The design follows 1NF because each table has rows that can be uniquely identified and its columns store individual values rather than repeating groups or lists of values. For example, applicant details are stored in APPLICANT, while loan application details are stored in LOAN_APPLICATION.
8.2 Second Normal Form (2NF)
The design follows 2NF because it meets 1NF and non-key attributes in tables with composite keys depend on the complete key. In APPLICATION_GUARANTOR, the primary key is the combination of APPLICATION_ID and GUARANTOR_ID. The RELATIONSHIP value describes that particular application–guarantor association.
8.3 Third Normal Form (3NF)
The design follows 3NF by keeping descriptive information in its appropriate table rather than repeating it in transaction records. Examples include:
• Province names are stored in PROVINCE; districts reference them through PROVINCE_ID.
• District information is stored in DISTRICT; applicants and branches reference districts through DISTRICT_ID.
• Product names and lending terms are stored in LOAN_PRODUCT; applications reference a product through PRODUCT_ID.
• Status descriptions are stored in APPLICATION_STATUS; applications reference a status through STATUS_ID.
• Guarantor details are stored in GUARANTOR; the junction table links guarantors to applications.
• Collateral categories are stored in COLLATERAL_TYPE; collateral records reference a category through COLLATERAL_TYPE_ID.
8.4 Benefits of normalization
1. Reduces unnecessary duplication of data.
2. Helps maintain consistent values across related records.
3. Reduces the risk of insertion, update and deletion anomalies.
4. Makes the database easier to maintain.
5. Establishes clear relationships between database entities.

9. Database Validation and Implementation Summary
The following implementation facts were checked during the database development and validation work:
Item
Verified result
Main operational tables
13
Staging tables
STG_LOAN_APPLICATION; STG_LOAN_APPLICATION_RAW (107 rows in raw staging)
Loan application records
107
Applicant records
107
Indexes
35
Valid indexes
35
Invalid indexes
0
Index tablespace audit
All 35 indexes were reported in BANKING_IDX
Views
3
Foreign keys
14
Foreign-key delete rules
2 CASCADE, 2 SET NULL, 10 NO ACTION
Named business CHECK constraints
4; all ENABLED and VALIDATED
Orphan checks
0 orphan records in the checks performed
9.1 Database views
Three views were created for reporting and querying:
View
Purpose
VW_LOAN_APPLICATION_REPORT
Combines loan application information with related descriptive information for reporting.
VW_LOAN_STATUS_SUMMARY
Summarizes loan application records by status using grouping and aggregate functions.
VW_PENDING_APPLICATIONS
Displays loan applications whose current status is Pending. The view definition includes WITH READ ONLY, preventing INSERT, UPDATE and DELETE through this view.
The views were queried as part of the required SQL query script. The view names and purposes above describe their use in the project; consult the view definitions for the exact selected columns and filtering logic.
9.2 Constraint and referential-action testing
Test inserts were used to demonstrate that Oracle rejects duplicate primary-key values, duplicate unique values, missing required values, invalid foreign-key references and values that violate CHECK constraints. Separate temporary test records were used to demonstrate CASCADE, SET NULL and restrictive NO ACTION behavior. The test records were rolled back or removed, and the project data checks confirmed that the 107 loan applications remained.

10. Conclusion
The Loan Management System database contains related entities for applicants, loan applications, products, purposes, statuses, branches, officers, guarantors and collateral. Primary keys, unique constraints, foreign keys, NOT NULL rules and business CHECK constraints help protect data integrity. Identity columns simplify identifier generation, while indexes and views support querying and reporting.
Both staging tables are included as part of the loading workflow. In the current implementation, both staging tables were populated from the existing loan application data; this document does not claim that a separate external raw-data file was imported into staging. Any final submission explanation of the data-loading task should accurately describe the method actually performed.


