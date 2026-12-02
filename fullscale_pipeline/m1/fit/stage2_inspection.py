# Stage-2 inspection material for the K choice (owner 2026-12-01: "yes, prepare the inspection material for those K";
# RL-457). Approach 1 K 5 / 8 / 13, approach 2 K 5 / 9 / 13; J* = binary journal matrix at each K's r* (stage 1 for coarse
# K, stage 2 for K 9). Saved fits only; public metadata only (titles from the OpenAlex cache, journal names from the NLM
# catalogue); authors and organisations as counts, no names (owner: confidential data stay on the cluster).
# Per (approach, K): hold-out group 1 (index 0), the seed with the lowest final data loss = the shown fit. Per community:
#   size = mean article membership m_k = Σ_i p_ik ÷ n_articles; member counts per facet (membership ≥ 0.3; core ≥ 0.5);
#   reproducibility = for each of the group's other 4 seeds the largest cosine between this community's article
#   membership column and any of that seed's columns, mean over the 4 seeds (1 = found again exactly); chance = the same
#   with that seed's articles shuffled (20 shuffles per seed), since non-negative columns have cosine > 0 by chance;
#   origin at the previous inspected K = share of this community's article membership mass that sits in each community of
#   the previous K's shown fit (Σ_i p_ik(prev) p_ik' ÷ Σ_i p_ik'), largest first;
#   leading journals = share of the community's article membership mass per journal (top 3);
#   top articles = largest membership mass Y_ik in k (many shares are 1.00, so ranking by share alone is arbitrary);
#   characteristic child hyperedges = share ≥ 0.5 in k, largest mass in k first (generic words drop out).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_inspection fit/results/stage2/inspection
import os, sys, json
os.environ.setdefault("M1_ALIGNED", "0")
import numpy as np
from . import stage2_analysis as S, d1_extra as X, measures as M, data as D
from .aggregate import load_fit, load_UZ

SETS = {1: (5, 8, 13), 2: (5, 9, 13)}
GROUP = 0
N_ART, N_CHILD = 8, 12
SOCIAL = {1: ("author", "organisation"), 2: ("organisation",)}
FACET_NAME = {"article": "articles", "child": "child hyperedges", "parent": "parent hyperedges", "journal": "journals",
              "author": "authors", "organisation": "organisations"}


def _final_loss(f):
    dl = f["result"]["data_loss_history"][-1]
    return dl[-1] if isinstance(dl, (list, tuple)) else dl


def _wm(f):
    U, Z = load_UZ(f["dir"])
    return M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def _cos_best(Pa, Pb):
    A = Pa / np.maximum(np.linalg.norm(Pa, axis=0), 1e-300); B = Pb / np.maximum(np.linalg.norm(Pb, axis=0), 1e-300)
    return (A.T @ B).max(1)


def cell(a, K, r, rep_prev):
    dirs = [os.path.join(S.ROOT, "stage2"), os.path.join(S.ROOT, "stage1"), os.path.join(S.ROOT, "stage2_K4")]
    fits = [load_fit(d) for d in S._matching_dirs(dirs, a, K, "J2", r)]
    fits = [f for f in fits if f["job"]["group"] == GROUP and f["result"]["converged"]]
    fits.sort(key=_final_loss); shown = fits[0]
    wm = _wm(shown); P = wm["article"]["P"]; Ya = wm["article"]["Y"]; Pc = wm["child"]["P"]; Yc = wm["child"]["Y"]
    others = [_wm(f)["article"]["P"] for f in fits[1:]]
    repro = np.mean([_cos_best(P, Po) for Po in others], axis=0) if others else np.full(K, np.nan)
    rng = np.random.default_rng([a, K, 107])          # chance: the same, with the other seed's articles shuffled (rows)
    chance = np.mean([_cos_best(P, Po[rng.permutation(len(Po))]) for Po in others for _ in range(20)], axis=0)
    b, jour = X._build_journal(shown["job"].get("build") or D.BUILD)
    n = P.shape[0]; size = P.sum(0) / n
    origin = None
    if rep_prev is not None:
        O = rep_prev.T @ P                                   # K_prev × K
        origin = O / np.maximum(P.sum(0), 1e-300)
    comms = []
    for k in np.argsort(-size):
        members = {fa: {"ge_0.3": int((wm[fa]["P"][:, k] >= 0.3).sum()), "ge_0.5": int((wm[fa]["P"][:, k] >= 0.5).sum())}
                   for fa in ("article", "child", "parent", "journal") + SOCIAL[a]}
        js = np.bincount(jour[jour >= 0], weights=P[jour >= 0, k], minlength=len(b.index["journals"])) / max(P[:, k].sum(), 1e-300)
        topj = [(b.index["journals"][j], float(js[j])) for j in np.argsort(-js)[:3]]
        top = np.argsort(-Ya[:, k])[:N_ART]
        cand = np.nonzero(Pc[:, k] >= 0.5)[0]; ch = cand[np.argsort(-Yc[cand, k])[:N_CHILD]]
        e = {"k": int(k), "size": float(size[k]), "reproducibility": float(repro[k]), "chance": float(chance[k]), "members": members,
             "leading_journals": topj,
             "top_articles": [{"pmcid": b.index["articles"][i], "share": float(P[i, k]),
                               "journal_nlm": b.index["journals"][jour[i]] if jour[i] >= 0 else None} for i in top],
             "children": [{"atoms": b.index["child_atoms"][b.index["children"][i]], "share": float(Pc[i, k])} for i in ch]}
        if origin is not None:
            o = origin[:, k]; idx = np.argsort(-o)
            e["origin"] = [(int(i), float(o[i])) for i in idx[:3] if o[i] >= 0.1]
        comms.append(e)
    return {"approach": a, "K": K, "r": r, "group": GROUP + 1, "seed": shown["job"]["seed"],
            "seeds_compared": [f["job"]["seed"] for f in fits[1:]], "communities": comms}, P


def to_md(a, cells, meta):
    pmid, tit, jn = meta
    title = lambda p: (tit.get(pmid.get(p, ""), "") or "(title not in the OpenAlex cache)").replace("|", "/")
    jname = lambda x: ((jn.get(x) or x or "—").rstrip(".")).replace("|", "/")
    md = [f"# Stage-2 inspection material — approach {a}", "",
          "**Purpose.** Choose K for this approach (K₁ for approach 1, K₂ for approach 2) among the candidates of the K protocol "
          "(existence flat inside the band; value and stability fall with K). Shown: "
          + ", ".join(f"K {c['K']} (r* {c['r']})" for c in cells) + "; binary journal matrix (J*).", "",
          "**What is shown.** Hold-out group 1; of its 5 seeds the fit with the lowest final data loss. Communities in order of "
          "size. *Size* = mean article membership m_k (share of all article membership in the community). *Members* = entities "
          "with membership ≥ 0.3 (core ≥ 0.5 in brackets). *Reproducibility* = largest cosine between this community's article "
          "membership column and any community of each of the group's other 4 seeds, mean over the 4 (1 = found again exactly); "
          "*chance* = the same after shuffling the other seeds' articles (non-negative columns overlap by chance). "
          "*Origin* = where the community's article membership mass sits in the previous K's shown fit (communities with ≥ 10 %). "
          "*Leading journals* = share of the community's article membership mass per journal. Articles are ranked by the "
          "membership mass they carry in the community; *share* = their membership share in it. Child hyperedges: share ≥ 0.5 in "
          "the community, largest mass first. Authors and organisations appear as counts only.", ""]
    md += ["## Overview", "", "| K | Community | Size | Reproducibility (chance) | Member articles | Member child hyperedges | "
           + " | ".join(f"Member {FACET_NAME[s]}" for s in SOCIAL[a]) + " | Origin (previous K) | Leading journal |",
           "|---|---|---|---|---|---|" + "---|" * len(SOCIAL[a]) + "---|---|"]
    for c in cells:
        for e in c["communities"]:
            m = e["members"]
            md.append(f"| {c['K']} | {e['k']} | {e['size']:.3f} | {e['reproducibility']:.2f} ({e['chance']:.2f}) | {m['article']['ge_0.3']} ({m['article']['ge_0.5']}) | "
                      f"{m['child']['ge_0.3']} ({m['child']['ge_0.5']}) | "
                      + " | ".join(f"{m[s]['ge_0.3']} ({m[s]['ge_0.5']})" for s in SOCIAL[a]) + " | "
                      + (", ".join(f"{i} ({v:.0%})" for i, v in e["origin"]) if e.get("origin") else "—") + " | "
                      + f"{jname(e['leading_journals'][0][0])} ({e['leading_journals'][0][1]:.0%}) |")
    for c in cells:
        md += ["", f"## K {c['K']} (r* {c['r']}) — seed {c['seed']} of hold-out group {c['group']}"]
        for e in c["communities"]:
            md += ["", f"### K {c['K']} · community {e['k']} — size {e['size']:.3f}, reproducibility {e['reproducibility']:.2f} (chance {e['chance']:.2f})"
                   + (f"; origin " + ", ".join(f"K {cells[cells.index(c) - 1]['K']} community {i} ({v:.0%})" for i, v in e["origin"]) if e.get("origin") else ""),
                   "", "Leading journals: " + "; ".join(f"{jname(j)} {v:.0%}" for j, v in e["leading_journals"]), "",
                   "| Article | Title | Journal | Share |", "|---|---|---|---|"]
            for t in e["top_articles"]:
                md.append(f"| {t['pmcid']} | {title(t['pmcid'])} | {jname(t['journal_nlm'])} | {t['share']:.2f} |")
            md += ["", "Characteristic child hyperedges: " + ("; ".join(
                f"{' '.join(ch['atoms']) if isinstance(ch['atoms'], list) else ch['atoms']} ({ch['share']:.2f})" for ch in e["children"]) or "—")]
    return "\n".join(md) + "\n"


def main():
    out_dir = sys.argv[1]; os.makedirs(out_dir, exist_ok=True)
    # RL-468 (owner 2026-12-02): --sets "1:4,6 2:4,6,9" and the K-4 report (K 4 at its r*); default as RL-457
    global SETS
    rep_path = "fit/results/stage2/stage2_analysis.json"
    if "--sets" in sys.argv:
        SETS = {int(x.split(":")[0]): tuple(int(k) for k in x.split(":")[1].split(",")) for x in sys.argv[sys.argv.index("--sets") + 1].split()}
        rep_path = "fit/results/stage2/stage2_analysis_K4.json"
    rep = json.load(open(rep_path))
    meta = X._metadata(); allc = {}
    for a, Ks in SETS.items():
        curve = rep[f"approach_{a}"]["K_curve"]; prev = None; cells = []
        for K in Ks:
            c, P = cell(a, K, float(curve[str(K)]["r"]), prev); cells.append(c); prev = P
            print(f"approach {a} K {K}: seed {c['seed']}, {len(c['communities'])} communities", flush=True)
        open(os.path.join(out_dir, f"inspection_approach{a}.md"), "w").write(to_md(a, cells, meta))
        allc[f"approach_{a}"] = cells
    json.dump(allc, open(os.path.join(out_dir, "inspection.json"), "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
