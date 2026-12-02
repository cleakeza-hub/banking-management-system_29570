"""Quality counts for the raw loan-application file (COUNTS ONLY, nothing is fixed).
Shared by quality_check.py (report + dataset card) and build_design_docs.py (cleaning checklist),
so every number in the documents comes from the data."""
import re
from datetime import datetime
import pandas as pd

RAW = "data/raw/loan_applications_raw.csv"


def money(v):
    v = re.sub(r"[^\d.]", "", str(v))
    return float(v) if v else None


def to_date(v):
    for f in ("%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"):
        try:
            return datetime.strptime(str(v), f)
        except ValueError:
            pass
    return None


def compute():
    df = pd.read_csv(RAW, dtype=str, keep_default_na=False)
    n = len(df)
    e = lambda c: int((df[c].str.strip() == "").sum())
    Q, M = {}, []

    def add(key, label, value, shown=None):
        Q[key] = value
        M.append((label, shown if shown is not None else f"{value:,}" if isinstance(value, int) else str(value)))

    add("rows", "Records / columns", n, f"{n:,} / {len(df.columns)}")
    for c in ("app_date", "channel", "credit_score", "rejection_reason"):
        Q["empty_" + c] = e(c)
    add("empty_app_date", "Missing `app_date`", e("app_date"))
    add("empty_credit_score", "Missing `credit_score` (applicant with no credit history)", e("credit_score"))
    add("empty_channel", "Missing `channel`", e("channel"))
    add("empty_branch", "Missing `branch_name`, `branch_district`, `branch_province` (same rows)", e("branch_name"))
    rej = df.status.str.lower().str.strip().isin(["rejected", "declined"])
    add("rej_no_reason", "Rejected applications with an empty `rejection_reason`", int((rej & (df.rejection_reason == "")).sum()))
    add("no_officer", "Applications with no officer assigned (officer columns empty)", e("officer_ref"))
    add("no_collateral_val", "Empty `collateral_value` (of which `collateral_type` = None)", e("collateral_value"),
        f"{e('collateral_value'):,} ({int((df.collateral_type.str.strip() == 'None').sum()):,})")
    d = df.duplicated()
    add("dups", "Exact duplicate rows (extra copies) / `app_id` values appearing twice", int(d.sum()),
        f"{int(d.sum())} / {int((df.app_id.value_counts() > 1).sum())}")

    ds = df.app_date
    f_iso = int(ds.str.match(r"^\d{4}-\d{2}-\d{2}$").sum()); f_dmy = int(ds.str.match(r"^\d{2}/\d{2}/\d{4}$").sum())
    f_txt = int(ds.str.match(r"^\d{2} [A-Za-z]{3} \d{4}$").sum())
    add("date_fmt", "`app_date` as ISO `yyyy-mm-dd` / `dd/mm/yyyy` / `dd Mon yyyy` / empty", f_dmy + f_txt,
        f"{f_iso} / {f_dmy} / {f_txt} / {e('app_date')}")
    for c, k in (("requested_amount", "req"), ("declared_income", "inc"), ("existing_debt", "debt")):
        s = df[c]
        Q[f"{k}_comma"] = int((s.str.contains(",") & ~s.str.contains("RWF")).sum()); Q[f"{k}_rwf"] = int(s.str.contains("RWF").sum())
    mc = ["requested_amount", "approved_amount", "declared_income", "existing_debt", "collateral_value"]
    comma = sum(int((df[c].str.contains(",") & ~df[c].str.contains("RWF")).sum()) for c in mc)
    rwf = sum(int(df[c].str.contains("RWF").sum()) for c in mc)
    plain = sum(int(df[c].str.match(r"^\d+$").sum()) for c in mc)
    add("money_fmt", "Money columns (5) stored as text: plain digits / thousands comma / ' RWF' suffix (cells)", comma + rwf,
        f"{plain:,} / {comma:,} / {rwf:,}")
    pct = int(df.product_base_rate_pct.str.contains("%").sum()) + int(df.interest_rate_pct.str.contains("%").sum())
    add("pct", "Rate columns written with a `%` sign (cells in `product_base_rate_pct` + `interest_rate_pct`)", pct)

    rd = df.res_district.str.strip().str.lower(); bd = df.branch_district.str.strip().str.lower()
    add("res_dist", "Distinct `res_district` spellings for 12 real districts", int(df.res_district.nunique()))
    add("br_dist", "Distinct `branch_district` spellings for 8 real districts (incl. empty)", int(df.branch_district.nunique()))
    alias = ["butare", "ruhengeri", "gisenyi", "gitarama", "byumba", "cyangugu"]
    add("alias", "Old or alias district names (Butare, Ruhengeri, Gisenyi, Gitarama, Byumba, Cyangugu), rows in both columns",
        int(rd.isin(alias).sum() + bd.isin(alias).sum()))
    add("status_sp", "`status`: distinct spellings / after lower-casing / rows written 'Declined' (a synonym of Rejected)", int(df.status.nunique()),
        f"{df.status.nunique()} / {df.status.str.lower().nunique()} / {int((df.status == 'Declined').sum())}")
    add("emp_sp", "`employment_type`: distinct spellings vs. after lower-casing", int(df.employment_type.nunique()),
        f"{df.employment_type.nunique()} vs. {df.employment_type.str.lower().nunique()}")
    add("chan_sp", "`channel`: distinct spellings (incl. empty) vs. after trim and lower-casing", int(df.channel.nunique()),
        f"{df.channel.nunique()} vs. {df.channel.str.strip().str.lower().nunique()}")
    add("purp_sp", "`purpose`: distinct spellings vs. after lower-casing", int(df.purpose.nunique()),
        f"{df.purpose.nunique()} vs. {df.purpose.str.lower().nunique()}")
    add("prod_sp", "`product_name`: distinct values vs. after trimming (trailing spaces on rows)", int(df.product_name.nunique()),
        f"{df.product_name.nunique()} vs. {df.product_name.str.strip().nunique()} ({int((df.product_name != df.product_name.str.strip()).sum())} rows)")

    term = pd.to_numeric(df.term_months, errors="coerce"); mx = pd.to_numeric(df.product_max_term_months, errors="coerce")
    add("term_over", "`term_months` above the product's `product_max_term_months`", int((term > mx).sum()))
    a_d = df.app_date.map(to_date); d_d = df.decision_date.map(to_date)
    add("dec_before", "`decision_date` earlier than `app_date`", int((d_d < a_d).sum()))
    req = df.requested_amount.map(money); app = df.approved_amount.map(money)
    add("appr_over", "`approved_amount` larger than `requested_amount`", int((app > req).sum()))
    st = df.status.str.strip().str.lower()
    add("pend_dec", "Pending applications that already have a decision date or approved amount", int(((st == "pending") & ((df.decision_date != "") | (df.approved_amount != ""))).sum()))
    add("appr_blank", "Approved applications with an empty `approved_amount`", int(((st == "approved") & (df.approved_amount == "")).sum()))
    by = pd.to_numeric(df.applicant_birth_year, errors="coerce")
    yr = a_d.map(lambda x: x.year if pd.notna(x) else 2026)
    minors = (yr - by) < 18
    add("minors", "Applications by an applicant under 18 (rows / applicants)", int(minors.sum()),
        f"{int(minors.sum())} / {df.loc[minors, 'applicant_ref'].nunique()}")
    add("self_g", "Rows where a guarantor is the applicant (`guarantor1_ref` = `applicant_ref`)", int((df.guarantor1_ref == df.applicant_ref).sum()))
    g = (df.guarantor1_ref != "").astype(int) + (df.guarantor2_ref != "").astype(int)
    add("g_counts", "Applications with 0 / 1 / 2 guarantors (repeating group)", int((g == 2).sum()),
        f"{int((g == 0).sum())} / {int((g == 1).sum())} / {int((g == 2).sum())}")
    Q["g0"], Q["g1"], Q["g2"] = int((g == 0).sum()), int((g == 1).sum()), int((g == 2).sum())
    gl = pd.concat([df.guarantor1_ref, df.guarantor2_ref]); gl = gl[gl != ""]
    add("people", "Distinct applicants / guarantors / officers / applicants with more than one application",
        int(df.applicant_ref.nunique()),
        f"{df.applicant_ref.nunique()} / {gl[gl.str.startswith('G')].nunique()} / {df.officer_ref.replace('', pd.NA).dropna().nunique()} / {int((df.drop_duplicates().applicant_ref.value_counts() > 1).sum())}")
    Q["n_applicants"] = int(df.applicant_ref.nunique()); Q["n_guarantors"] = int(gl[gl.str.startswith('G')].nunique())
    Q["n_officers"] = int(df.officer_ref.replace('', pd.NA).dropna().nunique())
    sc = pd.to_numeric(df.credit_score, errors="coerce").dropna()
    add("score_rng", "`credit_score` range / values outside 300-850", int(((sc < 300) | (sc > 850)).sum()),
        f"{int(sc.min())}-{int(sc.max())} / {int(((sc < 300) | (sc > 850)).sum())}")
    add("emp_conflict", "Applicants whose `employment_type` differs between their rows after lower-casing", int(
        (df.assign(e=df.employment_type.str.lower()).groupby("applicant_ref").e.nunique() > 1).sum()))
    add("off_other_branch", "Applications handled by an officer of another branch", int(
        ((df.officer_ref != "") & (df.branch_name != "") & (df.officer_branch != df.branch_name)).sum()))
    Q["n_districts_expected"] = 12
    return M, Q


if __name__ == "__main__":
    for i, (k, v) in enumerate(compute()[0], 1):
        print(i, k, "->", v)
