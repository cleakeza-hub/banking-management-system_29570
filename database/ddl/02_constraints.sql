SQL> PROMPT -- LOAN MANAGEMENT SYSTEM
-- LOAN MANAGEMENT SYSTEM
SQL> PROMPT -- FILE: 02_constraints.sql
-- FILE: 02_constraints.sql
SQL> PROMPT -- PRIMARY KEY, UNIQUE AND FOREIGN KEY CONSTRAINT VERIFICATION
-- PRIMARY KEY, UNIQUE AND FOREIGN KEY CONSTRAINT VERIFICATION
SQL> PROMPT -- Constraints are defined in 01_create_tables.sql.
-- Constraints are defined in 01_create_tables.sql.
SQL> PROMPT

SQL> PROMPT -- PRIMARY KEY CONSTRAINTS
-- PRIMARY KEY CONSTRAINTS
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'P'
  4  AND TABLE_NAME NOT LIKE 'STG_%'
  5  ORDER BY TABLE_NAME;

TABLE_NAME                CONSTRAINT_NAME
------------------------- ------------------------------
APPLICANT                 PK_APPLICANT
APPLICATION_GUARANTOR     PK_APPLICATION_GUARANTOR
APPLICATION_STATUS        PK_APPLICATION_STATUS
BRANCH                    PK_BRANCH
COLLATERAL                PK_COLLATERAL
COLLATERAL_TYPE           PK_COLLATERAL_TYPE
DISTRICT                  PK_DISTRICT
GUARANTOR                 PK_GUARANTOR
LOAN_APPLICATION          PK_LOAN_APPLICATION
LOAN_PRODUCT              PK_LOAN_PRODUCT
LOAN_PURPOSE              PK_LOAN_PURPOSE
OFFICER                   PK_OFFICER
PROVINCE                  PK_PROVINCE

13 rows selected.

SQL> PROMPT

SQL> PROMPT -- UNIQUE CONSTRAINTS
-- UNIQUE CONSTRAINTS
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'U'
  4  AND TABLE_NAME NOT LIKE 'STG_%'
  5  ORDER BY TABLE_NAME;

TABLE_NAME                CONSTRAINT_NAME
------------------------- ------------------------------
APPLICANT                 UQ_APPLICANT_REF
APPLICATION_STATUS        UQ_STATUS_NAME
COLLATERAL_TYPE           UQ_COLLATERAL_TYPE_NAME
GUARANTOR                 UQ_GUARANTOR_REF
LOAN_PRODUCT              UQ_PRODUCT_NAME
LOAN_PURPOSE              UQ_PURPOSE_NAME
OFFICER                   UQ_OFFICER_REF
PROVINCE                  UQ_PROVINCE_NAME

8 rows selected.

SQL> PROMPT

SQL> PROMPT -- FOREIGN KEY CONSTRAINTS AND DELETE RULES
-- FOREIGN KEY CONSTRAINTS AND DELETE RULES
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME, R_CONSTRAINT_NAME, DELETE_RULE
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'R'
  4  AND TABLE_NAME NOT LIKE 'STG_%'
  5  ORDER BY TABLE_NAME;

TABLE_NAME                CONSTRAINT_NAME                R_CONSTRAINT_NAME                                                                                                                DELETE_RULE
------------------------- ------------------------------ -------------------------------------------------------------------------------------------------------------------------------- ------------
APPLICANT                 FK_APPLICANT_DISTRICT          PK_DISTRICT                                                                                                                      NO ACTION
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_APP           PK_LOAN_APPLICATION                                                                                                              CASCADE
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_GUARANTOR     PK_GUARANTOR                                                                                                                     NO ACTION
BRANCH                    FK_BRANCH_DISTRICT             PK_DISTRICT                                                                                                                      NO ACTION
COLLATERAL                FK_COLLATERAL_TYPE             PK_COLLATERAL_TYPE                                                                                                               NO ACTION
COLLATERAL                FK_COLLATERAL_APPLICATION      PK_LOAN_APPLICATION                                                                                                              CASCADE
DISTRICT                  FK_DISTRICT_PROVINCE           PK_PROVINCE                                                                                                                      NO ACTION
LOAN_APPLICATION          FK_LOAN_APP_OFFICER            PK_OFFICER                                                                                                                       SET NULL
LOAN_APPLICATION          FK_LOAN_APP_BRANCH             PK_BRANCH                                                                                                                        NO ACTION
LOAN_APPLICATION          FK_LOAN_APP_STATUS             PK_APPLICATION_STATUS                                                                                                            NO ACTION
LOAN_APPLICATION          FK_LOAN_APP_PRODUCT            PK_LOAN_PRODUCT                                                                                                                  NO ACTION
LOAN_APPLICATION          FK_LOAN_APP_APPLICANT          PK_APPLICANT                                                                                                                     NO ACTION
LOAN_APPLICATION          FK_LOAN_APP_PURPOSE            PK_LOAN_PURPOSE                                                                                                                  NO ACTION
OFFICER                   FK_OFFICER_BRANCH              PK_BRANCH                                                                                                                        SET NULL

14 rows selected.

SQL> SPOOL OFF
