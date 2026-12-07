# (h2) Planted worlds fitted with every core held diagonal (stage planted_offdiag_diag; ticket 107; owner 2026-12-06:
# "I approve tests a-f as well as g-h"; jobs RL-511; readings RL-513). Reads the planted readings
# (fit/planted_offdiag_analysis.py) of both stages; no fitting.
# Per world (fitted truth, density x 1, world seeds 1-5; carriers child x article and article x article at rho 0.3 / 0.6
# and the no-link world): the diagonal fit is paired with the production-start fit of the same world (stage
# planted_offdiag) and, where it exists, with the truth-start fit (RL-503). Read: final training data loss differences
# (diagonal - production; truth start - production), the production fit's core recovery (fitted / planted off-diagonal
# share of the carrier's reconstructed tie weight), smallest and mean matched cosine (fitted vs planted communities) of
# each fit. Reference for the loss difference: the no-link worlds, where the planted cores are diagonal, so diagonal -
# production there is what holding the cores diagonal costs when no community link was planted.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.planted_diag_analysis
import json
from collections import defaultdict
import numpy as np

RES = "fit/results"
OUT = f"{RES}/planted_offdiag_diag/planted_diag_comparison"


def key(w):
    return (w["truth"], w["world_seed"], w["link_relation"], w["rho"], w["density"])


def main():
    prod, truth = {}, {}
    for o in json.load(open(f"{RES}/planted_offdiag/readings.json"))["per_fit"]:
        w = o["world"]
        if w.get("lambda_child") == 0:
            continue
        (prod if w["start"] == "production" else truth if w["start"] == "truth" else {})[key(w)] = o
    diag = {key(o["world"]): o for o in json.load(open(f"{RES}/planted_offdiag_diag/readings.json"))["per_fit"]}
    cells = defaultdict(list)
    for k, o in sorted(diag.items()):
        p = prod.get(k); t = truth.get(k)
        lr = k[2]
        row = {"world_seed": k[1], "diag_loss": o["final_data_loss"], "converged": o["converged"], "epochs": o["epochs"],
               "diag_min_cos": o["min_cosine"], "diag_mean_cos": o["mean_cosine"]}
        if p:
            row.update(prod_loss=p["final_data_loss"], d_diag=o["final_data_loss"] - p["final_data_loss"],
                       prod_min_cos=p["min_cosine"], prod_mean_cos=p["mean_cosine"])
            if lr != "none":
                x = p["relations"][lr]
                row["prod_recovery"] = x["offdiag_share_fit"] / x["offdiag_share_planted"] if x["offdiag_share_planted"] > 0 else None
                row["planted_share"] = x["offdiag_share_planted"]
                row["diag_offdiag_share"] = o["relations"][lr]["offdiag_share_fit"]
        if t and p:
            row.update(d_truth=t["final_data_loss"] - p["final_data_loss"], truth_min_cos=t["min_cosine"])
            if lr != "none":
                x = t["relations"][lr]
                row["truth_recovery"] = x["offdiag_share_fit"] / x["offdiag_share_planted"] if x["offdiag_share_planted"] > 0 else None
        cells[(lr, k[3])].append(row)
    log, S = [], {}
    for (lr, rho), rows in sorted(cells.items(), key=lambda t: (t[0][0] != "none", t[0])):
        f = lambda q: [r[q] for r in rows if r.get(q) is not None]
        S[f"{lr}|{rho}"] = rows
        dd, dt = f("d_diag"), f("d_truth")
        log.append(f"{lr:<18} rho {rho}: worlds {len(rows)}, converged {sum(r['converged'] for r in rows)}; "
                   f"diag - production data loss " + " ".join(f"{x:+.1f}" for x in dd) + f" (mean {np.mean(dd):+.1f})"
                   + ("" if not dt else "; truth start - production " + " ".join(f"{x:+.1f}" for x in dt) + f" (mean {np.mean(dt):+.1f})"))
        if lr != "none":
            log.append(f"    production recovery " + " ".join(f"{x:.2f}" for x in f("prod_recovery"))
                       + ("" if not f("truth_recovery") else " | truth-start recovery " + " ".join(f"{x:.2f}" for x in f("truth_recovery")))
                       + f" | planted off-diag share {np.mean(f('planted_share')):.3f}")
        log.append(f"    min matched cosine: diagonal " + " ".join(f"{x:.2f}" for x in f("diag_min_cos"))
                   + " | production " + " ".join(f"{x:.2f}" for x in f("prod_min_cos"))
                   + ("" if not f("truth_min_cos") else " | truth start " + " ".join(f"{x:.2f}" for x in f("truth_min_cos"))))
    json.dump(S, open(OUT + ".json", "w"), indent=1, default=float)
    open(OUT + ".log", "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
