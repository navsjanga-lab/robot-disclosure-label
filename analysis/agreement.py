"""Agreement between the author's codes and the two AI blind passes.
Cohen's kappa on binary codes (n/a rows dropped); 95% CI by bootstrap over codes (5,000 draws, seed 0).
Run: python3 agreement.py
"""
import csv, os, random
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "")

def load(path):
    return {(r["robot"], r["page"], r["code"]): r["value"] for r in csv.DictReader(open(path))}

def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a == "1" for a, _ in pairs) / n
    pb = sum(b == "1" for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe)

def ci(pairs, draws=5000, seed=0):
    rng, ks = random.Random(seed), []
    for _ in range(draws):
        s = [pairs[rng.randrange(len(pairs))] for _ in pairs]
        try:
            ks.append(kappa(s)[1])
        except ZeroDivisionError:
            pass
    ks.sort()
    return ks[int(0.025 * len(ks))], ks[int(0.975 * len(ks)) - 1]

A, O, S = load(D + "codes_author.csv"), load(D + "codes_ai_opus.csv"), load(D + "codes_ai_sonnet.csv")
for label, x, y in [("author vs Opus pass", A, O), ("author vs Sonnet pass", A, S), ("Opus vs Sonnet pass", O, S)]:
    keys = [k for k in y if k in x and x[k] in "01" and y[k] in "01" and x[k] and y[k]]
    pairs = [(x[k], y[k]) for k in keys]
    po, k = kappa(pairs)
    lo, hi = ci(pairs)
    print(f"{label}: n={len(pairs)}  agreement={po:.3f}  kappa={k:.2f}  95% CI {lo:.2f}-{hi:.2f}")
    for kk in keys:
        if x[kk] != y[kk]:
            print("   differs:", "/".join(kk), x[kk], y[kk])
