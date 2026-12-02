"""Generate the synthetic raw loan-application dataset (ONE wide, deliberately messy CSV).
One record = one loan application, with the applicant, branch, officer, product, collateral and
up to two guarantors flattened onto the same row.
Run once:  python scripts/generate_raw.py     (seed is fixed, so the file is reproducible)"""
import csv
import random
from datetime import date, timedelta

random.seed(42)
N_ROWS = 700

DISTRICTS = {  # district -> province
    "Nyarugenge": "Kigali City", "Gasabo": "Kigali City", "Kicukiro": "Kigali City",
    "Huye": "Southern", "Muhanga": "Southern", "Musanze": "Northern", "Gicumbi": "Northern",
    "Rubavu": "Western", "Rusizi": "Western", "Rwamagana": "Eastern", "Nyagatare": "Eastern", "Bugesera": "Eastern"}
BRANCHES = {"Kigali Main": "Nyarugenge", "Remera": "Gasabo", "Kicukiro Centre": "Kicukiro", "Huye": "Huye",
            "Musanze": "Musanze", "Rubavu": "Rubavu", "Rwamagana": "Rwamagana", "Nyagatare": "Nyagatare"}
VARIANTS = {
    "Nyarugenge": ["Nyarugenge", "nyarugenge ", "Nyarugenge Dist."], "Gasabo": ["Gasabo", "GASABO"],
    "Kicukiro": ["Kicukiro", "Kicukiro "], "Huye": ["Huye", "Butare"], "Musanze": ["Musanze", "Ruhengeri"],
    "Rubavu": ["Rubavu", "Gisenyi"], "Rwamagana": ["Rwamagana"], "Nyagatare": ["Nyagatare", "nyagatare"],
    "Muhanga": ["Muhanga", "Gitarama"], "Gicumbi": ["Gicumbi", "Byumba"], "Rusizi": ["Rusizi", "Cyangugu"],
    "Bugesera": ["Bugesera"]}
# product -> (base rate %, max term months, min amount, max amount, purposes)
PRODUCTS = {
    "Salary Advance": (14.0, 12, 50000, 1000000, ["Emergency", "Medical", "School fees"]),
    "Business Loan": (18.0, 36, 300000, 10000000, ["Business expansion", "Working capital"]),
    "Agri Loan": (12.0, 24, 100000, 5000000, ["Farming inputs", "Equipment"]),
    "School Fees Loan": (10.0, 12, 50000, 1500000, ["School fees"]),
    "Home Improvement Loan": (16.0, 60, 500000, 15000000, ["Home improvement"]),
    "Emergency Micro-loan": (24.0, 6, 20000, 300000, ["Emergency", "Medical"])}
EMP_TYPES = ["Salaried", "Self-employed", "Farmer", "Student", "Unemployed"]
EMP_INCOME = {"Salaried": 450000, "Self-employed": 380000, "Farmer": 180000, "Student": 60000, "Unemployed": 40000}
CHANNELS = ["Branch", "Mobile App", "Agent", "USSD", "Online"]
REASONS = ["Low credit score", "Insufficient income", "Incomplete documents", "High existing debt", "No collateral"]
COLLATERAL = ["Land Title", "Vehicle Logbook", "Salary Assignment", "Savings Pledge", "None"]
RELATIONS = ["Parent", "Spouse", "Sibling", "Colleague", "Friend", "Employer"]
TERMS = [3, 6, 9, 12, 18, 24, 36, 48, 60]
OFFICER_ROLES = ["Loan Officer", "Credit Analyst", "Branch Manager"]


def phone():
    return f"07{random.choice('2389')}XXXX{random.randint(10, 99)}"


def fmt_date(d):
    r = random.random()
    return d.isoformat() if r < 0.80 else d.strftime("%d/%m/%Y") if r < 0.93 else d.strftime("%d %b %Y")


def fmt_amount(a):
    r = random.random()
    return str(a) if r < 0.70 else f"{a:,}" if r < 0.88 else f"{a:,} RWF"


def fmt_rate(x):
    return f"{x}%" if random.random() < 0.15 else str(x)


def round10k(x):
    return max(10000, int(round(x / 10000.0)) * 10000)


# ---- reference people --------------------------------------------------------------------------
officers = []
for b in BRANCHES:
    for role in OFFICER_ROLES:
        k = len(officers) + 1
        officers.append({"ref": f"E{k:03d}", "name": f"ANON_EMP_{k:02d}", "role": role, "branch": b})
applicants = []
for i in range(1, 301):
    et = random.choices(EMP_TYPES, [35, 30, 20, 8, 7])[0]
    applicants.append({"ref": f"A{i:04d}", "name": f"ANON_A{i:03d}", "phone": phone(),
                       "birth_year": random.randint(1960, 2002), "emp": et,
                       "district": random.choice(list(DISTRICTS)),
                       "income": EMP_INCOME[et]})
for a in random.sample(applicants, 3):
    a["birth_year"] = random.choice([2009, 2010])          # minors (should be ineligible)
guarantors = [{"ref": f"G{i:04d}", "name": f"ANON_G{i:03d}", "phone": phone()} for i in range(1, 201)]

# ---- applications --------------------------------------------------------------------------------
rows = []
for t in range(1, N_ROWS + 1):
    ap = random.choice(applicants)
    branch = random.choice(list(BRANCHES))
    bdist = BRANCHES[branch]
    prod = random.choice(list(PRODUCTS))
    base, maxterm, lo, hi, purposes = PRODUCTS[prod]
    req = round10k(random.uniform(lo, hi) if random.random() < 0.5 else random.uniform(lo, (lo + hi) / 3))
    term = random.choice([x for x in TERMS if x <= maxterm])
    adate = date(2026, 1, 1) + timedelta(days=random.randint(0, 270))
    status = random.choices(["Approved", "Rejected", "Pending", "Withdrawn"], [50, 25, 15, 10])[0]
    score = None if random.random() < 0.07 else int(min(850, max(300, random.gauss(600, 90))))
    income = max(10000, round(ap["income"] * random.uniform(0.9, 1.1) / 5000) * 5000)
    debt = 0 if random.random() < 0.4 else round10k(random.uniform(0, income * 6))
    ddate = appr = rate = reason = None
    if status in ("Approved", "Rejected"):
        ddate = adate + timedelta(days=random.randint(1, 21))
    if status == "Approved":
        appr = round10k(req * random.choice([1, 1, 1, 0.8, 0.7]))
        rate = base + random.choice([0, 0.5, 1, 1.5, 2, 3])
    if status == "Rejected":
        reason = random.choice(REASONS)
    ctype = random.choices(COLLATERAL, [20, 15, 25, 10, 30] if req >= 500000 else [3, 3, 20, 14, 60])[0]
    cval = None if ctype == "None" else round10k(req * random.uniform(1.0, 2.5))
    same = [o for o in officers if o["branch"] == branch]
    off = random.choice(same) if random.random() < 0.85 else random.choice(officers)
    if status == "Pending" and random.random() < 0.5:
        off = None
    gs = random.sample(guarantors, random.choices([0, 1, 2], [30, 40, 30])[0])

    row = {
        "app_id": 7000 + t, "app_date": fmt_date(adate), "requested_amount": fmt_amount(req), "term_months": term,
        "purpose": random.choice(purposes), "product_name": prod, "product_base_rate_pct": fmt_rate(base),
        "product_max_term_months": maxterm, "channel": random.choices(CHANNELS, [30, 25, 20, 15, 10])[0],
        "status": status, "decision_date": fmt_date(ddate) if ddate else "",
        "approved_amount": fmt_amount(appr) if appr else "", "interest_rate_pct": fmt_rate(rate) if rate else "",
        "rejection_reason": reason or "", "declared_income": fmt_amount(income), "existing_debt": fmt_amount(debt),
        "credit_score": score if score else "",
        "applicant_ref": ap["ref"], "applicant_name": ap["name"], "applicant_phone": ap["phone"],
        "applicant_birth_year": ap["birth_year"], "employment_type": ap["emp"],
        "res_district": random.choices(VARIANTS[ap["district"]], [8] + [1] * (len(VARIANTS[ap["district"]]) - 1))[0],
        "res_province": DISTRICTS[ap["district"]],
        "branch_name": branch,
        "branch_district": random.choices(VARIANTS[bdist], [8] + [1] * (len(VARIANTS[bdist]) - 1))[0],
        "branch_province": DISTRICTS[bdist],
        "officer_ref": off["ref"] if off else "", "officer_name": off["name"] if off else "",
        "officer_role": off["role"] if off else "", "officer_branch": off["branch"] if off else "",
        "collateral_type": ctype, "collateral_value": fmt_amount(cval) if cval else "",
        "_req": req, "_adate": adate, "_ddate": ddate, "_appr": appr, "_ap": ap}
    for n in (1, 2):
        if n <= len(gs):
            g = gs[n - 1]
            row.update({f"guarantor{n}_ref": g["ref"], f"guarantor{n}_name": g["name"], f"guarantor{n}_phone": g["phone"],
                        f"guarantor{n}_relationship": random.choice(RELATIONS)})
        else:
            row.update({f"guarantor{n}_ref": "", f"guarantor{n}_name": "", f"guarantor{n}_phone": "", f"guarantor{n}_relationship": ""})
    rows.append(row)

# ---- inject quality problems (the file is never "fixed" in Phase II) -----------------------------
def pick(k, cond=lambda r: True):
    return random.sample([r for r in rows if cond(r)], k)

for r in pick(20): r["app_date"] = ""
for r in pick(10): r["channel"] = ""
for r in pick(5): r["branch_name"] = r["branch_district"] = r["branch_province"] = ""
for r in pick(6, lambda r: r["status"] == "Rejected"): r["rejection_reason"] = ""
for r in pick(6): r["term_months"] = r["product_max_term_months"] + 12            # term above the product maximum
for r in pick(5, lambda r: r["_ddate"]): r["decision_date"] = (r["_adate"] - timedelta(days=random.randint(1, 5))).isoformat()
for r in pick(5, lambda r: r["status"] == "Approved"): r["approved_amount"] = str(int(r["_req"] * 1.5))
for r in pick(3, lambda r: r["status"] == "Pending"):
    r["decision_date"] = (r["_adate"] + timedelta(days=5)).isoformat()
    r["approved_amount"] = str(r["_req"])
for r in pick(4, lambda r: r["guarantor1_ref"]):                                  # applicant guarantees own loan
    ap = r["_ap"]
    r.update(guarantor1_ref=ap["ref"], guarantor1_name=ap["name"], guarantor1_phone=ap["phone"])
for r in pick(70):
    r["employment_type"] = random.choice([r["employment_type"].lower(), r["employment_type"].upper()])
for r in pick(70):
    s = r["status"]
    r["status"] = random.choice([s.lower(), s.upper()] + (["Declined"] if s == "Rejected" else []))
for r in pick(40): r["channel"] = random.choice(["Mobile app", "ussd", "BRANCH", "online", "Agent "])
for r in pick(35): r["purpose"] = random.choice([r["purpose"].lower(), r["purpose"].upper()])
for r in pick(30): r["product_name"] = r["product_name"] + " "
dups = [dict(r) for r in random.sample(rows, 12)]
rows.extend(dups)
random.shuffle(rows)

FIELDS = ["app_id", "app_date", "requested_amount", "term_months", "purpose", "product_name", "product_base_rate_pct",
          "product_max_term_months", "channel", "status", "decision_date", "approved_amount", "interest_rate_pct",
          "rejection_reason", "declared_income", "existing_debt", "credit_score", "applicant_ref", "applicant_name",
          "applicant_phone", "applicant_birth_year", "employment_type", "res_district", "res_province", "branch_name",
          "branch_district", "branch_province", "officer_ref", "officer_name", "officer_role", "officer_branch",
          "collateral_type", "collateral_value"] + [f"guarantor{n}_{c}" for n in (1, 2) for c in ("ref", "name", "phone", "relationship")]
with open("data/raw/loan_applications_raw.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
print(f"wrote {len(rows)} rows x {len(FIELDS)} columns")
