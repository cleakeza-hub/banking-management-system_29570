"""Builds docs/design/erd.png and docs/design/data_dictionary.md from ONE schema definition,
so the picture and the dictionary can never disagree. Counts in the cleaning checklist come from
qc_metrics.py (the data itself). Needs Graphviz (`dot`)."""
import subprocess
from qc_metrics import compute

_, Q = compute()
f = lambda k: f"{Q[k]:,}"

# column: (name, key, required, unique, meaning)   key in {"PK","FK","PK,FK",""}
T = {
 "PROVINCE": [
  ("province_id", "PK", "Yes", "Yes", "Surrogate identifier of the province"),
  ("province_name", "", "Yes", "Yes", "Province name (Kigali City, Southern, Northern, Eastern, Western)")],
 "DISTRICT": [
  ("district_id", "PK", "Yes", "Yes", "Surrogate identifier of the district"),
  ("district_name", "", "Yes", "Yes", "Official district name (one row per real district, no spelling variants)"),
  ("province_id", "FK", "Yes", "No", "Province the district belongs to")],
 "BRANCH": [
  ("branch_id", "PK", "Yes", "Yes", "Surrogate identifier of the branch"),
  ("branch_name", "", "Yes", "Yes", "Name of the lender's branch"),
  ("district_id", "FK", "Yes", "No", "District where the branch is located")],
 "OFFICER": [
  ("officer_id", "PK", "Yes", "Yes", "Surrogate identifier of the officer"),
  ("officer_ref", "", "Yes", "Yes", "Anonymised officer reference from the source (e.g. E010)"),
  ("full_name_anon", "", "No", "No", "Anonymised officer name (ANON_EMP_nn)"),
  ("job_role", "", "Yes", "No", "Loan Officer, Credit Analyst or Branch Manager"),
  ("branch_id", "FK", "Yes", "No", "Branch where the officer works")],
 "APPLICANT": [
  ("applicant_id", "PK", "Yes", "Yes", "Surrogate identifier of the applicant"),
  ("applicant_ref", "", "Yes", "Yes", "Anonymised applicant reference from the source (e.g. A0001)"),
  ("full_name_anon", "", "No", "No", "Anonymised applicant name (ANON_Annn)"),
  ("phone_masked", "", "No", "No", "Masked phone number (e.g. 072XXXX45)"),
  ("birth_year", "", "Yes", "No", "Year of birth (year only, to limit personal data)"),
  ("employment_type", "", "Yes", "No", "Salaried, Self-employed, Farmer, Student or Unemployed"),
  ("district_id", "FK", "Yes", "No", "District where the applicant lives")],
 "GUARANTOR": [
  ("guarantor_id", "PK", "Yes", "Yes", "Surrogate identifier of the guarantor"),
  ("guarantor_ref", "", "Yes", "Yes", "Anonymised guarantor reference from the source (e.g. G0028)"),
  ("full_name_anon", "", "No", "No", "Anonymised guarantor name (ANON_Gnnn)"),
  ("phone_masked", "", "No", "No", "Masked phone number")],
 "LOAN_PRODUCT": [
  ("product_id", "PK", "Yes", "Yes", "Surrogate identifier of the loan product"),
  ("product_name", "", "Yes", "Yes", "Salary Advance, Business Loan, Agri Loan, School Fees Loan, Home Improvement Loan or Emergency Micro-loan"),
  ("base_rate_pct", "", "Yes", "No", "Starting yearly interest rate of the product, in percent (number, no % sign)"),
  ("max_term_months", "", "Yes", "No", "Longest repayment period the product allows, in months")],
 "LOAN_PURPOSE": [
  ("purpose_id", "PK", "Yes", "Yes", "Surrogate identifier of the purpose"),
  ("purpose_name", "", "Yes", "Yes", "Why the money is needed (e.g. School fees, Farming inputs)")],
 "APPLICATION_STATUS": [
  ("status_id", "PK", "Yes", "Yes", "Surrogate identifier of the status"),
  ("status_name", "", "Yes", "Yes", "Approved, Rejected, Pending or Withdrawn")],
 "COLLATERAL_TYPE": [
  ("collateral_type_id", "PK", "Yes", "Yes", "Surrogate identifier of the collateral type"),
  ("type_name", "", "Yes", "Yes", "Land Title, Vehicle Logbook, Salary Assignment or Savings Pledge (\"None\" = no COLLATERAL row)")],
 "LOAN_APPLICATION": [
  ("application_id", "PK", "Yes", "Yes", "Application number (the source app_id)"),
  ("app_date", "", "Yes", "No", "Date the application was submitted"),
  ("requested_amount", "", "Yes", "No", "Amount the applicant asks for, in RWF"),
  ("term_months", "", "Yes", "No", "Requested repayment period in months"),
  ("channel", "", "No", "No", "Branch, Mobile App, Agent, USSD or Online (optional: some raw rows have none)"),
  ("decision_date", "", "No", "No", "Date the decision was made; empty while pending or withdrawn"),
  ("approved_amount", "", "No", "No", "Amount granted, in RWF; only for approved applications"),
  ("interest_rate_pct", "", "No", "No", "Yearly rate granted, in percent; only for approved applications"),
  ("rejection_reason", "", "No", "No", "Why the application was rejected; only for rejected applications"),
  ("declared_income", "", "Yes", "No", "Monthly income declared on the application, in RWF"),
  ("existing_debt", "", "Yes", "No", "Debt the applicant already had, in RWF (0 if none)"),
  ("credit_score", "", "No", "No", "Credit score on the application day, 300 to 850 (empty = no credit history)"),
  ("applicant_id", "FK", "Yes", "No", "Applicant who submitted it"),
  ("product_id", "FK", "Yes", "No", "Loan product applied for"),
  ("purpose_id", "FK", "Yes", "No", "Purpose of the loan"),
  ("status_id", "FK", "Yes", "No", "Current status of the application"),
  ("branch_id", "FK", "No", "No", "Branch where it was submitted (optional: some raw rows have none)"),
  ("officer_id", "FK", "No", "No", "Officer handling it (optional: pending applications may be unassigned)")],
 "COLLATERAL": [
  ("application_id", "PK,FK", "Yes", "Yes", "Application the collateral secures (at most one collateral per application)"),
  ("collateral_type_id", "FK", "Yes", "No", "Kind of collateral"),
  ("collateral_value", "", "Yes", "No", "Estimated value of the collateral, in RWF")],
 "APPLICATION_GUARANTOR": [
  ("application_id", "PK,FK", "Yes", "No", "Application that is guaranteed (part of the composite key)"),
  ("guarantor_id", "PK,FK", "Yes", "No", "Guarantor who backs it (part of the composite key)"),
  ("relationship", "", "Yes", "No", "How the guarantor knows the applicant (Parent, Spouse, Sibling, Colleague, Friend, Employer)")],
}
FKREF = {("DISTRICT", "province_id"): "PROVINCE.province_id", ("BRANCH", "district_id"): "DISTRICT.district_id",
         ("OFFICER", "branch_id"): "BRANCH.branch_id", ("APPLICANT", "district_id"): "DISTRICT.district_id",
         ("LOAN_APPLICATION", "applicant_id"): "APPLICANT.applicant_id", ("LOAN_APPLICATION", "product_id"): "LOAN_PRODUCT.product_id",
         ("LOAN_APPLICATION", "purpose_id"): "LOAN_PURPOSE.purpose_id", ("LOAN_APPLICATION", "status_id"): "APPLICATION_STATUS.status_id",
         ("LOAN_APPLICATION", "branch_id"): "BRANCH.branch_id", ("LOAN_APPLICATION", "officer_id"): "OFFICER.officer_id",
         ("COLLATERAL", "application_id"): "LOAN_APPLICATION.application_id", ("COLLATERAL", "collateral_type_id"): "COLLATERAL_TYPE.collateral_type_id",
         ("APPLICATION_GUARANTOR", "application_id"): "LOAN_APPLICATION.application_id",
         ("APPLICATION_GUARANTOR", "guarantor_id"): "GUARANTOR.guarantor_id"}

# parent, child, parent_end, child_end, label, FK column in the child   (tee = one, crow = many, odot = optional)
REL = [
 ("PROVINCE", "DISTRICT", "teetee", "crowodot", "contains", "province_id"),
 ("DISTRICT", "BRANCH", "teetee", "crowodot", "locates", "district_id"),
 ("DISTRICT", "APPLICANT", "teetee", "crowodot", "home of", "district_id"),
 ("BRANCH", "OFFICER", "teetee", "crowodot", "employs", "branch_id"),
 ("BRANCH", "LOAN_APPLICATION", "teeodot", "crowodot", "receives", "branch_id"),
 ("OFFICER", "LOAN_APPLICATION", "teeodot", "crowodot", "handles", "officer_id"),
 ("APPLICANT", "LOAN_APPLICATION", "teetee", "crowodot", "submits", "applicant_id"),
 ("LOAN_PRODUCT", "LOAN_APPLICATION", "teetee", "crowodot", "applied under", "product_id"),
 ("LOAN_PURPOSE", "LOAN_APPLICATION", "teetee", "crowodot", "states", "purpose_id"),
 ("APPLICATION_STATUS", "LOAN_APPLICATION", "teetee", "crowodot", "describes", "status_id"),
 ("LOAN_APPLICATION", "COLLATERAL", "teetee", "teeodot", "secured by", "application_id"),
 ("COLLATERAL_TYPE", "COLLATERAL", "teetee", "crowodot", "classifies", "collateral_type_id"),
 ("LOAN_APPLICATION", "APPLICATION_GUARANTOR", "teetee", "crowodot", "backed by", "application_id"),
 ("GUARANTOR", "APPLICATION_GUARANTOR", "teetee", "crowodot", "guarantees", "guarantor_id"),
]
CARD = {"teetee": "exactly one", "teeodot": "zero or one", "crowodot": "zero or many", "crowtee": "one or many"}

# ---------------- ERD ----------------
dot = ['digraph ERD { rankdir=LR; nodesep=0.45; ranksep=1.2; dpi=130;',
       'node [shape=plain fontname="Helvetica" fontsize=11]; edge [fontname="Helvetica" fontsize=9 dir=both];']
for t, cols in T.items():
    rows = "".join(f'<TR><TD ALIGN="LEFT">{"<B>" if "PK" in c[1] else ""}{c[0]}{"</B>" if "PK" in c[1] else ""}</TD><TD>{c[1]}</TD></TR>' for c in cols)
    dot.append(f'{t} [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3">'
               f'<TR><TD COLSPAN="2" BGCOLOR="#cfe2f3"><B>{t}</B></TD></TR>{rows}</TABLE>>];')
for p, c, pe, ce, lab, fk in REL:
    dot.append(f'{p} -> {c} [arrowtail={pe} arrowhead={ce} label="{lab}"];')
dot.append("}")
open("docs/design/erd.dot", "w").write("\n".join(dot))
subprocess.run(["dot", "-Tpng", "docs/design/erd.dot", "-o", "docs/design/erd.png"], check=True)

# ---------------- data dictionary ----------------
nm = lambda x: x.lower().replace("_", " ")
out = ["# Data Dictionary (logical model)", "",
       "Logical design only: no Oracle data types or sizes yet (added in Phase IV).",
       "Key: PK = primary key, FK = foreign key. Required = NOT NULL in the design. Unique = no two rows share a value. "
       "References = the table and column a foreign key points to.", "",
       "![ERD](erd.png)", "", "## Relationships (crow's-foot notation)", "",
       "Read as: each child row has ... parent row(s); each parent row has ... child row(s). Optional means the foreign key may be NULL.", "",
       "| Parent | Child | Foreign key (in child) | Label | Each child has | Each parent has |", "|---|---|---|---|---|---|"]
for p, c, pe, ce, lab, fk in REL:
    out.append(f"| {p} | {c} | {c}.{fk} | {lab} | {CARD[pe]} {nm(p)} | {CARD[ce]} {nm(c)} row(s) |")
out += ["", "APPLICATION_GUARANTOR is the junction table that resolves the many-to-many relationship between LOAN_APPLICATION and GUARANTOR "
        "(an application has 0 to 2 guarantors in the data; a guarantor can back several applications). COLLATERAL is a one-to-zero-or-one "
        "child of LOAN_APPLICATION: its primary key is also its foreign key. DISTRICT is referenced twice (by BRANCH and by APPLICANT) so the "
        "district names live in one place.", ""]
for t, cols in T.items():
    out += [f"## {t}", "", "| Column | Key | References | Required | Unique | Meaning |", "|---|---|---|---|---|---|"]
    out += [f"| {n} | {k} | {FKREF.get((t, n), '')} | {r} | {u} | {m} |" for n, k, r, u, m in cols]
    out.append("")

out += ["## Field mapping and Phase IV cleaning checklist", "",
        "All 41 raw columns, their target, and the conversion each needs. Counts come from `data/dataset_card.md` (the quality report).", "",
        "| Raw field | Target table.column | Conversion / cleaning (Phase IV) |", "|---|---|---|",
        f"| app_id | LOAN_APPLICATION.application_id | text to NUMBER; remove {f('dups')} exact duplicate rows first |",
        f"| app_date | LOAN_APPLICATION.app_date | 3 text formats to DATE (treat dd/mm/yyyy as day-first); decide what to do with {f('empty_app_date')} empty dates |",
        "| requested_amount | LOAN_APPLICATION.requested_amount | strip commas and ' RWF', text to NUMBER |",
        f"| term_months | LOAN_APPLICATION.term_months | text to NUMBER; {f('term_over')} rows exceed the product maximum: flag or correct |",
        f"| purpose | LOAN_PURPOSE.purpose_name (via purpose_id) | trim, standardise case ({f('purp_sp')} spellings to 8) |",
        f"| product_name | LOAN_PRODUCT.product_name (via product_id) | trim trailing spaces (6 products; the raw column shows {f('prod_sp')} values) |",
        "| product_base_rate_pct | LOAN_PRODUCT.base_rate_pct | remove the % sign, text to NUMBER; one value per product |",
        "| product_max_term_months | LOAN_PRODUCT.max_term_months | text to NUMBER; one value per product |",
        f"| channel | LOAN_APPLICATION.channel | trim, standardise case and spelling; {f('empty_channel')} empty stay NULL |",
        f"| status | APPLICATION_STATUS.status_name (via status_id) | standardise case; map 'Declined' to Rejected ({f('status_sp')} spellings to 4) |",
        f"| decision_date | LOAN_APPLICATION.decision_date | text to DATE; {f('dec_before')} rows are earlier than app_date; {f('pend_dec')} pending rows already have one |",
        f"| approved_amount | LOAN_APPLICATION.approved_amount | strip commas and ' RWF', text to NUMBER; {f('appr_over')} rows exceed the requested amount; pending rows must be NULL |",
        "| interest_rate_pct | LOAN_APPLICATION.interest_rate_pct | remove the % sign, text to NUMBER |",
        f"| rejection_reason | LOAN_APPLICATION.rejection_reason | empty to NULL; {f('rej_no_reason')} rejected rows have no reason: decide |",
        "| declared_income | LOAN_APPLICATION.declared_income | strip commas and ' RWF', text to NUMBER |",
        "| existing_debt | LOAN_APPLICATION.existing_debt | strip commas and ' RWF', text to NUMBER |",
        f"| credit_score | LOAN_APPLICATION.credit_score | text to NUMBER; {f('empty_credit_score')} empty stay NULL (no credit history) |",
        f"| applicant_ref | APPLICANT.applicant_ref (and LOAN_APPLICATION.applicant_id) | one APPLICANT row per distinct value ({f('n_applicants')}) |",
        "| applicant_name | APPLICANT.full_name_anon | none (already anonymised) |",
        "| applicant_phone | APPLICANT.phone_masked | none (already masked) |",
        f"| applicant_birth_year | APPLICANT.birth_year | text to NUMBER; {f('minors')} applications are by applicants under 18: flag |",
        f"| employment_type | APPLICANT.employment_type | standardise case (5 values; the raw column shows {Q['emp_sp']} spellings) |",
        f"| res_district | DISTRICT.district_name (via APPLICANT.district_id) | trim, fix case, map Butare/Ruhengeri/Gisenyi/Gitarama/Byumba/Cyangugu to the current names ({f('res_dist')} spellings to 12) |",
        "| res_province | PROVINCE.province_name (via DISTRICT.province_id) | none (consistent); one province per district |",
        f"| branch_name | BRANCH.branch_name (and LOAN_APPLICATION.branch_id) | {f('empty_branch')} empty rows stay NULL (optional foreign key) |",
        f"| branch_district | DISTRICT.district_name (via BRANCH.district_id) | same standardisation as res_district ({f('br_dist')} spellings to 8) |",
        "| branch_province | PROVINCE.province_name | none; empty on the same rows as branch_name |",
        f"| officer_ref | OFFICER.officer_ref (and LOAN_APPLICATION.officer_id) | one OFFICER row per distinct value ({f('n_officers')}); {f('no_officer')} empty stay NULL |",
        "| officer_name | OFFICER.full_name_anon | none (already anonymised) |",
        "| officer_role | OFFICER.job_role | none |",
        f"| officer_branch | OFFICER.branch_id | look up the branch id (not the same fact as the application's branch: {f('off_other_branch')} applications are handled by another branch's officer) |",
        f"| collateral_type | COLLATERAL_TYPE.type_name (via COLLATERAL.collateral_type_id) | 'None' means no COLLATERAL row ({f('no_collateral_val')}); trim |",
        "| collateral_value | COLLATERAL.collateral_value | strip commas and ' RWF', text to NUMBER |",
        f"| guarantor1_ref / guarantor2_ref | GUARANTOR.guarantor_ref and APPLICATION_GUARANTOR.guarantor_id | unpivot the two column groups into rows; skip empty groups; {f('self_g')} rows list the applicant as guarantor: flag |",
        "| guarantor1_name / guarantor2_name | GUARANTOR.full_name_anon | none (already anonymised) |",
        "| guarantor1_phone / guarantor2_phone | GUARANTOR.phone_masked | none (already masked) |",
        "| guarantor1_relationship / guarantor2_relationship | APPLICATION_GUARANTOR.relationship | none |", "",
        "Loading note: load the CSV into a staging table first, remove the duplicates, then fill the tables parents first "
        "(PROVINCE, DISTRICT, BRANCH, OFFICER, APPLICANT, GUARANTOR, the lookups) and children last "
        "(LOAN_APPLICATION, COLLATERAL, APPLICATION_GUARANTOR).", ""]
open("docs/design/data_dictionary.md", "w").write("\n".join(out))
print("done")
