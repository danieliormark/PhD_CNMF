"""Abstract-similarity check for the K choice (ticket 107; RL-461, RL-463): does co-membership at a finer K explain the
text similarity of article pairs beyond co-membership at a smaller K?

    python -m textcheck.abstract_similarity text                      # text features (minutes; reads G3 once)
    python -m textcheck.abstract_similarity run --workers 10 [--approach 1] [--groups 1,2] [--K 4,5]   # fits (needs permission)
    python -m textcheck.abstract_similarity report                    # tables from the run's JSON
(from fullscale_pipeline/m1, PYTHONPATH=.; plain tensor_env — no spaCy is needed here)

Texts (textcheck/abstracts.py): two readings, both main and read together (owner, option (c)):
  whole  whole abstracts (Key Points etc. kept, boilerplate dropped), 1,916 model articles;
  focal  text (i): the model's own rule on the abstract (P2 ± 1, P6 coreference, P7 keep rule), 599 articles.
Variants per reading: plain (main); masked (focal-term matches blanked, so two texts are not similar merely by naming the
same LLM; the v3.1 matcher with anchoring on, i.e. every term that is focal in an anchored article is blanked); no_overlap
(sensitivity reading, RL-461: sentences sharing an 8-word sequence with the article's own model-input sentences — G3
units — are left out; not excluded in the main reading).
Text similarity T(i, j): cosine of TF-IDF vectors (lower case, English stop words removed, sublinear tf, terms in ≥ 2 and
≤ 50 % of the reading's articles; idf fitted once per reading and variant on all its articles).

Co-membership C_K(i, j) = Σ_k p_ik p_jk with p the fit's weighted article memberships (fit.measures.weighted_memberships;
the same quantity as the idea-coherence reading), averaged over the 5 seeds of a hold-out group (permutation-invariant,
so no alignment is needed). J* (binary journals) at each K's r* (reading B1), K in the stage-2 band
(fit/results/stage2/stage2_analysis_K4.json). Articles: the reading's articles that are covered (coverage ≥ 0.5, mean over
the group's seeds; RL-345) at both K of a comparison.

Measures per approach, hold-out group, reading and comparison (K_s < K_l), on all pairs of the article set:
  level(K)        Spearman(T, C_K).
  increment       partial Spearman of T with C_Kl given C_Ks and pair size (rank of log words_i + log words_j): what the
                  finer K's co-membership adds to text similarity beyond the smaller K's.
  reverse         partial Spearman of T with C_Ks given C_Kl and size: what the smaller K keeps that the finer K lost.
  chance reference (seed split: seeds A = first 3, B = last 2 of the group):
                  replicate  = partial Spearman of T with C_Ks^B given C_Ks^A and size — what a second, independent estimate
                               of the SAME K adds (noise reduction only);
                  split_inc  = partial Spearman of T with C_Kl^B given C_Ks^A and size;
                  excess     = split_inc − replicate: positive beyond its SE → the finer K adds text-aligned structure that a
                               re-estimate of the smaller K does not.
Summary: mean ± SE over the 10 hold-out groups (the noise yardstick); per-group values kept.
Coverage per community (owner, option (c)): for each fit and community k, the share of k's article membership mass
(Σ_i p_ik over all model articles) carried by articles with each reading's text; summarised per K (mean over fits of the
minimum, median and maximum over communities; communities below half the reading's overall share).
Comparisons: the smallest K of the band against every other K of the band, and each K against the next K of the band.
"""
import os
os.environ["M1_ALIGNED"] = "0"
import argparse, collections, json, math, re, sys
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from scipy.stats import rankdata

R = "/mnt/hum01-rds/Basov/p91688di/"
OUT = R + "m1_textcheck/abstracts/"
TS = OUT + "textsim/"
G3 = R + "phase5_graphbrain/g3_v2/g3_test_v2.jsonl"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
K_JSON = HERE + "fit/results/stage2/stage2_analysis_K4.json"
FITS = R + "m1_fits/"
READINGS = ("whole", "focal")
VARIANTS = ("plain", "masked", "no_overlap")
NGRAM = 8
TOK = re.compile(r"[a-z0-9]+")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\[])")


# --------------------------------------------------------------------------------------------------- text features
def _words(s):
    return TOK.findall(s.lower())


def _grams(ws, n=NGRAM):
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def text():
    from textcheck.abstracts import matcher_modules, model_articles
    from sklearn.feature_extraction.text import TfidfVectorizer
    M = matcher_modules().Matcher()
    os.makedirs(TS, exist_ok=True)
    arts = model_articles(); pos = {a: i for i, a in enumerate(arts)}
    sents = {"whole": {}, "focal": {}}
    for l in open(OUT + "abstracts.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r["has_abstract"]:
            sents["whole"][r["pmcid"]] = [s for line in r["text"].split("\n") for s in SENT.split(line.strip()) if s.strip()]
    for l in open(OUT + "focal_text.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r["n"]:
            sents["focal"][r["pmcid"]] = [s["text"] for s in r["sentences"]]
    # 8-word sequences of the model's own input sentences (G3 units) of the articles with an abstract
    need = set(sents["whole"]); grams = collections.defaultdict(set); n_units = collections.Counter()
    pat = re.compile(r'"pmcid":\s*"(PMC\d+)"')
    with open(G3, encoding="utf-8") as fi:
        for line in fi:
            m = pat.search(line[:200])
            if not m or m.group(1) not in need:
                continue
            u = json.loads(line); grams[u["pmcid"]] |= _grams(_words(u["text"])); n_units[u["pmcid"]] += 1
    stats = {}
    for rd in READINGS:
        ids = sorted(sents[rd], key=pos.get)
        docs = {v: [] for v in VARIANTS}; nover = nsent = 0; words = []
        for a in ids:
            ss = sents[rd][a]
            keep = [s for s in ss if not (_grams(_words(s)) & grams[a])]
            nover += len(ss) - len(keep); nsent += len(ss)
            docs["plain"].append(" ".join(ss)); docs["no_overlap"].append(" ".join(keep))
            masked = []
            for s in ss:
                acc, _ = M.hits(s, True)
                for t, spn, _s in sorted(acc, key=lambda x: -x[1][0]):
                    s = s[:spn[0]] + " " + s[spn[1]:]
                masked.append(s)
            docs["masked"].append(" ".join(masked))
            words.append(len(_words(" ".join(ss))))
        np.save(TS + f"{rd}_articles.npy", np.array([pos[a] for a in ids]))
        np.save(TS + f"{rd}_words.npy", np.array(words))
        for v in VARIANTS:
            vec = TfidfVectorizer(lowercase=True, stop_words="english", sublinear_tf=True, min_df=2, max_df=0.5,
                                  token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9\-]+\b")
            X = vec.fit_transform(docs[v])
            sp.save_npz(TS + f"{rd}_{v}.npz", X.tocsr())
            stats[f"{rd}_{v}"] = dict(articles=len(ids), vocabulary=len(vec.vocabulary_), empty_docs=int((X.getnnz(1) == 0).sum()))
        stats[f"{rd}_sentences"] = nsent; stats[f"{rd}_sentences_with_8gram_overlap"] = nover
        stats[f"{rd}_articles_without_g3_units"] = sum(1 for a in ids if n_units[a] == 0)
    json.dump(stats, open(TS + "text_summary.json", "w"), indent=1)
    print(json.dumps(stats, indent=1))


# --------------------------------------------------------------------------------------------------- fits
def band():
    d = json.load(open(K_JSON))
    out = {}
    for a in (1, 2):
        o = d[f"approach_{a}"]
        Ks = sorted(int(k) for k in o["K_protocol_B1"]["band"])
        out[a] = dict(J=o["J_star"], Ks=Ks, r={K: o["K_curve"][str(K)]["r"] for K in Ks})
    return out


def _stage_dirs():
    return [FITS + s for s in ("stage1", "stage2", "stage2_K4")]


def fit_memberships(a, g, K, J, r):
    """Per converged fit of (approach a, group g, K, J, r): seed, article memberships P (n × K), article coverage."""
    from fit.stage2_analysis import _matching_dirs
    from fit.aggregate import load_fit, load_UZ, _rds_of
    from fit import measures as M
    out = []
    for d in _matching_dirs(_stage_dirs(), a, K, J, r):
        f = load_fit(d)
        if f["job"]["group"] != g or not f["result"]["converged"]:
            continue
        U, Z = load_UZ(d)
        P = M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()})["article"]["P"]
        cov = M.entity_coverage(U, Z, _rds_of(f["job"]))["article"]
        out.append((f["job"]["seed"], P, cov))
    return sorted(out, key=lambda x: x[0])


def _resid(y, Z):
    return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def partial(t_r, x_r, ctrl):
    """Spearman partial correlation: ranks already taken; ctrl = list of rank vectors (an intercept is added)."""
    Z = np.column_stack([np.ones(len(t_r))] + ctrl)
    a, b = _resid(t_r, Z), _resid(x_r, Z)
    return float(a @ b / math.sqrt((a @ a) * (b @ b)))


def unit(task):
    a, g, Ks, J, rmap = task
    from fit.measures import covered_entities
    F = {K: fit_memberships(a, g, K, J, rmap[K]) for K in Ks}
    res = dict(approach=a, group=g, fits={K: len(F[K]) for K in Ks}, readings={}, coverage={})
    covered = {K: covered_entities([{"article": c} for _, _, c in F[K]], 0.5)["article"] for K in Ks if F[K]}
    for rd in READINGS:
        idx = np.load(TS + f"{rd}_articles.npy"); words = np.load(TS + f"{rd}_words.npy")
        # coverage of the reading's text per community
        cv = {}
        for K in Ks:
            rows = []
            for _, P, _ in F[K]:
                tot = P.sum(0); share = P[idx].sum(0) / np.maximum(tot, 1e-300)
                rows.append(share)
            if rows:
                S = np.vstack(rows); overall = len(idx) / F[K][0][1].shape[0]
                cv[K] = dict(min=float(S.min(1).mean()), median=float(np.median(S, 1).mean()), max=float(S.max(1).mean()),
                             below_half_overall=float((S < overall / 2).sum(1).mean()), overall=overall)
        res["coverage"][rd] = cv
        comps = sorted({(Ks[0], K) for K in Ks[1:]} | {(Ks[i], Ks[i + 1]) for i in range(len(Ks) - 1)})
        C = {}                       # K -> seeds ("all", "A" = seeds 1-3, "B" = seeds 4-5) -> mean co-membership (float32)
        for K in Ks:
            if not F[K]:
                continue
            C[K] = {}
            for w in ("all", "A", "B"):
                Ps = [P[idx].astype(np.float32) for s_, P, _ in F[K] if w == "all" or (s_ <= 3) == (w == "A")]
                C[K][w] = sum(P_ @ P_.T for P_ in Ps) / max(len(Ps), 1)
        out = {}
        for v in VARIANTS:
            X = sp.load_npz(TS + f"{rd}_{v}.npz")
            Tfull = (X @ X.T).toarray()
            outv = {"level": {}, "comparisons": {}}
            for K in Ks:
                if K not in covered:
                    continue
                sel = covered[K][idx]
                iu = np.triu_indices(int(sel.sum()), 1)
                outv["level"][K] = dict(articles=int(sel.sum()),
                                        rho=float(np.corrcoef(rankdata(Tfull[np.ix_(sel, sel)][iu]), rankdata(C[K]["all"][np.ix_(sel, sel)][iu]))[0, 1]))
            for Ks_, Kl in comps:
                if Ks_ not in covered or Kl not in covered:
                    continue
                sel = covered[Ks_][idx] & covered[Kl][idx]
                n = int(sel.sum()); iu = np.triu_indices(n, 1)
                pick = lambda K, w: rankdata(C[K][w][np.ix_(sel, sel)][iu])
                t = rankdata(Tfull[np.ix_(sel, sel)][iu])
                lw = np.log(np.maximum(words[sel], 1)); size = rankdata(lw[iu[0]] + lw[iu[1]])
                cs, cl, csA, csB, clB = pick(Ks_, "all"), pick(Kl, "all"), pick(Ks_, "A"), pick(Ks_, "B"), pick(Kl, "B")
                rep, spl = partial(t, csB, [csA, size]), partial(t, clB, [csA, size])
                outv["comparisons"][f"{Ks_}-{Kl}"] = dict(articles=n, pairs=len(t), increment=partial(t, cl, [cs, size]),
                                                          reverse=partial(t, cs, [cl, size]), replicate=rep, split_inc=spl,
                                                          excess=spl - rep)
            out[v] = outv
        res["readings"][rd] = out
        del C
    return res


def summarise(rows):
    def ms(x):
        x = np.array(x, float)
        return dict(mean=float(x.mean()), se=float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, groups=len(x))
    S = {}
    for a in sorted({r["approach"] for r in rows}):
        ra = [r for r in rows if r["approach"] == a]
        sa = {"fits": {}, "coverage": {}, "readings": {}}
        for K in ra[0]["fits"]:
            sa["fits"][K] = int(sum(r["fits"][K] for r in ra))
        for rd in READINGS:
            sa["coverage"][rd] = {K: {q: ms([r["coverage"][rd][K][q] for r in ra if K in r["coverage"][rd]])
                                      for q in ("min", "median", "max", "below_half_overall")}
                                  for K in ra[0]["coverage"][rd]}
            sa["readings"][rd] = {}
            for v in VARIANTS:
                lv = {K: ms([r["readings"][rd][v]["level"][K]["rho"] for r in ra if K in r["readings"][rd][v]["level"]])
                      for K in ra[0]["readings"][rd][v]["level"]}
                cp = {}
                for c in ra[0]["readings"][rd][v]["comparisons"]:
                    xs = [r["readings"][rd][v]["comparisons"][c] for r in ra if c in r["readings"][rd][v]["comparisons"]]
                    cp[c] = {q: ms([x[q] for x in xs]) for q in ("increment", "reverse", "replicate", "split_inc", "excess")}
                    cp[c]["articles_mean"] = float(np.mean([x["articles"] for x in xs]))
                sa["readings"][rd][v] = {"level": lv, "comparisons": cp}
        S[f"approach_{a}"] = sa
    return S


def run(args):
    B = band()
    tasks = []
    for a in ([args.approach] if args.approach else (1, 2)):
        Ks = [K for K in B[a]["Ks"] if not args.K or K in args.K]
        for g in (args.groups if args.groups is not None else range(10)):          # hold-out groups 0-9 (plan.py)
            tasks.append((a, g, Ks, B[a]["J"], B[a]["r"]))
    with Pool(args.workers) as p:
        rows = []
        for res in p.imap_unordered(unit, tasks):
            rows.append(res); print(f"  approach {res['approach']} group {res['group']} done ({len(rows)}/{len(tasks)})", flush=True)
    rows.sort(key=lambda r: (r["approach"], r["group"]))
    out = dict(band={a: B[a] for a in B}, per_group=rows, summary=summarise(rows))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    json.dump(out, open(args.out, "w"), indent=1, default=lambda x: x.tolist() if isinstance(x, np.ndarray) else str(x))
    print("wrote", args.out)


def report(path):
    """Markdown tables from the run's JSON: per approach and reading, the comparisons (mean ± SE over hold-out groups)."""
    d = json.load(open(path)); S = d["summary"]
    f = lambda x: "—" if x is None else f"{x['mean']:+.4f} ± {x['se']:.4f}"
    lines = []
    for a, sa in S.items():
        for rd in READINGS:
            lines.append(f"\n### {a}, {rd} text\n")
            lines.append("| comparison | variant | increment | reverse | replicate | split increment | excess | articles |")
            lines.append("|---|---|---|---|---|---|---|---|")
            for v in VARIANTS:
                for c, x in sa["readings"][rd][v]["comparisons"].items():
                    lines.append(f"| {c} | {v} | {f(x['increment'])} | {f(x['reverse'])} | {f(x['replicate'])} | "
                                 f"{f(x['split_inc'])} | {f(x['excess'])} | {x['articles_mean']:.0f} |")
            lines.append("\n| K | level plain | level masked | level no_overlap | coverage min | median | max | communities < half |")
            lines.append("|---|---|---|---|---|---|---|---|")
            for K in sa["readings"][rd]["plain"]["level"]:
                cv = sa["coverage"][rd].get(K) or sa["coverage"][rd].get(str(K))
                lv = [sa["readings"][rd][v]["level"].get(K) for v in VARIANTS]
                lines.append(f"| {K} | " + " | ".join(f(x) for x in lv) + " | " +
                             " | ".join(f"{cv[q]['mean']:.3f}" for q in ("min", "median", "max", "below_half_overall")) + " |")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("text", "run", "report"))
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--approach", type=int)
    ap.add_argument("--groups", type=lambda s: [int(x) for x in s.split(",")])
    ap.add_argument("--K", type=lambda s: [int(x) for x in s.split(",")])
    ap.add_argument("--out", default=HERE + "fit/results/stage2/abstract_similarity.json")
    a = ap.parse_args()
    if a.cmd == "text":
        text()
    elif a.cmd == "report":
        report(a.out)
    else:
        run(a)


if __name__ == "__main__":
    main()
