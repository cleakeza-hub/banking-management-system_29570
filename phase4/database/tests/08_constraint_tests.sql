SQL> 
SQL> PROMPT -- LOAN MANAGEMENT SYSTEM
-- LOAN MANAGEMENT SYSTEM
SQL> PROMPT -- FILE: 08_constraint_tests.sql
-- FILE: 08_constraint_tests.sql
SQL> PROMPT -- CONSTRAINT VALIDATION TESTS
-- CONSTRAINT VALIDATION TESTS
SQL> PROMPT

SQL> 
SQL> PROMPT -- 1. PRIMARY KEY CONSTRAINTS
-- 1. PRIMARY KEY CONSTRAINTS
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME, STATUS, VALIDATED
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'P'
  4  ORDER BY TABLE_NAME;
APPLICANT                 PK_APPLICANT                   ENABLED    VALIDATED
APPLICATION_GUARANTOR     PK_APPLICATION_GUARANTOR       ENABLED    VALIDATED
APPLICATION_STATUS        PK_APPLICATION_STATUS          ENABLED    VALIDATED
BRANCH                    PK_BRANCH                      ENABLED    VALIDATED
COLLATERAL                PK_COLLATERAL                  ENABLED    VALIDATED
COLLATERAL_TYPE           PK_COLLATERAL_TYPE             ENABLED    VALIDATED
DISTRICT                  PK_DISTRICT                    ENABLED    VALIDATED
GUARANTOR                 PK_GUARANTOR                   ENABLED    VALIDATED
LOAN_APPLICATION          PK_LOAN_APPLICATION            ENABLED    VALIDATED
LOAN_PRODUCT              PK_LOAN_PRODUCT                ENABLED    VALIDATED
LOAN_PURPOSE              PK_LOAN_PURPOSE                ENABLED    VALIDATED
OFFICER                   PK_OFFICER                     ENABLED    VALIDATED
PROVINCE                  PK_PROVINCE                    ENABLED    VALIDATED
SQL> 
SQL> PROMPT

SQL> PROMPT -- 2. UNIQUE CONSTRAINTS
-- 2. UNIQUE CONSTRAINTS
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME, STATUS, VALIDATED
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'U'
  4  ORDER BY TABLE_NAME;
APPLICANT                 UQ_APPLICANT_REF               ENABLED    VALIDATED
APPLICATION_STATUS        UQ_STATUS_NAME                 ENABLED    VALIDATED
COLLATERAL_TYPE           UQ_COLLATERAL_TYPE_NAME        ENABLED    VALIDATED
GUARANTOR                 UQ_GUARANTOR_REF               ENABLED    VALIDATED
LOAN_PRODUCT              UQ_PRODUCT_NAME                ENABLED    VALIDATED
LOAN_PURPOSE              UQ_PURPOSE_NAME                ENABLED    VALIDATED
OFFICER                   UQ_OFFICER_REF                 ENABLED    VALIDATED
PROVINCE                  UQ_PROVINCE_NAME               ENABLED    VALIDATED
SQL> 
SQL> PROMPT

SQL> PROMPT -- 3. FOREIGN KEY CONSTRAINTS
-- 3. FOREIGN KEY CONSTRAINTS
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME, R_CONSTRAINT_NAME,
  2         DELETE_RULE, STATUS, VALIDATED
  3  FROM USER_CONSTRAINTS
  4  WHERE CONSTRAINT_TYPE = 'R'
  5  ORDER BY TABLE_NAME;
APPLICANT                 FK_APPLICANT_DISTRICT          PK_DISTRICT                                                                                                                      NO ACTION    ENABLED    VALIDATED
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_APP           PK_LOAN_APPLICATION                                                                                                              CASCADE      ENABLED    VALIDATED
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_GUARANTOR     PK_GUARANTOR                                                                                                                     NO ACTION    ENABLED    VALIDATED
BRANCH                    FK_BRANCH_DISTRICT             PK_DISTRICT                                                                                                                      NO ACTION    ENABLED    VALIDATED
COLLATERAL                FK_COLLATERAL_TYPE             PK_COLLATERAL_TYPE                                                                                                               NO ACTION    ENABLED    VALIDATED
COLLATERAL                FK_COLLATERAL_APPLICATION      PK_LOAN_APPLICATION                                                                                                              CASCADE      ENABLED    VALIDATED
DISTRICT                  FK_DISTRICT_PROVINCE           PK_PROVINCE                                                                                                                      NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_OFFICER            PK_OFFICER                                                                                                                       SET NULL     ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_BRANCH             PK_BRANCH                                                                                                                        NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_STATUS             PK_APPLICATION_STATUS                                                                                                            NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_PRODUCT            PK_LOAN_PRODUCT                                                                                                                  NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_APPLICANT          PK_APPLICANT                                                                                                                     NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_PURPOSE            PK_LOAN_PURPOSE                                                                                                                  NO ACTION    ENABLED    VALIDATED
OFFICER                   FK_OFFICER_BRANCH              PK_BRANCH                                                                                                                        SET NULL     ENABLED    VALIDATED
SQL> 
SQL> PROMPT

SQL> PROMPT -- 4. DISABLED OR NOT VALIDATED CONSTRAINTS
-- 4. DISABLED OR NOT VALIDATED CONSTRAINTS
SQL> SELECT CONSTRAINT_NAME, TABLE_NAME, STATUS, VALIDATED
  2  FROM USER_CONSTRAINTS
  3  WHERE STATUS <> 'ENABLED'
  4     OR VALIDATED <> 'VALIDATED';
SYS_C008299                    VW_PENDING_APPLICATIONS   ENABLED    NOT VALIDATE
                                                                    D

SQL> 
SQL> PROMPT

SQL> PROMPT -- END OF CONSTRAINT TESTS
-- END OF CONSTRAINT TESTS
SQL> 
SQL> SPOOL OFF
