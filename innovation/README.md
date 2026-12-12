\# Smart Loan Monitoring Innovation



\## 1. Overview



This innovation adds automated monitoring to the Loan Management System using Oracle Database 21c XE and Oracle Scheduler.



It identifies loan applications that remain in Pending status for more than 30 days and records alerts for staff review.



\## 2. Technology used



\- Oracle Database 21c XE

\- PL/SQL

\- Oracle DBMS\_SCHEDULER

\- Oracle SQL\*Plus



\## 3. Components



| Component | Name |

|---|---|

| Alert table | LOAN\_MONITOR\_ALERTS |

| Monitoring procedure | PR\_MONITOR\_PENDING\_LOANS |

| Scheduled job | JOB\_DAILY\_LOAN\_MONITOR |

| Monitoring condition | STATUS\_ID = 1 and application age greater than 30 days |

| Schedule | Daily at 08:00 database time |



\## 4. How it works



1\. Oracle Scheduler starts the monitoring procedure according to its schedule.

2\. The procedure checks the LOAN\_APPLICATION table.

3\. It identifies pending applications older than 30 days.

4\. It inserts alert records into LOAN\_MONITOR\_ALERTS.

5\. It avoids duplicate alerts for the same application.



The 30-day threshold is a demonstration rule and can be changed according to bank policy.



\## 5. Database connection



The innovation runs directly inside the project's Oracle PDB:



\- Database: Oracle Database 21c XE

\- PDB: TUE\_29570\_KEZA\_BANKING\_DB

\- Schema: KEZA\_ADMIN



Connect using an authorized database account. Do not store passwords in source files or GitHub.



\## 6. How to run



Connect to the PDB and execute:



```sql

BEGIN

&#x20;   PR\_MONITOR\_PENDING\_LOANS;

END;

/

```



Check generated alerts:



```sql

SELECT \*

FROM LOAN\_MONITOR\_ALERTS

ORDER BY DAYS\_PENDING DESC;

```



Check the scheduled job:



```sql

SELECT JOB\_NAME, ENABLED, STATE, REPEAT\_INTERVAL

FROM USER\_SCHEDULER\_JOBS

WHERE JOB\_NAME = 'JOB\_DAILY\_LOAN\_MONITOR';

```



Run the job manually for testing:



```sql

BEGIN

&#x20;   DBMS\_SCHEDULER.RUN\_JOB(

&#x20;       JOB\_NAME => 'JOB\_DAILY\_LOAN\_MONITOR',

&#x20;       USE\_CURRENT\_SESSION => TRUE

&#x20;   );

END;

/

```



Check its execution history:



```sql

SELECT JOB\_NAME, STATUS, ACTUAL\_START\_DATE, RUN\_DURATION

FROM USER\_SCHEDULER\_JOB\_RUN\_DETAILS

WHERE JOB\_NAME = 'JOB\_DAILY\_LOAN\_MONITOR'

ORDER BY LOG\_DATE DESC;

```



\## 7. Test results



The monitoring procedure successfully generated 21 alerts from real loan application records.



The Scheduler job was enabled and manually executed. Its execution history returned:



`SUCCEEDED`



\## 8. Security



The innovation operates within the Oracle database and uses the existing database tables and PL/SQL business logic. Database access requires an authorized account with appropriate privileges.



The monitoring procedure does not replace the Phase VI triggers or bypass their restrictions.



No database passwords or connection secrets should be committed to GitHub.



\## 9. Screenshots



Store genuine screenshots from the working Oracle database in:



`innovation/screenshots/`



Recommended evidence:

\- Generated loan alerts.

\- Scheduler job enabled.

\- Scheduler execution status showing SUCCEEDED.



