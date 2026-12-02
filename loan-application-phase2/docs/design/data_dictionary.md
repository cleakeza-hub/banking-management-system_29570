# Data Dictionary (logical model)

Logical design only: no Oracle data types or sizes yet (added in Phase IV).
Key: PK = primary key, FK = foreign key. Required = NOT NULL in the design. Unique = no two rows share a value. References = the table and column a foreign key points to.

![ERD](erd.png)

## Relationships (crow's-foot notation)

Read as: each child row has ... parent row(s); each parent row has ... child row(s). Optional means the foreign key may be NULL.

| Parent | Child | Foreign key (in child) | Label | Each child has | Each parent has |
|---|---|---|---|---|---|
| PROVINCE | DISTRICT | DISTRICT.province_id | contains | exactly one province | zero or many district row(s) |
| DISTRICT | BRANCH | BRANCH.district_id | locates | exactly one district | zero or many branch row(s) |
| DISTRICT | APPLICANT | APPLICANT.district_id | home of | exactly one district | zero or many applicant row(s) |
| BRANCH | OFFICER | OFFICER.branch_id | employs | exactly one branch | zero or many officer row(s) |
| BRANCH | LOAN_APPLICATION | LOAN_APPLICATION.branch_id | receives | zero or one branch | zero or many loan application row(s) |
| OFFICER | LOAN_APPLICATION | LOAN_APPLICATION.officer_id | handles | zero or one officer | zero or many loan application row(s) |
| APPLICANT | LOAN_APPLICATION | LOAN_APPLICATION.applicant_id | submits | exactly one applicant | zero or many loan application row(s) |
| LOAN_PRODUCT | LOAN_APPLICATION | LOAN_APPLICATION.product_id | applied under | exactly one loan product | zero or many loan application row(s) |
| LOAN_PURPOSE | LOAN_APPLICATION | LOAN_APPLICATION.purpose_id | states | exactly one loan purpose | zero or many loan application row(s) |
| APPLICATION_STATUS | LOAN_APPLICATION | LOAN_APPLICATION.status_id | describes | exactly one application status | zero or many loan application row(s) |
| LOAN_APPLICATION | COLLATERAL | COLLATERAL.application_id | secured by | exactly one loan application | zero or one collateral row(s) |
| COLLATERAL_TYPE | COLLATERAL | COLLATERAL.collateral_type_id | classifies | exactly one collateral type | zero or many collateral row(s) |
| LOAN_APPLICATION | APPLICATION_GUARANTOR | APPLICATION_GUARANTOR.application_id | backed by | exactly one loan application | zero or many application guarantor row(s) |
| GUARANTOR | APPLICATION_GUARANTOR | APPLICATION_GUARANTOR.guarantor_id | guarantees | exactly one guarantor | zero or many application guarantor row(s) |

APPLICATION_GUARANTOR is the junction table that resolves the many-to-many relationship between LOAN_APPLICATION and GUARANTOR (an application has 0 to 2 guarantors in the data; a guarantor can back several applications). COLLATERAL is a one-to-zero-or-one child of LOAN_APPLICATION: its primary key is also its foreign key. DISTRICT is referenced twice (by BRANCH and by APPLICANT) so the district names live in one place.

## PROVINCE

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| province_id | PK |  | Yes | Yes | Surrogate identifier of the province |
| province_name |  |  | Yes | Yes | Province name (Kigali City, Southern, Northern, Eastern, Western) |

## DISTRICT

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| district_id | PK |  | Yes | Yes | Surrogate identifier of the district |
| district_name |  |  | Yes | Yes | Official district name (one row per real district, no spelling variants) |
| province_id | FK | PROVINCE.province_id | Yes | No | Province the district belongs to |

## BRANCH

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| branch_id | PK |  | Yes | Yes | Surrogate identifier of the branch |
| branch_name |  |  | Yes | Yes | Name of the lender's branch |
| district_id | FK | DISTRICT.district_id | Yes | No | District where the branch is located |

## OFFICER

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| officer_id | PK |  | Yes | Yes | Surrogate identifier of the officer |
| officer_ref |  |  | Yes | Yes | Anonymised officer reference from the source (e.g. E010) |
| full_name_anon |  |  | No | No | Anonymised officer name (ANON_EMP_nn) |
| job_role |  |  | Yes | No | Loan Officer, Credit Analyst or Branch Manager |
| branch_id | FK | BRANCH.branch_id | Yes | No | Branch where the officer works |

## APPLICANT

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| applicant_id | PK |  | Yes | Yes | Surrogate identifier of the applicant |
| applicant_ref |  |  | Yes | Yes | Anonymised applicant reference from the source (e.g. A0001) |
| full_name_anon |  |  | No | No | Anonymised applicant name (ANON_Annn) |
| phone_masked |  |  | No | No | Masked phone number (e.g. 072XXXX45) |
| birth_year |  |  | Yes | No | Year of birth (year only, to limit personal data) |
| employment_type |  |  | Yes | No | Salaried, Self-employed, Farmer, Student or Unemployed |
| district_id | FK | DISTRICT.district_id | Yes | No | District where the applicant lives |

## GUARANTOR

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| guarantor_id | PK |  | Yes | Yes | Surrogate identifier of the guarantor |
| guarantor_ref |  |  | Yes | Yes | Anonymised guarantor reference from the source (e.g. G0028) |
| full_name_anon |  |  | No | No | Anonymised guarantor name (ANON_Gnnn) |
| phone_masked |  |  | No | No | Masked phone number |

## LOAN_PRODUCT

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| product_id | PK |  | Yes | Yes | Surrogate identifier of the loan product |
| product_name |  |  | Yes | Yes | Salary Advance, Business Loan, Agri Loan, School Fees Loan, Home Improvement Loan or Emergency Micro-loan |
| base_rate_pct |  |  | Yes | No | Starting yearly interest rate of the product, in percent (number, no % sign) |
| max_term_months |  |  | Yes | No | Longest repayment period the product allows, in months |

## LOAN_PURPOSE

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| purpose_id | PK |  | Yes | Yes | Surrogate identifier of the purpose |
| purpose_name |  |  | Yes | Yes | Why the money is needed (e.g. School fees, Farming inputs) |

## APPLICATION_STATUS

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| status_id | PK |  | Yes | Yes | Surrogate identifier of the status |
| status_name |  |  | Yes | Yes | Approved, Rejected, Pending or Withdrawn |

## COLLATERAL_TYPE

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| collateral_type_id | PK |  | Yes | Yes | Surrogate identifier of the collateral type |
| type_name |  |  | Yes | Yes | Land Title, Vehicle Logbook, Salary Assignment or Savings Pledge ("None" = no COLLATERAL row) |

## LOAN_APPLICATION

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| application_id | PK |  | Yes | Yes | Application number (the source app_id) |
| app_date |  |  | Yes | No | Date the application was submitted |
| requested_amount |  |  | Yes | No | Amount the applicant asks for, in RWF |
| term_months |  |  | Yes | No | Requested repayment period in months |
| channel |  |  | No | No | Branch, Mobile App, Agent, USSD or Online (optional: some raw rows have none) |
| decision_date |  |  | No | No | Date the decision was made; empty while pending or withdrawn |
| approved_amount |  |  | No | No | Amount granted, in RWF; only for approved applications |
| interest_rate_pct |  |  | No | No | Yearly rate granted, in percent; only for approved applications |
| rejection_reason |  |  | No | No | Why the application was rejected; only for rejected applications |
| declared_income |  |  | Yes | No | Monthly income declared on the application, in RWF |
| existing_debt |  |  | Yes | No | Debt the applicant already had, in RWF (0 if none) |
| credit_score |  |  | No | No | Credit score on the application day, 300 to 850 (empty = no credit history) |
| applicant_id | FK | APPLICANT.applicant_id | Yes | No | Applicant who submitted it |
| product_id | FK | LOAN_PRODUCT.product_id | Yes | No | Loan product applied for |
| purpose_id | FK | LOAN_PURPOSE.purpose_id | Yes | No | Purpose of the loan |
| status_id | FK | APPLICATION_STATUS.status_id | Yes | No | Current status of the application |
| branch_id | FK | BRANCH.branch_id | No | No | Branch where it was submitted (optional: some raw rows have none) |
| officer_id | FK | OFFICER.officer_id | No | No | Officer handling it (optional: pending applications may be unassigned) |

## COLLATERAL

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| application_id | PK,FK | LOAN_APPLICATION.application_id | Yes | Yes | Application the collateral secures (at most one collateral per application) |
| collateral_type_id | FK | COLLATERAL_TYPE.collateral_type_id | Yes | No | Kind of collateral |
| collateral_value |  |  | Yes | No | Estimated value of the collateral, in RWF |

## APPLICATION_GUARANTOR

| Column | Key | References | Required | Unique | Meaning |
|---|---|---|---|---|---|
| application_id | PK,FK | LOAN_APPLICATION.application_id | Yes | No | Application that is guaranteed (part of the composite key) |
| guarantor_id | PK,FK | GUARANTOR.guarantor_id | Yes | No | Guarantor who backs it (part of the composite key) |
| relationship |  |  | Yes | No | How the guarantor knows the applicant (Parent, Spouse, Sibling, Colleague, Friend, Employer) |

## Field mapping and Phase IV cleaning checklist

All 41 raw columns, their target, and the conversion each needs. Counts come from `data/dataset_card.md` (the quality report).

| Raw field | Target table.column | Conversion / cleaning (Phase IV) |
|---|---|---|
| app_id | LOAN_APPLICATION.application_id | text to NUMBER; remove 12 exact duplicate rows first |
| app_date | LOAN_APPLICATION.app_date | 3 text formats to DATE (treat dd/mm/yyyy as day-first); decide what to do with 21 empty dates |
| requested_amount | LOAN_APPLICATION.requested_amount | strip commas and ' RWF', text to NUMBER |
| term_months | LOAN_APPLICATION.term_months | text to NUMBER; 6 rows exceed the product maximum: flag or correct |
| purpose | LOAN_PURPOSE.purpose_name (via purpose_id) | trim, standardise case (22 spellings to 8) |
| product_name | LOAN_PRODUCT.product_name (via product_id) | trim trailing spaces (6 products; the raw column shows 12 values) |
| product_base_rate_pct | LOAN_PRODUCT.base_rate_pct | remove the % sign, text to NUMBER; one value per product |
| product_max_term_months | LOAN_PRODUCT.max_term_months | text to NUMBER; one value per product |
| channel | LOAN_APPLICATION.channel | trim, standardise case and spelling; 10 empty stay NULL |
| status | APPLICATION_STATUS.status_name (via status_id) | standardise case; map 'Declined' to Rejected (13 spellings to 4) |
| decision_date | LOAN_APPLICATION.decision_date | text to DATE; 5 rows are earlier than app_date; 3 pending rows already have one |
| approved_amount | LOAN_APPLICATION.approved_amount | strip commas and ' RWF', text to NUMBER; 5 rows exceed the requested amount; pending rows must be NULL |
| interest_rate_pct | LOAN_APPLICATION.interest_rate_pct | remove the % sign, text to NUMBER |
| rejection_reason | LOAN_APPLICATION.rejection_reason | empty to NULL; 6 rejected rows have no reason: decide |
| declared_income | LOAN_APPLICATION.declared_income | strip commas and ' RWF', text to NUMBER |
| existing_debt | LOAN_APPLICATION.existing_debt | strip commas and ' RWF', text to NUMBER |
| credit_score | LOAN_APPLICATION.credit_score | text to NUMBER; 42 empty stay NULL (no credit history) |
| applicant_ref | APPLICANT.applicant_ref (and LOAN_APPLICATION.applicant_id) | one APPLICANT row per distinct value (271) |
| applicant_name | APPLICANT.full_name_anon | none (already anonymised) |
| applicant_phone | APPLICANT.phone_masked | none (already masked) |
| applicant_birth_year | APPLICANT.birth_year | text to NUMBER; 6 applications are by applicants under 18: flag |
| employment_type | APPLICANT.employment_type | standardise case (5 values; the raw column shows 15 spellings) |
| res_district | DISTRICT.district_name (via APPLICANT.district_id) | trim, fix case, map Butare/Ruhengeri/Gisenyi/Gitarama/Byumba/Cyangugu to the current names (23 spellings to 12) |
| res_province | PROVINCE.province_name (via DISTRICT.province_id) | none (consistent); one province per district |
| branch_name | BRANCH.branch_name (and LOAN_APPLICATION.branch_id) | 5 empty rows stay NULL (optional foreign key) |
| branch_district | DISTRICT.district_name (via BRANCH.district_id) | same standardisation as res_district (17 spellings to 8) |
| branch_province | PROVINCE.province_name | none; empty on the same rows as branch_name |
| officer_ref | OFFICER.officer_ref (and LOAN_APPLICATION.officer_id) | one OFFICER row per distinct value (24); 58 empty stay NULL |
| officer_name | OFFICER.full_name_anon | none (already anonymised) |
| officer_role | OFFICER.job_role | none |
| officer_branch | OFFICER.branch_id | look up the branch id (not the same fact as the application's branch: 88 applications are handled by another branch's officer) |
| collateral_type | COLLATERAL_TYPE.type_name (via COLLATERAL.collateral_type_id) | 'None' means no COLLATERAL row (321); trim |
| collateral_value | COLLATERAL.collateral_value | strip commas and ' RWF', text to NUMBER |
| guarantor1_ref / guarantor2_ref | GUARANTOR.guarantor_ref and APPLICATION_GUARANTOR.guarantor_id | unpivot the two column groups into rows; skip empty groups; 4 rows list the applicant as guarantor: flag |
| guarantor1_name / guarantor2_name | GUARANTOR.full_name_anon | none (already anonymised) |
| guarantor1_phone / guarantor2_phone | GUARANTOR.phone_masked | none (already masked) |
| guarantor1_relationship / guarantor2_relationship | APPLICATION_GUARANTOR.relationship | none |

Loading note: load the CSV into a staging table first, remove the duplicates, then fill the tables parents first (PROVINCE, DISTRICT, BRANCH, OFFICER, APPLICANT, GUARANTOR, the lookups) and children last (LOAN_APPLICATION, COLLATERAL, APPLICATION_GUARANTOR).

