SQL> 
SQL> PROMPT -- LOAN MANAGEMENT SYSTEM
-- LOAN MANAGEMENT SYSTEM
SQL> PROMPT -- FILE: 09_cascade_tests.sql
-- FILE: 09_cascade_tests.sql
SQL> PROMPT -- FOREIGN KEY DELETE RULE TESTS
-- FOREIGN KEY DELETE RULE TESTS
SQL> 
SQL> PROMPT

SQL> PROMPT -- 1. DISPLAY FOREIGN KEY DELETE RULES
-- 1. DISPLAY FOREIGN KEY DELETE RULES
SQL> SELECT
  2      TABLE_NAME,
  3      CONSTRAINT_NAME,
  4      R_CONSTRAINT_NAME,
  5      DELETE_RULE,
  6      STATUS,
  7      VALIDATED
  8  FROM USER_CONSTRAINTS
  9  WHERE CONSTRAINT_TYPE = 'R'
 10  ORDER BY DELETE_RULE, TABLE_NAME;
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_APP           PK_LOAN_APPLICATION                                                                                                              CASCADE      ENABLED    VALIDATED
COLLATERAL                FK_COLLATERAL_APPLICATION      PK_LOAN_APPLICATION                                                                                                              CASCADE      ENABLED    VALIDATED
APPLICANT                 FK_APPLICANT_DISTRICT          PK_DISTRICT                                                                                                                      NO ACTION    ENABLED    VALIDATED
APPLICATION_GUARANTOR     FK_APP_GUARANTOR_GUARANTOR     PK_GUARANTOR                                                                                                                     NO ACTION    ENABLED    VALIDATED
BRANCH                    FK_BRANCH_DISTRICT             PK_DISTRICT                                                                                                                      NO ACTION    ENABLED    VALIDATED
COLLATERAL                FK_COLLATERAL_TYPE             PK_COLLATERAL_TYPE                                                                                                               NO ACTION    ENABLED    VALIDATED
DISTRICT                  FK_DISTRICT_PROVINCE           PK_PROVINCE                                                                                                                      NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_BRANCH             PK_BRANCH                                                                                                                        NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_STATUS             PK_APPLICATION_STATUS                                                                                                            NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_PRODUCT            PK_LOAN_PRODUCT                                                                                                                  NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_APPLICANT          PK_APPLICANT                                                                                                                     NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_PURPOSE            PK_LOAN_PURPOSE                                                                                                                  NO ACTION    ENABLED    VALIDATED
LOAN_APPLICATION          FK_LOAN_APP_OFFICER            PK_OFFICER                                                                                                                       SET NULL     ENABLED    VALIDATED
OFFICER                   FK_OFFICER_BRANCH              PK_BRANCH                                                                                                                        SET NULL     ENABLED    VALIDATED
SQL> 
SQL> PROMPT

SQL> PROMPT -- 2. COUNT CASCADE RULES
-- 2. COUNT CASCADE RULES
SQL> SELECT DELETE_RULE, COUNT(*) AS TOTAL
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'R'
  4  GROUP BY DELETE_RULE
  5  ORDER BY DELETE_RULE;
CASCADE               2
NO ACTION            10
SET NULL              2
SQL> 
SQL> PROMPT

SQL> PROMPT -- 3. CHECK FOREIGN KEYS THAT ARE NOT ENABLED OR VALIDATED
-- 3. CHECK FOREIGN KEYS THAT ARE NOT ENABLED OR VALIDATED
SQL> SELECT TABLE_NAME, CONSTRAINT_NAME, STATUS, VALIDATED
  2  FROM USER_CONSTRAINTS
  3  WHERE CONSTRAINT_TYPE = 'R'
  4  AND (STATUS <> 'ENABLED' OR VALIDATED <> 'VALIDATED');
SQL> 
SQL> PROMPT

SQL> PROMPT -- END OF CASCADE TESTS
-- END OF CASCADE TESTS
SQL> 
SQL> SPOOL OFF
