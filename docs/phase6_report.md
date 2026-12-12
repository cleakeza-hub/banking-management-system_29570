\# PHASE VI REPORT: ADVANCED PROGRAMMING AND AUDITING



\*\*Student:\*\* KEZA Christa Clea  

\*\*Student ID:\*\* 29570  

\*\*Group:\*\* B  

\*\*Project:\*\* Loan Management System  

\*\*Database:\*\* Oracle 21c XE  

\*\*PDB:\*\* TUE\_29570\_KEZA\_BANKING\_DB  



\## 1. Introduction



Phase VI implements database restrictions, auditing, trigger-based controls, SQL tracing, and database security for the Loan Management System.



\## 2. Holiday and Weekday Restrictions



The HOLIDAYS table stores public holiday dates. The function `FN\_IS\_RESTRICTED\_DAY` checks whether a supplied date falls on a weekday or a date recorded in HOLIDAYS.



The function returned:

\- Sunday, 13 December 2026: N (not restricted).

\- Monday, 14 December 2026: Y (restricted).



Holiday dates must be entered into HOLIDAYS in advance. The function checks the date supplied to it; it does not automatically populate upcoming public holidays.



\## 3. Triggers and Auditing



Five simple row triggers and one compound trigger were created for the protected operational tables.



The triggers prevent INSERT, UPDATE, and DELETE operations on restricted days and record attempts in AUDIT\_LOG.



The audit procedure `PR\_LOG\_AUDIT` uses an autonomous transaction. This allows a denied attempt to be recorded even when the original DML operation is rolled back.



All six triggers were verified as ENABLED, and no invalid database objects were found.



\## 4. Why a Compound Trigger Was Used



A compound trigger allows multiple timing sections to be defined for one DML statement. In this project, the LOAN\_APPLICATION compound trigger checks the restriction before the statement and records an allowed operation after successful statement execution.



This provides statement-level control and avoids logging an allowed operation before the statement has completed.



\## 5. Audit Persistence



The audit procedure uses `PRAGMA AUTONOMOUS\_TRANSACTION`. Its audit insert and commit are independent of the transaction that attempted the restricted operation.



Therefore, the DENIED audit record remains available even when the original operation fails.



\## 6. SQL Trace and TKPROF



SQL Trace was enabled for two read-only queries, and the resulting trace was formatted using TKPROF.



| Query | Parse | Execute | Fetch | Query buffers |

|---|---:|---:|---:|---:|

| COUNT(\*) on LOAN\_APPLICATION | 1 | 1 | 2 | 4 |

| COUNT(\*) on OFFICER | 1 | 1 | 2 | 1 |



Both queries displayed 0.00 seconds of CPU and elapsed time at the precision shown by TKPROF. These were read-only SELECT statements, not modifying transactions.



The formatted output is stored in `trace/phase6\_tkprof.txt`.



\## 7. Database Access Control



A role named `LOAN\_EMPLOYEE\_ROLE` was created.



The role was granted SELECT, INSERT, UPDATE, and DELETE privileges on LOAN\_APPLICATION, and SELECT privilege on OFFICER.



A test account named PHASE6\_EMP was created and granted the role. This demonstrates role-based access control and the principle of least privilege.



\## 8. SQL Injection Protection



The project demonstrates the use of bind variables to treat user input as data rather than executable SQL.



Example:



```sql

VARIABLE p\_channel VARCHAR2(30);

EXEC :p\_channel := 'TEST\_INPUT';



SELECT COUNT(\*)

FROM KEZA\_ADMIN.LOAN\_APPLICATION

WHERE CHANNEL = :p\_channel;

```



The query executed successfully. Parameterized SQL and bind variables should be used instead of concatenating untrusted input into dynamic SQL statements.



\## 9. Testing and Results



The project verified:

\- Sunday and Monday restriction-function results.

\- Allowed and denied operations on Saturday and a temporary holiday.

\- Audit records for allowed and denied attempts.

\- Six enabled triggers.

\- No invalid database objects.



A separate real Monday DML trigger test was not completed. The Monday test verified the function result only.



\## 10. Limitations and Improvements



Holiday dates must be maintained in the HOLIDAYS table. The weekday function was tested for Sunday and Monday, but a real weekday DML trigger test remains outstanding.



The simple row triggers record allowed attempts during row processing. If a later constraint or statement-level error causes the overall DML statement to fail, an earlier ALLOWED audit entry may remain. This is a limitation of the current audit design.



Future improvements could include testing all protected tables on a weekday and refining audit handling for statements that fail after row processing.



\## 11. Conclusion



Phase VI implemented weekday and holiday restrictions, trigger-based DML controls, autonomous audit logging, SQL Trace/T

