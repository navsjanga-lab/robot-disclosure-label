"""Results for the 10-robot corpus (general-purpose home robots and care-setting robots).

Codes are the author's blind recode (final). Two AI passes were used only to check them
(see agreement.py). Run: python3 analysis10.py results10.json
"""
import json, sys, math
from decimal import Decimal, ROUND_HALF_UP

CLAIMS = ["T", "G", "L", "S", "O", "tE", "cond", "oE", "gE", "hc", "inv"]
# Claim codes: launch page for home robots, current page for care robots.
C = {
    #                 T  G  L  S  O tE co oE gE hc inv
    "NEO":          [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1],  # launch codes read from live order page (archive capture would not open)
    "Isaac (orig)": [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    "Isaac 1":      [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0],
    "Clone Alpha":  [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
    "Retriever":    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    "Memo":         [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],  # hc 0: page says no tele-operation needed to learn
    "Robin":        [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    "aeo":          [1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0],
    "Abi":          [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    "Norbert":      [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
}
LAUNCH = ["NEO", "Isaac (orig)", "Isaac 1", "Clone Alpha", "Retriever", "Memo"]
CARE = ["Robin", "aeo", "Abi", "Norbert"]
# Current-page disclosures (Isaac (orig) is no longer sold): A2, F2, B4, B2, R1 (care only)
D = {
    "NEO": dict(A2=0, F2=0, B4=1, B2=1),
    "Isaac 1": dict(A2=0, F2=0, B4=0, B2=1),
    "Clone Alpha": dict(A2=0, F2=0, B4=0, B2=0),
    "Retriever": dict(A2=0, F2=0, B4=0, B2=1),  # setup-only: technician remotely trains the home map
    "Memo": dict(A2=0, F2=0, B4=0, B2=0),
    "Robin": dict(A2=0, F2=0, B4=0, B2=0, R1=0),
    "aeo": dict(A2=0, F2=0, B4=0, B2=0, R1=0),
    "Abi": dict(A2=0, F2=0, B4=0, B2=0, R1=0),
    "Norbert": dict(A2=0, F2=0, B4=0, B2=0, R1=0),
}
# Ongoing remote operation reported by press or the company itself (not setup-only)
REMOTE_KNOWN = ["NEO", "Isaac 1", "Memo", "Robin"]

# Funding (US$M) from filings, company pages and press (see Facts tab). Totals are floors:
# Aeolus uses the lowest tracker total that lists both 2019-20 rounds (trackers range 30-48).
FUND = {  # maker: (before first offer, total to date)
    "1X (NEO)": (133.6, 136.5), "Weave (Isaac, Isaac 1)": (0.5, 0.5), "Clone": (None, 0.64), "Labrador (Retriever)": (2.35, 5.45),
    "Sunday (Memo)": (35.0, 200.0), "Expper (Robin)": (0.2, 2.2), "Aeolus (aeo)": (20.0, 30.0), "Andromeda (Abi)": (1.0, 47.0), "Norbert Health": (5.0, 19.0),
}


def r2(x, d=0):
    q = Decimal(1).scaleb(-d)
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def wilson(k, n, z=1.959964):
    if n == 0:
        return (None, None)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def prop(k, n):
    lo, hi = wilson(k, n)
    return dict(k=k, n=n, pct=r2(100 * k / n), lo=r2(100 * lo), hi=r2(100 * hi))


def idx(c):
    return CLAIMS.index(c)


res = {}
pages = list(C)
withT = [p for p in pages if C[p][idx("T")]]
withG = [p for p in pages if C[p][idx("G")]]
withO = [p for p in pages if C[p][idx("O")]]
res["task_with_trials"] = prop(sum(C[p][idx("tE")] for p in withT), len(withT))
res["task_with_conditions"] = prop(sum(C[p][idx("cond")] for p in withT), len(withT))
res["generality_with_eval"] = prop(sum(C[p][idx("gE")] for p in withG), len(withG))
res["outcome_with_study"] = prop(sum(C[p][idx("oE")] for p in withO), len(withO))
res["superlative"] = prop(sum(C[p][idx("S")] for p in pages), len(pages))
res["learning"] = prop(sum(C[p][idx("L")] for p in pages), len(pages))
res["human_control_on_claim_page"] = prop(sum(C[p][idx("hc")] for p in pages), len(pages))
res["investor_on_launch_page"] = prop(sum(C[p][idx("inv")] for p in LAUNCH), len(LAUNCH))
sold = list(D)
for code, name in [("A2", "trial_count_current"), ("F2", "support_period_current"), ("B4", "training_use_optout_current"), ("B2", "remote_disclosed_current")]:
    res[name] = prop(sum(D[p][code] for p in sold), len(sold))
res["remote_known_disclosed"] = prop(sum(D[p]["B2"] for p in REMOTE_KNOWN), len(REMOTE_KNOWN))
res["care_resident_notice"] = prop(sum(D[p]["R1"] for p in CARE), len(CARE))
tot = [v[1] for v in FUND.values()]
res["funding_total_to_date_musd"] = dict(sum=r2(sum(tot), 1), min=min(tot), max=max(tot), makers=len(tot))
res["claim_pages"] = dict(n=len(pages), task=len(withT), generality=len(withG), outcome=len(withO))
res["absolute_bound"] = {str(n): r2(100 * 0.05 ** (1 / n), 1) for n in (10, 50, 100, 299)}
json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else "results10.json", "w"), indent=1)
print(json.dumps(res, indent=1))
