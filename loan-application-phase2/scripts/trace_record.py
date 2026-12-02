"""In-class demo: pick one raw application and show where every value ends up in the 3NF tables.
Usage:  python scripts/trace_record.py 7562        (any app_id in the file)
Reads the raw CSV only; nothing is modified."""
import csv
import sys

RAW = "data/raw/loan_applications_raw.csv"
app = sys.argv[1] if len(sys.argv) > 1 else "7562"
with open(RAW, newline="", encoding="utf-8") as f:
    hit = [r for r in csv.DictReader(f) if r["app_id"] == app]
if not hit:
    sys.exit(f"app_id {app} not found")
r = hit[0]
if len(hit) > 1:
    print(f"(note: app_id {app} appears {len(hit)} times in the raw file; showing the first copy)\n")

MAP = [
    ("app_id", "LOAN_APPLICATION.application_id"), ("app_date", "LOAN_APPLICATION.app_date"),
    ("requested_amount", "LOAN_APPLICATION.requested_amount"), ("term_months", "LOAN_APPLICATION.term_months"),
    ("purpose", "LOAN_PURPOSE.purpose_name  (LOAN_APPLICATION.purpose_id)"),
    ("product_name", "LOAN_PRODUCT.product_name  (LOAN_APPLICATION.product_id)"),
    ("product_base_rate_pct", "LOAN_PRODUCT.base_rate_pct"), ("product_max_term_months", "LOAN_PRODUCT.max_term_months"),
    ("channel", "LOAN_APPLICATION.channel"), ("status", "APPLICATION_STATUS.status_name  (LOAN_APPLICATION.status_id)"),
    ("decision_date", "LOAN_APPLICATION.decision_date"), ("approved_amount", "LOAN_APPLICATION.approved_amount"),
    ("interest_rate_pct", "LOAN_APPLICATION.interest_rate_pct"), ("rejection_reason", "LOAN_APPLICATION.rejection_reason"),
    ("declared_income", "LOAN_APPLICATION.declared_income"), ("existing_debt", "LOAN_APPLICATION.existing_debt"),
    ("credit_score", "LOAN_APPLICATION.credit_score"),
    ("applicant_ref", "APPLICANT.applicant_ref  (LOAN_APPLICATION.applicant_id)"), ("applicant_name", "APPLICANT.full_name_anon"),
    ("applicant_phone", "APPLICANT.phone_masked"), ("applicant_birth_year", "APPLICANT.birth_year"),
    ("employment_type", "APPLICANT.employment_type"),
    ("res_district", "DISTRICT.district_name  (APPLICANT.district_id)"), ("res_province", "PROVINCE.province_name  (DISTRICT.province_id)"),
    ("branch_name", "BRANCH.branch_name  (LOAN_APPLICATION.branch_id)"),
    ("branch_district", "DISTRICT.district_name  (BRANCH.district_id)"), ("branch_province", "PROVINCE.province_name"),
    ("officer_ref", "OFFICER.officer_ref  (LOAN_APPLICATION.officer_id)"), ("officer_name", "OFFICER.full_name_anon"),
    ("officer_role", "OFFICER.job_role"), ("officer_branch", "BRANCH.branch_name  (OFFICER.branch_id)"),
    ("collateral_type", "COLLATERAL_TYPE.type_name  (COLLATERAL.collateral_type_id; 'None' = no COLLATERAL row)"),
    ("collateral_value", "COLLATERAL.collateral_value"),
]
print(f"Raw application {app}\n")
for col, target in MAP:
    v = r[col]
    print(f"  {col:24} = {(v if v else '(empty)')!r:22} ->  {target if v or col not in ('collateral_value',) else 'no COLLATERAL row'}")
for n in (1, 2):
    print(f"\n  Guarantor {n}:")
    if r[f"guarantor{n}_ref"]:
        for c, t in (("ref", "GUARANTOR.guarantor_ref  (APPLICATION_GUARANTOR.guarantor_id)"), ("name", "GUARANTOR.full_name_anon"),
                     ("phone", "GUARANTOR.phone_masked"), ("relationship", f"APPLICATION_GUARANTOR.relationship (row: {app}, {r[f'guarantor{n}_ref']})")):
            print(f"    guarantor{n}_{c:13} = {r[f'guarantor{n}_{c}']!r:16} ->  {t}")
    else:
        print("    empty group -> no APPLICATION_GUARANTOR row")
