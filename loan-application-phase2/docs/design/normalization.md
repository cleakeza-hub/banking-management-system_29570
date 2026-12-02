# Normalization: UNF to 3NF

Source: `data/raw/loan_applications_raw.csv` (712 rows, 41 columns). Every sample row below is a real row of that file, pulled by `scripts/build_normalization.py`. Up to the 2NF step the values are shown exactly as stored (mess included; fixing it is Phase IV work). The final 3NF tables show the target design with values already standardised on the displayed rows only.

The sample follows one applicant, **A0001**, who has 3 applications in the file; 3 of them are shown: 7562, 7216, 7311.

## Step 0: Entities found

| Raw structure | Becomes |
|---|---|
| Nested `applicant_*` columns (one person applies many times) | APPLICANT |
| Repeated `res_district` / `res_province` text | DISTRICT, PROVINCE |
| Nested `branch_*` columns | BRANCH (its district also lives in DISTRICT) |
| Nested `officer_*` columns | OFFICER |
| Nested `product_*` columns (rate and maximum term belong to the product) | LOAN_PRODUCT |
| Repeated `purpose` text | LOAN_PURPOSE |
| Repeated `status` text | APPLICATION_STATUS |
| Nested object `collateral_*` (only some applications have one) | COLLATERAL, with the lookup COLLATERAL_TYPE |
| List `guarantor1_*`, `guarantor2_*` | GUARANTOR |
| Many-to-many: an application has 0 to 2 guarantors and a guarantor can back several applications | APPLICATION_GUARANTOR (junction table) |
| The core event | LOAN_APPLICATION |

Result: **13 tables** (target was 5 or more).

## UNF: Unnormalised form
One record is one application. It carries a repeating group, the guarantors, spread over the column groups `guarantor1_*` and `guarantor2_*`: 236 applications have none, 279 have one and 197 have two. The wide row is shown in three parts only so it fits on the page; all three show the same 3 records.

| app_id | app_date | requested_amount | term_months | purpose | product_name | product_base_rate_pct | product_max_term_months | status | decision_date | approved_amount | rejection_reason ||---|---|---|---|---|---|---|---|---|---|---|---|| 7216 | 05 Aug 2026 | 110,000 | 12 | Medical | Salary Advance | 14.0 | 12 | Approved | 2026-08-25 | 80,000 | (empty) || 7311 | 2026-01-23 | 90000 | 6 | School fees | Salary Advance | 14.0 | 12 | Approved | 2026-02-05 | 70,000 | (empty) || 7562 | 22/02/2026 | 270,000 RWF | 12 | Medical | Salary Advance | 14.0 | 12 | Rejected | 2026-03-04 | (empty) | Low credit score || app_id | applicant_ref | applicant_name | applicant_birth_year | employment_type | res_district | res_province | branch_name | branch_district | officer_ref | officer_role | officer_branch ||---|---|---|---|---|---|---|---|---|---|---|---|| 7216 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Musanze | Musanze | E011 | Credit Analyst | Huye || 7311 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Rwamagana | Rwamagana | E020 | Credit Analyst | Rwamagana || 7562 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Huye | Huye | E010 | Loan Officer | Huye || app_id | collateral_type | collateral_value | guarantor1_ref | guarantor1_relationship | guarantor2_ref | guarantor2_relationship ||---|---|---|---|---|---|---|| 7216 | Salary Assignment | 110000 | (empty) | (empty) | (empty) | (empty) || 7311 | Savings Pledge | 220000 | G0028 | Employer | (empty) | (empty) || 7562 | None | (empty) | G0139 | Spouse | G0171 | Colleague |
**Problems:** the guarantor columns repeat (a third guarantor would need new columns, and applications without guarantors waste empty ones). The applicant, branch, officer and product details are copied onto every application.

## 1NF: First normal form
**Dependency removed: repeating group.** The `guarantor1_*` / `guarantor2_*` column groups become rows: one row per application per guarantor, every cell holds one value. An application with no guarantor keeps one row with the guarantor empty, so it is not lost (this empty row is only a placeholder in the 1NF working table; the final junction table has no row for it, because a key cannot be empty). Key: (`app_id`, `guarantor_ref`). The other application columns are carried along unchanged and are omitted below for width.

| app_id | guarantor_ref | applicant_ref | product_name | requested_amount | status | guarantor_name | relationship |
|---|---|---|---|---|---|---|---|
| 7216 | (empty) | A0001 | Salary Advance | 110,000 | Approved | (empty) | (empty) |
| 7311 | G0028 | A0001 | Salary Advance | 90000 | Approved | ANON_G028 | Employer |
| 7562 | G0139 | A0001 | Salary Advance | 270,000 RWF | Rejected | ANON_G139 | Spouse |
| 7562 | G0171 | A0001 | Salary Advance | 270,000 RWF | Rejected | ANON_G171 | Colleague |

On the full file 712 rows become 909 rows. The application's own columns are now repeated once per guarantor, which 2NF removes.

## 2NF: Second normal form
**Dependencies removed: partial dependencies** on the composite key (`app_id`, `guarantor_ref`).

- Application, applicant, branch, officer, product and collateral columns depend only on `app_id`, so they go to LOAN_APPLICATION (one row per application again).
- `guarantor_name` and `guarantor_phone` depend only on `guarantor_ref`, so they go to GUARANTOR.
- `relationship` (Parent, Spouse...) describes one guarantor for one application (the pair), so it goes to APPLICATION_GUARANTOR (`app_id`, `guarantor_ref`).

**LOAN_APPLICATION** (applicant, branch, officer, product and collateral columns are still attached; they leave in 3NF), shown in two halves

| app_id | app_date | requested_amount | term_months | purpose | product_name | product_base_rate_pct | product_max_term_months | status | decision_date | approved_amount | rejection_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7216 | 05 Aug 2026 | 110,000 | 12 | Medical | Salary Advance | 14.0 | 12 | Approved | 2026-08-25 | 80,000 | (empty) |
| 7311 | 2026-01-23 | 90000 | 6 | School fees | Salary Advance | 14.0 | 12 | Approved | 2026-02-05 | 70,000 | (empty) |
| 7562 | 22/02/2026 | 270,000 RWF | 12 | Medical | Salary Advance | 14.0 | 12 | Rejected | 2026-03-04 | (empty) | Low credit score |

| app_id | applicant_ref | applicant_name | applicant_birth_year | employment_type | res_district | res_province | branch_name | branch_district | officer_ref | officer_role | officer_branch | collateral_type | collateral_value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7216 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Musanze | Musanze | E011 | Credit Analyst | Huye | Salary Assignment | 110000 |
| 7311 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Rwamagana | Rwamagana | E020 | Credit Analyst | Rwamagana | Savings Pledge | 220000 |
| 7562 | A0001 | ANON_A001 | 1975 | Self-employed | Huye | Southern | Huye | Huye | E010 | Loan Officer | Huye | None | (empty) |

**GUARANTOR** (3 of 199 rows shown)

| guarantor_ref | guarantor_name | guarantor_phone |
|---|---|---|
| G0028 | ANON_G028 | 073XXXX37 |
| G0139 | ANON_G139 | 073XXXX13 |
| G0171 | ANON_G171 | 073XXXX56 |

**APPLICATION_GUARANTOR** (3 of 661 rows shown)

| app_id | guarantor_ref | relationship |
|---|---|---|
| 7311 | G0028 | Employer |
| 7562 | G0139 | Spouse |
| 7562 | G0171 | Colleague |

Remaining problem: the applicant's details, the branch and its district, the officer and the product's rate and maximum term are still repeated on every application that uses them (applicant A0001 appears 3 times).

## 3NF: Third normal form
**Dependencies removed: transitive dependencies** (a column that depends on another non-key column, not directly on `app_id`).

| Transitive chain | Split |
|---|---|
| `app_id -> applicant_ref -> applicant_name, phone, birth_year, employment_type` | Person facts depend on the applicant, not on the application, so they move to APPLICANT. |
| `applicant_ref -> res_district -> res_province` | District and province each depend on the one before: APPLICANT keeps a district FK, DISTRICT keeps a province FK, and "Butare" and "Huye" become one DISTRICT row. |
| `app_id -> branch_name -> branch_district -> branch_province` | The same chain for the branch: BRANCH holds a district FK to the same DISTRICT table. |
| `app_id -> officer_ref -> officer_name, officer_role, officer_branch` | Officer facts depend on the officer, so they move to OFFICER, which holds a branch FK. |
| `app_id -> product_name -> product_base_rate_pct, product_max_term_months` | Rate and maximum term depend on the product, so they move to LOAN_PRODUCT. The rate that was actually granted (`interest_rate_pct`) depends on the application and stays there. |
| `app_id -> purpose`, `app_id -> status` (repeated text with spelling variants) | Moved to the lookup tables LOAN_PURPOSE and APPLICATION_STATUS. |
| `app_id -> collateral_type, collateral_value` | The collateral is an optional nested object: it moves to COLLATERAL (key = `application_id`), so applications without collateral have no row instead of two empty cells. The text is a repeated value, so it goes to COLLATERAL_TYPE. The value "None" is no longer a type: it is the absence of a COLLATERAL row. |

Final tables. Keys are the surrogate ids Oracle will generate in Phase IV; natural keys (`applicant_ref`, `officer_ref`...) stay as UNIQUE columns. `application_id` keeps the source `app_id`. Rows linked to the sample appear first. Values that are not filled show NULL.

**PROVINCE** (3 of 5 rows shown)

| province_id | province_name |
|---|---|
| 1 | Eastern |
| 3 | Northern |
| 4 | Southern |

**DISTRICT** (3 of 12 rows shown)

| district_id | district_name | province_id |
|---|---|---|
| 4 | Huye | 4 |
| 7 | Musanze | 3 |
| 12 | Rwamagana | 1 |

**BRANCH** (3 of 8 rows shown)

| branch_id | branch_name | district_id |
|---|---|---|
| 1 | Huye | 4 |
| 4 | Musanze | 7 |
| 8 | Rwamagana | 12 |

**OFFICER** (3 of 24 rows shown)

| officer_id | officer_ref | full_name_anon | job_role | branch_id |
|---|---|---|---|---|
| 10 | E010 | ANON_EMP_10 | Loan Officer | 1 |
| 11 | E011 | ANON_EMP_11 | Credit Analyst | 1 |
| 20 | E020 | ANON_EMP_20 | Credit Analyst | 8 |

**APPLICANT** (3 of 271 rows shown)

| applicant_id | applicant_ref | full_name_anon | phone_masked | birth_year | employment_type | district_id |
|---|---|---|---|---|---|---|
| 1 | A0001 | ANON_A001 | 072XXXX45 | 1975 | Self-employed | 4 |
| 2 | A0002 | ANON_A002 | 072XXXX96 | 1994 | Salaried | 2 |
| 3 | A0003 | ANON_A003 | 072XXXX13 | 1965 | Self-employed | 4 |

**GUARANTOR** (3 of 199 rows shown)

| guarantor_id | guarantor_ref | full_name_anon | phone_masked |
|---|---|---|---|
| 32 | G0028 | ANON_G028 | 073XXXX37 |
| 139 | G0139 | ANON_G139 | 073XXXX13 |
| 171 | G0171 | ANON_G171 | 073XXXX56 |

**LOAN_PRODUCT** (3 of 6 rows shown)

| product_id | product_name | base_rate_pct | max_term_months |
|---|---|---|---|
| 5 | Salary Advance | 14 | 12 |
| 1 | Agri Loan | 12 | 24 |
| 2 | Business Loan | 18 | 36 |

**LOAN_PURPOSE** (3 of 8 rows shown)

| purpose_id | purpose_name |
|---|---|
| 6 | Medical |
| 7 | School fees |
| 1 | Business expansion |

**APPLICATION_STATUS** (3 of 4 rows shown)

| status_id | status_name |
|---|---|
| 1 | Approved |
| 3 | Rejected |
| 2 | Pending |

**COLLATERAL_TYPE** (3 of 4 rows shown)

| collateral_type_id | type_name |
|---|---|
| 2 | Salary Assignment |
| 3 | Savings Pledge |
| 1 | Land Title |

**LOAN_APPLICATION** (3 of 700 rows shown)

| application_id | app_date | requested_amount | term_months | channel | decision_date | approved_amount | interest_rate_pct | credit_score | applicant_id | product_id | purpose_id | status_id | branch_id | officer_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7216 | 2026-08-05 | 110000 | 12 | Branch | 2026-08-25 | 80000 | 14.5 | 523 | 1 | 5 | 6 | 1 | 4 | 11 |
| 7311 | 2026-01-23 | 90000 | 6 | Agent | 2026-02-05 | 70000 | 14 | 530 | 1 | 5 | 7 | 1 | 8 | 20 |
| 7562 | 2026-02-22 | 270000 | 12 | Branch | 2026-03-04 | NULL | NULL | 493 | 1 | 5 | 6 | 3 | 1 | 10 |

**COLLATERAL** (3 of 385 rows shown)

| application_id | collateral_type_id | collateral_value |
|---|---|---|
| 7216 | 2 | 110000 |
| 7311 | 3 | 220000 |
| 7002 | 2 | 620000 |

**APPLICATION_GUARANTOR** (3 of 661 rows shown)

| application_id | guarantor_id | relationship |
|---|---|---|
| 7311 | 32 | Employer |
| 7562 | 139 | Spouse |
| 7562 | 171 | Colleague |

(LOAN_APPLICATION is shown without `rejection_reason`, `declared_income` and `existing_debt` for width; they are unchanged.)

Every non-key column now depends on the key, the whole key, and nothing but the key.

## Design check (dry run)
`scripts/build_normalization.py` loads the 712 raw rows into these 13 tables in memory (after removing 12 exact duplicates and standardising values). Every required foreign key resolves. Row counts: PROVINCE 5, DISTRICT 12, BRANCH 8, OFFICER 24, APPLICANT 271, GUARANTOR 199, LOAN_PRODUCT 6, LOAN_PURPOSE 8, APPLICATION_STATUS 4, COLLATERAL_TYPE 4, LOAN_APPLICATION 700, COLLATERAL 385, APPLICATION_GUARANTOR 661. This is a throw-away check of the design, not the Phase IV load.

## Design decisions to defend in class
- **Optional foreign keys.** `branch_id` (5 raw rows have no branch), `officer_id` (pending applications may not be assigned yet) and the decision columns are optional in LOAN_APPLICATION.
- **Branch and residence share one DISTRICT table.** Both chains end in district and province, so there is one source of truth for district names.
- **Applicants and guarantors are separate tables.** Apart from the 4 self-guarantee rows, their references never overlap (A... against G...). Those rows are a data problem to flag in Phase IV, not a reason to merge the tables.
- **`interest_rate_pct` stays in LOAN_APPLICATION** because it is the granted rate for this application, while the product's `base_rate_pct` is the starting rate.
- **`credit_score`, `declared_income` and `existing_debt` stay in LOAN_APPLICATION** because they were true on the day of the application; the same applicant has different values later.
- **`channel`, `rejection_reason` and `employment_type` stay as plain columns** (small domains); they could become lookup tables if the lender needs to maintain them.

