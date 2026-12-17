# RL-672: agreement on the title coding (approved measure: agreement between coders incl. Cohen's kappa). Owner (2026-12-17): the order of several
# codes in one cell does not matter; Topic is not evaluated ("too many ways to formulate it"); new Framing value `capacity`.
# Place: one value per title -> Cohen's kappa. Framing: several values per title -> per value present/absent, Cohen's kappa and raw agreement;
# exact-set agreement over titles; all also without `question` (owner unsure about this value). Pairs: owner vs each run (owner's coded titles),
# run 1 vs run 2 (all 80). Usage: python fit/title_agreement_rl672.py OWNER_FORM RUN1 RUN2
import sys, re, collections, json
VAL = ["promise", "risk", "question", "comparison", "capacity", "neutral"]


def parse(p):
    out = {}
    for line in open(p):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5 and re.fullmatch(r"T\d\d", c[0]) and c[3]:
            out[c[0]] = {"place": c[3].strip("`").lower(), "framing": frozenset(v.strip("` ").lower() for v in c[4].split(";") if v.strip("` "))}
    return out


def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b); pe = sum(ca[k] * cb[k] for k in ca) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def compare(x, y, ids):
    r = {"titles": len(ids)}
    r["place"] = kappa([x[i]["place"] for i in ids], [y[i]["place"] for i in ids])
    for drop in ((), ("question",)):
        f = lambda s: frozenset(v for v in s if v not in drop) or frozenset({"neutral"})
        key = "framing" + ("_without_question" if drop else "")
        r[key] = {"exact_set": sum(f(x[i]["framing"]) == f(y[i]["framing"]) for i in ids) / len(ids),
                  "per_value": {v: (sum(v in f(x[i]["framing"]) for i in ids), sum(v in f(y[i]["framing"]) for i in ids),
                                    *kappa([v in f(x[i]["framing"]) for i in ids], [v in f(y[i]["framing"]) for i in ids]))
                                for v in VAL if v not in drop}}
    r["place_disagreements"] = {i: (x[i]["place"], y[i]["place"]) for i in ids if x[i]["place"] != y[i]["place"]}
    r["framing_disagreements"] = {i: (sorted(x[i]["framing"]), sorted(y[i]["framing"])) for i in ids if x[i]["framing"] != y[i]["framing"]}
    return r


if __name__ == "__main__":
    o, r1, r2 = (parse(p) for p in sys.argv[1:4])
    other = sorted(set(v for d in (o, r1, r2) for t in d.values() for v in t["framing"]) - set(VAL))
    print("owner titles", len(o), "run rows", len(r1), len(r2), "unknown framing values", other)
    res = {"owner_vs_run1": compare(o, r1, sorted(o)), "owner_vs_run2": compare(o, r2, sorted(o)), "run1_vs_run2": compare(r1, r2, sorted(r1))}
    for k, v in res.items():
        print("==", k, "titles", v["titles"], "Place agreement %.2f kappa %.2f" % v["place"])
        for key in ("framing", "framing_without_question"):
            print("  ", key, "exact set %.2f" % v[key]["exact_set"], "; ".join("%s %d/%d agr %.2f k %.2f" % (a, *b) for a, b in v[key]["per_value"].items()))
    json.dump(res, open(sys.argv[4] if len(sys.argv) > 4 else "/dev/null", "w"), indent=1, default=list)
