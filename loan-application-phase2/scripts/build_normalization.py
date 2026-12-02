"""Builds docs/design/normalization.md from REAL rows of the raw loan-application file.
It also dry-runs the 3NF design in memory (clean + split + assign keys) to prove every required
foreign key resolves. This is a design check only: the real cleaning and the Oracle load are Phase IV.
The raw file is only read, never changed."""
import re
import pandas as pd
from qc_metrics import RAW, money, to_date, compute

_, Q = compute()
Q_G0, Q_G1, Q_G2 = Q['g0'], Q['g1'], Q['g2']

raw = pd.read_csv(RAW, dtype=str, keep_default_na=False)
n_raw = len(raw)

# ------------------------------------------------------------------ dry-run cleaning
ALIAS = {"butare": "Huye", "ruhengeri": "Musanze", "gisenyi": "Rubavu", "gitarama": "Muhanga",
         "byumba": "Gicumbi", "cyangugu": "Rusizi"}
EMP = {"salaried": "Salaried", "self-employed": "Self-employed", "farmer": "Farmer", "student": "Student", "unemployed": "Unemployed"}
CH = {"branch": "Branch", "mobile app": "Mobile App", "agent": "Agent", "ussd": "USSD", "online": "Online"}
ST = {"approved": "Approved", "rejected": "Rejected", "declined": "Rejected", "pending": "Pending", "withdrawn": "Withdrawn"}


def dist(v):
    v = v.lower().replace("dist.", "").strip()
    return ALIAS.get(v, v.title()) if v else ""


def iso(v):
    d = to_date(v)
    return d.date().isoformat() if d else None


def num(v):
    m = money(v)
    return None if m is None else int(m) if float(m).is_integer() else m


c = raw.drop_duplicates().copy()
c["res_dist"] = c.res_district.map(dist)
c["br_dist"] = c.branch_district.map(dist)
c["emp"] = c.employment_type.str.strip().str.lower().map(EMP)
c["chan"] = c.channel.str.strip().str.lower().map(CH)
c["stat"] = c.status.str.strip().str.lower().map(ST)
c["purp"] = c.purpose.str.strip().str.lower().str.capitalize()
c["prod"] = c.product_name.str.strip()


def with_id(df, col):
    df = df.reset_index(drop=True)
    df.insert(0, col, range(1, len(df) + 1))
    return df


pairs = pd.concat([c[["res_dist", "res_province"]].set_axis(["d", "p"], axis=1),
                   c[c.br_dist != ""][["br_dist", "branch_province"]].set_axis(["d", "p"], axis=1)]).drop_duplicates()
assert pairs.d.is_unique, "a district maps to two provinces"
PROVINCE = with_id(pd.DataFrame({"province_name": sorted(pairs.p.unique())}), "province_id")
pid = dict(zip(PROVINCE.province_name, PROVINCE.province_id))
pairs = pairs.sort_values("d")
DISTRICT = with_id(pd.DataFrame({"district_name": pairs.d, "province_id": pairs.p.map(pid)}), "district_id")
did = dict(zip(DISTRICT.district_name, DISTRICT.district_id))
b = c[c.branch_name != ""][["branch_name", "br_dist"]].drop_duplicates().sort_values("branch_name")
assert b.branch_name.is_unique
BRANCH = with_id(pd.DataFrame({"branch_name": b.branch_name, "district_id": b.br_dist.map(did)}), "branch_id")
bid = dict(zip(BRANCH.branch_name, BRANCH.branch_id))
o = c[c.officer_ref != ""].drop_duplicates("officer_ref").sort_values("officer_ref")
OFFICER = with_id(pd.DataFrame({"officer_ref": o.officer_ref, "full_name_anon": o.officer_name, "job_role": o.officer_role,
                                "branch_id": o.officer_branch.map(bid)}), "officer_id")
oid = dict(zip(OFFICER.officer_ref, OFFICER.officer_id))
a = c.sort_values("applicant_ref").groupby("applicant_ref").first().reset_index()
chk = c.groupby("applicant_ref").agg(e=("emp", "nunique"), d=("res_dist", "nunique"), b=("applicant_birth_year", "nunique"))
assert (chk <= 1).all().all(), "applicant attributes differ between rows"
APPLICANT = with_id(pd.DataFrame({"applicant_ref": a.applicant_ref, "full_name_anon": a.applicant_name,
                                  "phone_masked": a.applicant_phone, "birth_year": a.applicant_birth_year.astype(int),
                                  "employment_type": a.emp, "district_id": a.res_dist.map(did)}), "applicant_id")
apid = dict(zip(APPLICANT.applicant_ref, APPLICANT.applicant_id))
gp = pd.concat([c[c[f"guarantor{k}_ref"] != ""][[f"guarantor{k}_ref", f"guarantor{k}_name", f"guarantor{k}_phone"]]
                .set_axis(["ref", "name", "phone"], axis=1) for k in (1, 2)]).drop_duplicates("ref").sort_values("ref")
GUARANTOR = with_id(pd.DataFrame({"guarantor_ref": gp.ref, "full_name_anon": gp.name, "phone_masked": gp.phone}), "guarantor_id")
gid = dict(zip(GUARANTOR.guarantor_ref, GUARANTOR.guarantor_id))
pr = c[["prod", "product_base_rate_pct", "product_max_term_months"]].drop_duplicates()
pr = pr.assign(rate=pr.product_base_rate_pct.str.replace("%", "").astype(float), mx=pr.product_max_term_months.astype(int))
assert pr.groupby("prod").agg(r=("rate", "nunique"), m=("mx", "nunique")).le(1).all().all()
pr = pr.drop_duplicates("prod").sort_values("prod")
LOAN_PRODUCT = with_id(pd.DataFrame({"product_name": pr["prod"], "base_rate_pct": pr.rate, "max_term_months": pr.mx}), "product_id")
prid = dict(zip(LOAN_PRODUCT.product_name, LOAN_PRODUCT.product_id))
LOAN_PURPOSE = with_id(pd.DataFrame({"purpose_name": sorted(c.purp.unique())}), "purpose_id")
puid = dict(zip(LOAN_PURPOSE.purpose_name, LOAN_PURPOSE.purpose_id))
APPLICATION_STATUS = with_id(pd.DataFrame({"status_name": sorted(c.stat.unique())}), "status_id")
stid = dict(zip(APPLICATION_STATUS.status_name, APPLICATION_STATUS.status_id))
ct = sorted(x for x in c.collateral_type.str.strip().unique() if x != "None")
COLLATERAL_TYPE = with_id(pd.DataFrame({"type_name": ct}), "collateral_type_id")
ctid = dict(zip(COLLATERAL_TYPE.type_name, COLLATERAL_TYPE.collateral_type_id))

c = c.sort_values("app_id")
rate = c.interest_rate_pct.str.replace("%", "")
LOAN_APPLICATION = pd.DataFrame({
    "application_id": c.app_id.astype(int), "app_date": c.app_date.map(iso), "requested_amount": c.requested_amount.map(num),
    "term_months": c.term_months.astype(int), "channel": c.chan, "decision_date": c.decision_date.map(iso),
    "approved_amount": c.approved_amount.map(num), "interest_rate_pct": rate.map(lambda v: float(v) if v else None),
    "rejection_reason": c.rejection_reason.replace("", None), "declared_income": c.declared_income.map(num),
    "existing_debt": c.existing_debt.map(num), "credit_score": c.credit_score.map(lambda v: int(v) if v else None),
    "applicant_id": c.applicant_ref.map(apid), "product_id": c["prod"].map(prid), "purpose_id": c.purp.map(puid),
    "status_id": c.stat.map(stid), "branch_id": c.branch_name.map(lambda v: bid.get(v) if v else None),
    "officer_id": c.officer_ref.map(lambda v: oid.get(v) if v else None)})
cc = c[c.collateral_type.str.strip() != "None"]
COLLATERAL = pd.DataFrame({"application_id": cc.app_id.astype(int), "collateral_type_id": cc.collateral_type.str.strip().map(ctid),
                           "collateral_value": cc.collateral_value.map(num)})
ag = []
for k in (1, 2):
    x = c[c[f"guarantor{k}_ref"] != ""]
    ag.append(pd.DataFrame({"application_id": x.app_id.astype(int), "guarantor_id": x[f"guarantor{k}_ref"].map(gid),
                            "relationship": x[f"guarantor{k}_relationship"]}))
APPLICATION_GUARANTOR = pd.concat(ag).sort_values(["application_id", "guarantor_id"])

for col in ("applicant_id", "product_id", "purpose_id", "status_id"):
    assert LOAN_APPLICATION[col].notna().all(), col
assert DISTRICT.province_id.notna().all() and BRANCH.district_id.notna().all() and OFFICER.branch_id.notna().all()
assert APPLICANT.district_id.notna().all() and COLLATERAL.collateral_type_id.notna().all()
assert APPLICATION_GUARANTOR.guarantor_id.notna().all()
TABLES = {"PROVINCE": PROVINCE, "DISTRICT": DISTRICT, "BRANCH": BRANCH, "OFFICER": OFFICER, "APPLICANT": APPLICANT,
          "GUARANTOR": GUARANTOR, "LOAN_PRODUCT": LOAN_PRODUCT, "LOAN_PURPOSE": LOAN_PURPOSE,
          "APPLICATION_STATUS": APPLICATION_STATUS, "COLLATERAL_TYPE": COLLATERAL_TYPE,
          "LOAN_APPLICATION": LOAN_APPLICATION, "COLLATERAL": COLLATERAL, "APPLICATION_GUARANTOR": APPLICATION_GUARANTOR}


# ------------------------------------------------------------------ choose the sample (real rows)
def pick_sample():
    cc_ = c.copy()
    cc_["ng"] = (cc_.guarantor1_ref != "").astype(int) + (cc_.guarantor2_ref != "").astype(int)
    best, best_score = None, -1
    for ref, g in cc_.groupby("applicant_ref"):
        if len(g) < 3:
            continue
        score = 3 * (g.ng == 2).any() + 2 * (g.ng == 0).any() + 2 * (g.collateral_type.str.strip() != "None").any() + \
            (g.stat == "Approved").any() + (g.stat == "Rejected").any() + (g.officer_ref != "").any()
        if score > best_score:
            best, best_score = ref, score
    g = cc_[cc_.applicant_ref == best].sort_values("app_id")
    ids = []
    for mask in (g.ng == 2, g.ng == 0, g.stat == "Rejected", g.app_id != ""):
        for x in g[mask].app_id:
            if x not in ids:
                ids.append(x)
                break
    return best, ids[:4]


S_APP, S_IDS = pick_sample()
S = raw[raw.app_id.isin(S_IDS)].drop_duplicates("app_id").sort_values("app_id")
S_ids_int = list(map(int, S_IDS))


def md(df, empty="(empty)"):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(empty if (v is None or (isinstance(v, float) and pd.isna(v)) or v == "") else
                                     (str(int(v)) if isinstance(v, float) and v == int(v) else str(v)) for v in r) + " |")
    return "\n".join(out)


def sample_rows(df, key, wanted, lo=3, hi=5):
    hit = df[df[key].isin(wanted)].head(hi)
    if len(hit) < lo:
        hit = pd.concat([hit, df[~df.index.isin(hit.index)].head(lo - len(hit))])
    return hit


def note(df, hit):
    return f"({len(hit)} of {len(df)} rows shown)" if len(hit) < len(df) else f"(all {len(df)} rows)"


# wanted ids for the 3NF tables
w_app = set(S_ids_int)
la = LOAN_APPLICATION[LOAN_APPLICATION.application_id.isin(w_app)]
w_applicant, w_prod = set(la.applicant_id), set(la.product_id)
w_purp, w_stat, w_branch, w_off = set(la.purpose_id), set(la.status_id), set(la.branch_id.dropna()), set(la.officer_id.dropna())
w_gu = set(APPLICATION_GUARANTOR[APPLICATION_GUARANTOR.application_id.isin(w_app)].guarantor_id)
w_coll = set(COLLATERAL[COLLATERAL.application_id.isin(w_app)].collateral_type_id)
w_dist = set(APPLICANT[APPLICANT.applicant_id.isin(w_applicant)].district_id) | set(BRANCH[BRANCH.branch_id.isin(w_branch)].district_id)
w_prov = set(DISTRICT[DISTRICT.district_id.isin(w_dist)].province_id)

# ------------------------------------------------------------------ 1NF rows (one row per application per guarantor)
r1 = []
for _, r in S.iterrows():
    gs = [(r[f"guarantor{k}_ref"], r[f"guarantor{k}_name"], r[f"guarantor{k}_relationship"]) for k in (1, 2) if r[f"guarantor{k}_ref"]]
    for gref, gname, rel in (gs or [("", "", "")]):
        r1.append({"app_id": r.app_id, "guarantor_ref": gref, "applicant_ref": r.applicant_ref, "product_name": r.product_name,
                   "requested_amount": r.requested_amount, "status": r.status, "guarantor_name": gname, "relationship": rel})
ONF = pd.DataFrame(r1)
n_1nf = int(sum(max(1, (x.guarantor1_ref != "") + (x.guarantor2_ref != "")) for x in raw.itertuples()))

UA = ["app_id", "app_date", "requested_amount", "term_months", "purpose", "product_name", "product_base_rate_pct",
      "product_max_term_months", "status", "decision_date", "approved_amount", "rejection_reason"]
UB = ["app_id", "applicant_ref", "applicant_name", "applicant_birth_year", "employment_type", "res_district", "res_province",
      "branch_name", "branch_district", "officer_ref", "officer_role", "officer_branch"]
UC = ["app_id", "collateral_type", "collateral_value", "guarantor1_ref", "guarantor1_relationship", "guarantor2_ref", "guarantor2_relationship"]
sample_applicant_rows = int((raw.drop_duplicates().applicant_ref == S_APP).sum())

g_raw = pd.concat([raw[raw[f"guarantor{k}_ref"] != ""].rename(columns={f"guarantor{k}_ref": "guarantor_ref",
                   f"guarantor{k}_name": "guarantor_name", f"guarantor{k}_phone": "guarantor_phone"})
                   [["guarantor_ref", "guarantor_name", "guarantor_phone"]] for k in (1, 2)]).drop_duplicates("guarantor_ref").sort_values("guarantor_ref").reset_index(drop=True)
ag_raw = pd.concat([raw[raw[f"guarantor{k}_ref"] != ""].rename(columns={f"guarantor{k}_ref": "guarantor_ref",
                    f"guarantor{k}_relationship": "relationship"})[["app_id", "guarantor_ref", "relationship"]] for k in (1, 2)]
                   ).drop_duplicates().sort_values(["app_id", "guarantor_ref"]).reset_index(drop=True)
ag_raw["app_id"] = ag_raw.app_id.astype(str)
w_gref = set(ag_raw[ag_raw.app_id.isin(S_IDS)].guarantor_ref)
fmt = lambda x: f"{int(x):,}"

doc = f"""# Normalization: UNF to 3NF

Source: `data/raw/loan_applications_raw.csv` ({fmt(n_raw)} rows, {len(raw.columns)} columns). Every sample row below is a real row of that file, pulled by `scripts/build_normalization.py`. Up to the 2NF step the values are shown exactly as stored (mess included; fixing it is Phase IV work). The final 3NF tables show the target design with values already standardised on the displayed rows only.

The sample follows one applicant, **{S_APP}**, who has {sample_applicant_rows} applications in the file; {len(S_IDS)} of them are shown: {', '.join(S_IDS)}.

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
One record is one application. It carries a repeating group, the guarantors, spread over the column groups `guarantor1_*` and `guarantor2_*`: {Q_G0} applications have none, {Q_G1} have one and {Q_G2} have two. The wide row is shown in three parts only so it fits on the page; all three show the same {len(S_IDS)} records.

{md(S[UA])}

{md(S[UB])}

{md(S[UC])}

**Problems:** the guarantor columns repeat (a third guarantor would need new columns, and applications without guarantors waste empty ones). The applicant, branch, officer and product details are copied onto every application.

## 1NF: First normal form
**Dependency removed: repeating group.** The `guarantor1_*` / `guarantor2_*` column groups become rows: one row per application per guarantor, every cell holds one value. An application with no guarantor keeps one row with the guarantor empty, so it is not lost (this empty row is only a placeholder in the 1NF working table; the final junction table has no row for it, because a key cannot be empty). Key: (`app_id`, `guarantor_ref`). The other application columns are carried along unchanged and are omitted below for width.

{md(ONF.head(5))}

On the full file {fmt(n_raw)} rows become {fmt(n_1nf)} rows. The application's own columns are now repeated once per guarantor, which 2NF removes.

## 2NF: Second normal form
**Dependencies removed: partial dependencies** on the composite key (`app_id`, `guarantor_ref`).

- Application, applicant, branch, officer, product and collateral columns depend only on `app_id`, so they go to LOAN_APPLICATION (one row per application again).
- `guarantor_name` and `guarantor_phone` depend only on `guarantor_ref`, so they go to GUARANTOR.
- `relationship` (Parent, Spouse...) describes one guarantor for one application (the pair), so it goes to APPLICATION_GUARANTOR (`app_id`, `guarantor_ref`).

**LOAN_APPLICATION** (applicant, branch, officer, product and collateral columns are still attached; they leave in 3NF), shown in two halves

{md(S[UA])}

{md(S[UB + ['collateral_type', 'collateral_value']])}

**GUARANTOR** {note(g_raw, sample_rows(g_raw, 'guarantor_ref', w_gref))}

{md(sample_rows(g_raw, 'guarantor_ref', w_gref))}

**APPLICATION_GUARANTOR** {note(ag_raw, sample_rows(ag_raw, 'app_id', set(S_IDS)))}

{md(sample_rows(ag_raw, 'app_id', set(S_IDS)))}

Remaining problem: the applicant's details, the branch and its district, the officer and the product's rate and maximum term are still repeated on every application that uses them (applicant {S_APP} appears {sample_applicant_rows} times).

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

"""
order = [("PROVINCE", "province_id", w_prov), ("DISTRICT", "district_id", w_dist), ("BRANCH", "branch_id", w_branch),
         ("OFFICER", "officer_id", w_off), ("APPLICANT", "applicant_id", w_applicant), ("GUARANTOR", "guarantor_id", w_gu),
         ("LOAN_PRODUCT", "product_id", w_prod), ("LOAN_PURPOSE", "purpose_id", w_purp),
         ("APPLICATION_STATUS", "status_id", w_stat), ("COLLATERAL_TYPE", "collateral_type_id", w_coll),
         ("LOAN_APPLICATION", "application_id", w_app), ("COLLATERAL", "application_id", w_app),
         ("APPLICATION_GUARANTOR", "application_id", w_app)]
parts = []
for name, k, w in order:
    df = TABLES[name]
    hit = sample_rows(df, k, w)
    if name == "LOAN_APPLICATION":
        hit = hit[["application_id", "app_date", "requested_amount", "term_months", "channel", "decision_date", "approved_amount",
                   "interest_rate_pct", "credit_score", "applicant_id", "product_id", "purpose_id", "status_id", "branch_id", "officer_id"]]
    parts.append(f"**{name}** {note(df, hit)}\n\n{md(hit, empty='NULL')}\n")
counts = ", ".join(f"{k} {len(v):,}" for k, v in TABLES.items())
doc += "\n".join(parts)
doc += f"""
(LOAN_APPLICATION is shown without `rejection_reason`, `declared_income` and `existing_debt` for width; they are unchanged.)

Every non-key column now depends on the key, the whole key, and nothing but the key.

## Design check (dry run)
`scripts/build_normalization.py` loads the {fmt(n_raw)} raw rows into these 13 tables in memory (after removing {int(raw.duplicated().sum())} exact duplicates and standardising values). Every required foreign key resolves. Row counts: {counts}. This is a throw-away check of the design, not the Phase IV load.

## Design decisions to defend in class
- **Optional foreign keys.** `branch_id` ({Q['empty_branch']} raw rows have no branch), `officer_id` (pending applications may not be assigned yet) and the decision columns are optional in LOAN_APPLICATION.
- **Branch and residence share one DISTRICT table.** Both chains end in district and province, so there is one source of truth for district names.
- **Applicants and guarantors are separate tables.** Apart from the {Q['self_g']} self-guarantee rows, their references never overlap (A... against G...). Those rows are a data problem to flag in Phase IV, not a reason to merge the tables.
- **`interest_rate_pct` stays in LOAN_APPLICATION** because it is the granted rate for this application, while the product's `base_rate_pct` is the starting rate.
- **`credit_score`, `declared_income` and `existing_debt` stay in LOAN_APPLICATION** because they were true on the day of the application; the same applicant has different values later.
- **`channel`, `rejection_reason` and `employment_type` stay as plain columns** (small domains); they could become lookup tables if the lender needs to maintain them.
"""
open("docs/design/normalization.md", "w").write(doc)
print("sample:", S_APP, S_IDS)
print("counts:", counts)
