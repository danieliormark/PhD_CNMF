# F8 (2/3) — job lists for the M1 stages (ticket 107; staged plan plans/ticket107_layer2/test_architecture.txt).
# A job is a dict of every setting of one fit; run_fit.job_id hashes it, so a job list can be re-submitted and finished
# fits are skipped. Lists for later stages are added when their inputs (chosen loss, λ values, J*) are decided.
# Usage: python -m fit.plan checkpoint3 > jobs_checkpoint3.jsonl   (or stage0_pass1 --seeds S)
import argparse, json, os, sys

PROVISIONAL_FRACTION = {2: 0.03, 1: 0.01}            # largest-stable rule, provisional (2026-11-10); kept for checkpoint 3
FRACTION = {2: 0.03, 1: 0.03}                        # DECIDED 2026-11-13 (owner: "I approve option b for the fraction rule/learning rate"): rule from the smallest fraction converging at every K (0.02), RL-218/219
COARSE_K = (3, 5, 8, 13, 20)


def job(stage, approach, group, K, beta, seed, frac, start="nndsvd_sub0.8", dtype="float64", terms=None, arm=None,
        max_epochs=5000, lr_mode="recompute", warmup=300):
    return {"stage": stage, "approach": approach, "group": group, "K": K, "beta": beta, "seed": seed, "frac": frac,
            "start": start, "dtype": dtype, "terms": terms or {}, "arm": arm or {}, "max_epochs": max_epochs,
            "lr_mode": lr_mode, "warmup": warmup}


def checkpoint3():
    """Checkpoint 3 on CSF3 (decided 2026-11-09/10): hold-out group 0 (the first group), approach 1, K = 5 and 20,
    3 seeds, terms off. (i) fraction check: both losses × 0.01/0.02/0.03 (36 fits; also the timing); (ii) start
    comparison at the provisional fraction: plain NNDSVD and random (24 fits; the hybrid comes from (i));
    (iii) float32 at the provisional fraction (12 fits; float64 counterparts from (i)). 72 fits."""
    out = []
    for beta in (2, 1):
        for K in (5, 20):
            for s in (1, 2, 3):
                for f in (0.01, 0.02, 0.03):
                    out.append(job("checkpoint3", 1, 0, K, beta, s, f))
                for st in ("nndsvd", "random"):
                    out.append(job("checkpoint3", 1, 0, K, beta, s, PROVISIONAL_FRACTION[beta], start=st))
                out.append(job("checkpoint3", 1, 0, K, beta, s, PROVISIONAL_FRACTION[beta], dtype="float32"))
    return out


def stage0_pass1(seeds):
    """Stage 0 pass 1 (decided 2026-11-05/06): both losses × both approaches × coarse K × hold-out groups 1–5 (indices
    0–4) × S seeds, J2, A0, every in-loop term off, hybrid start, fraction per loss (FRACTION, 2026-11-13), float32 (decided 2026-11-11)."""
    return [job("stage0_pass1", a, g, K, beta, s, FRACTION[beta], dtype="float32")
            for a in (1, 2) for beta in (2, 1) for K in COARSE_K for g in range(5) for s in range(1, seeds + 1)]


def kl_fraction_extension():
    """KL fraction grid extension (owner 2026-11-12: "write the test for KL at 0.05 and 0.1. Maybe also at 0.075"): KL,
    fractions 0.05 / 0.075 / 0.1, K = 5 and 20, 3 seeds, hybrid start, float64 (to compare with checkpoint 3's float64
    reference at 0.03 under the same arithmetic), hold-out group 1, approach 1, terms off. 18 fits; stage name
    "checkpoint3" so the checkpoint-3 analysis reads them with the earlier fits."""
    return [job("checkpoint3", 1, 0, K, 1, s, f) for f in (0.05, 0.075, 0.1) for K in (5, 20) for s in (1, 2, 3)]


TIMING_ARMS = {                                   # one value per term; values do not matter for the cost per epoch
    "off": {},
    "w_regulariser": {"lambda_child": 0.1},
    "floor": {"floor": {"lambda": 0.1, "gamma": 0.8, "omega": 1.0, "beta_w": 0.0}},
    "floor_with_W": {"floor": {"lambda": 0.1, "gamma": 0.8, "omega": 1.0, "beta_w": 0.5}},
    "ceiling": {"ceiling": {"lambda": 0.1, "rho": 1.0, "beta_w": 0.0, "facets": ["child", "article"]}},
    "o3": {"o3": {"lambda": 0.1}},
    "all": {"lambda_child": 0.1, "floor": {"lambda": 0.1, "gamma": 0.8, "omega": 1.0, "beta_w": 0.5},
            "ceiling": {"lambda": 0.1, "rho": 1.0, "beta_w": 0.5, "facets": ["child", "article"]}, "o3": {"lambda": 0.1}},
}


def timing_terms():
    """Timing test with the in-fit terms on (owner 2026-11-13: "I am ready to submit the timing job"): cost per epoch of
    each term, before (epochs < 300, terms off) and after the warm-up, at the stage settings (fraction 0.03, float32,
    hybrid start, approach 1, hold-out group 1, seed 1); both losses × K = 5, 20 × 7 arms = 28 fits, each stopped at
    900 epochs (300 warm-up + 600 with terms). Term values are placeholders: they set the cost, not a calibration."""
    return [dict(job("timing_terms", 1, 0, K, beta, 1, FRACTION[beta], dtype="float32", terms=t, arm={"timing": name},
                     max_epochs=900), tol=0.0)                     # tol 0: no early stop, every fit runs 900 epochs
            for beta in (2, 1) for K in (5, 20) for name, t in TIMING_ARMS.items()]


def stage0_extension(root="/mnt/hum01-rds/Basov/p91688di/m1_fits"):
    """Stage 0 pass 1 extension (owner 2026-11-14, decisions 1 and 2): (i) the pre-registered K = 32 (every loss's band
    reached 20): both approaches × both losses × groups 1–5 × 10 seeds = 200 fits; (ii) the 13 squared-error approach-1
    K = 13 fits that reached the 5,000-epoch ceiling, rerun from the same start. Both with an 8,000-epoch ceiling (a
    ceiling only; aggregate.latest_fits lets a rerun replace its original)."""
    import glob
    out = [job("stage0_pass1", a, g, 32, beta, s, FRACTION[beta], dtype="float32", max_epochs=8000)
           for a in (1, 2) for beta in (2, 1) for g in range(5) for s in range(1, 11)]
    for d in sorted(glob.glob(os.path.join(root, "stage0_pass1", "*", "result.json"))):
        r = json.load(open(d)); j = json.load(open(os.path.join(os.path.dirname(d), "spec.json")))["job"]
        if (j["approach"], j["beta"], j["K"]) == (1, 2, 13) and not r["converged"]:
            out.append(dict(j, max_epochs=8000))
    return out


def stage0_pass2(basis="/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass2_lambda_basis_v2.json"):
    """Stage 0 pass 2, λ_child per loss (decided 2026-11-06; owner 2026-11-14/16): the contrast form R ÷ S (option B,
    terms.WordSimilarityContrast, adopted 2026-11-16 after the A/B test RL-237); each loss at its own K* (squared error
    20, KL 13), both approaches; λ_child = r × (data loss ÷ (R ÷ S)) from the pass-1 λ = 0 fits (pass2_lambda.py, hold-out
    group 1, mean over 10 seeds); r per loss (2026-11-16): squared error {0.003, 0.01, 0.03}, KL {0.03, 0.1, 0.3};
    groups 1–5 × 10 seeds; fraction 0.03, float32, hybrid start, warm-up 300, 8,000-epoch ceiling. 600 fits. r = 1 for KL
    only if r = 0.3 is chosen (owner told before submission)."""
    b = json.load(open(basis))
    kstar = {2: 20, 1: 13}
    grid = {2: (0.003, 0.01, 0.03), 1: (0.03, 0.1, 0.3)}
    out = []
    for a in (1, 2):
        for beta in (2, 1):
            e = b[f"{a}_{beta}"]
            for r in grid[beta]:
                lam = r * e["data_loss"] / e["Rc"]
                out += [job("stage0_pass2", a, g, kstar[beta], beta, s, FRACTION[beta], dtype="float32",
                            terms={"lambda_child": lam, "w_form": "contrast"}, arm={"r": r}, max_epochs=8000)
                        for g in range(5) for s in range(1, 11)]
    return out


def stage0_pass2_kl_r1(basis="/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass2_lambda_basis_v2.json"):
    """Highest-grid-value rule for KL (decided 2026-11-14; fired in pass 2, RL-244; owner 2026-11-16: "I approve the KL
    r = 1 extension; prepare the job"): KL at r = 1, everything else as stage0_pass2 (contrast form, K* = 13, both
    approaches, groups 1–5 × 10 seeds, fraction 0.03, float32, hybrid start, warm-up 300, 8,000-epoch ceiling). Stage name
    stage0_pass2, so the λ rule reads it with the other r. 100 fits."""
    b = json.load(open(basis))
    out = []
    for a in (1, 2):
        e = b[f"{a}_1"]
        lam = 1.0 * e["data_loss"] / e["Rc"]
        out += [job("stage0_pass2", a, g, 13, 1, s, FRACTION[1], dtype="float32",
                    terms={"lambda_child": lam, "w_form": "contrast"}, arm={"r": 1.0}, max_epochs=8000)
                for g in range(5) for s in range(1, 11)]
    return out


def stage0_pass2_se_r01(basis="/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass2_lambda_basis_v2.json"):
    """Squared error at r = 0.1 (owner 2026-11-16: "I approve your proposal b for the values of r"): squared error chose
    its highest grid value r = 0.03 in pass 2 (RL-244); r = 0.1 is fitted, everything else as stage0_pass2 (contrast form,
    K* = 20, both approaches, groups 1–5 × 10 seeds, fraction 0.03, float32, hybrid start, warm-up 300, 8,000-epoch
    ceiling). Stage name stage0_pass2, so the λ rule reads it with the other r. 100 fits."""
    b = json.load(open(basis))
    out = []
    for a in (1, 2):
        e = b[f"{a}_2"]
        lam = 0.1 * e["data_loss"] / e["Rc"]
        out += [job("stage0_pass2", a, g, 20, 2, s, FRACTION[2], dtype="float32",
                    terms={"lambda_child": lam, "w_form": "contrast"}, arm={"r": 0.1}, max_epochs=8000)
                for g in range(5) for s in range(1, 11)]
    return out


def w_form_test(basis="/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass2_lambda_basis_v2.json"):
    """Test of the two remedies for the flattening of tied child hyperedges (RL-234; owner 2026-11-15: "test both options
    a and b independently and separately"), each against the pass-1 λ = 0 fits with the same seed and group:
    option A — decided form R, λ = r × data loss ÷ R;
    option B — contrast form R_c = R ÷ S (terms.WordSimilarityContrast), λ = r × data loss ÷ R_c;
    the same grid r ∈ {0.001, 0.003, 0.01, 0.03, 0.1} for both (r = the term's size relative to the data loss at the λ = 0
    solution, so equal r means equal starting strength; 0.1 already flattened tied children under A in 340 epochs).
    Approach 1, each loss at its K* (squared error 20, KL 13), hold-out group 1 (index 0), seeds 1–3, fraction 0.03,
    float32, hybrid start, warm-up 300, 8,000-epoch ceiling. 60 fits. A test, not the pass-2 calibration."""
    b = json.load(open(basis))
    kstar = {2: 20, 1: 13}
    out = []
    for beta in (2, 1):
        e = b[f"1_{beta}"]
        grid = (0.001, 0.003, 0.01, 0.03, 0.1)
        arms = [("A", r, r * e["data_loss"] / e["R"], {}) for r in grid]
        arms += [("B", r, r * e["data_loss"] / e["Rc"], {"w_form": "contrast"}) for r in grid]
        for opt, r, lam, extra in arms:
            out += [job("w_form_test", 1, 0, kstar[beta], beta, s, FRACTION[beta], dtype="float32",
                        terms=dict({"lambda_child": lam}, **extra), arm={"option": opt, "r": r}, max_epochs=8000)
                    for s in (1, 2, 3)]
    return out


def binary_test():
    """Binary test (owner 2026-11-16: "make the binary test first"; corrected reading 2026-11-16): fits on data where every
    visible tie value is 1 (data.fit_data binary=True), all terms off, compared with the pass-1 weighted λ = 0 fits of the
    same seed: held-out existence (does fitting the values cost existence prediction, and how much) and held-out value
    (can a fit that never saw the values rank them as well as the weighted fit). Approach 1, both losses at K*
    (squared error 20, KL 13), hold-out group 1 (index 0), seeds 1–3, fraction 0.03, float32, hybrid start, 8,000-epoch
    ceiling. 6 fits."""
    kstar = {2: 20, 1: 13}
    return [job("binary_test", 1, 0, kstar[beta], beta, s, FRACTION[beta], dtype="float32", arm={"binary": True},
                max_epochs=8000) for beta in (2, 1) for s in (1, 2, 3)]


def swap_bare():
    """Bare graded cross-domain swap (decided 2026-11-08/09; run alongside pass 2, owner 2026-11-16): a fraction p of
    articles has its identities permuted, within social-degree bands, in the social relations only (worlds.graded_swap;
    swap seed = fit seed, so the articles chosen at a smaller p are a subset of those at a larger p). p ∈ {0.25, 0.5,
    0.75, 1}; p = 0 = the pass-1 fits of the same group and seeds. Terms off, each loss at K* (squared error 20, KL 13),
    both approaches, hold-out group 1 (index 0), seeds 1–10, fraction 0.03, float32, hybrid start, 8,000-epoch ceiling.
    160 fits. Read by fit/swap_analysis.py."""
    kstar = {2: 20, 1: 13}
    return [job("swap_bare", a, 0, kstar[beta], beta, s, FRACTION[beta], dtype="float32", arm={"swap_p": p},
                max_epochs=8000)
            for a in (1, 2) for beta in (2, 1) for p in (0.25, 0.5, 0.75, 1.0) for s in range(1, 11)]


def swap_followup():
    """Swap follow-ups at p = 1 (decided 2026-11-08 as conditional on "no change"; owner 2026-11-17: "I actually do not
    object testing in parallel different options"). (i) one band for all articles (no degree bands), each loss at K*;
    (ii) degree bands as before, at the next coarse K above K* (squared error 32, KL 20; their p = 0 references are the
    pass-1 fits of hold-out group 1, seeds 1–10). Both approaches, hold-out group 1, seeds 1–10, terms off, as swap_bare.
    80 fits. Stage "swap_bare", so swap_analysis reads them beside the bare swap."""
    kstar = {2: 20, 1: 13}; kup = {2: 32, 1: 20}
    out = [job("swap_bare", a, 0, kstar[beta], beta, s, FRACTION[beta], dtype="float32",
               arm={"swap_p": 1.0, "swap_single_band": True}, max_epochs=8000)
           for a in (1, 2) for beta in (2, 1) for s in range(1, 11)]
    out += [job("swap_bare", a, 0, kup[beta], beta, s, FRACTION[beta], dtype="float32", arm={"swap_p": 1.0}, max_epochs=8000)
            for a in (1, 2) for beta in (2, 1) for s in range(1, 11)]
    return out


def start_test():
    """Diagonal-start test (owner 2026-11-17: "Please prepare the code and document the expected outcomes"): the hybrid
    start of pass 1 with every social core matrix started diagonal (init.diagonal_social_links; same U and anchor cores
    as the pass-1 fit of the same seed). Each loss at K* (squared error 20, KL 13), both approaches, hold-out group 1
    (index 0), seeds 1–10, terms off, fraction per loss, float32, 8,000-epoch ceiling. 40 fits; reference = the pass-1
    fits of the same group and seeds. Read by fit/start_test_analysis.py (expected outcomes: plans/ticket107_start_test.md)."""
    kstar = {2: 20, 1: 13}
    return [dict(job("start_test", a, 0, kstar[beta], beta, s, FRACTION[beta], dtype="float32", max_epochs=8000),
                 social_link_start="diagonal")
            for a in (1, 2) for beta in (2, 1) for s in range(1, 11)]


def damping_test():
    """Equivalence test of the social log-damping arm (owner 2026-11-18: "shall we check first that rescaling and w_r
    work same way?" and "shall we remeasure the positivity floor and adam ε ... so our work won't rely on bare
    expectations?"). KL, K* = 13, both approaches, hold-out group 1 (index 0), seeds 1–3, terms off, fraction 0.03,
    float32, 8,000-epoch ceiling, diagonal social start (as the start test, decided for KL). Three arms per seed:
      weight        — damped values at Frobenius norm 1, relation weight w_r × q (implementation B);
      data_matched  — damped values × q (the arm, implementation A), start = the weight arm's start with every damped
                      core matrix × q (same point in the fit's terms);
      data          — implementation A from the ordinary start (as the arm would run in stage 1).
    18 fits; the undamped references are the start-test fits of the same seeds. Read by fit/damping_test_analysis.py."""
    arms = {"weight": {"log_damping": "weight"}, "data_matched": {"log_damping": "data", "damping_start": "matched"},
            "data": {"log_damping": "data"}}
    return [dict(job("damping_test", a, 0, 13, 1, s, FRACTION[1], dtype="float32", arm=arm, max_epochs=8000),
                 social_link_start="diagonal")
            for a in (1, 2) for s in (1, 2, 3) for arm in arms.values()]


def start_test2():
    """Start test 2 (owner 2026-11-19: links between different communities allowed (option ii); "I agree with S1–S3;
    test 3 levels, 5% 10 and 20%"). KL, K = 13, hold-out group 1 (index 0), seeds 1–10, terms off, fraction 0.03,
    float32, 8,000-epoch ceiling; hybrid start + diagonal social cores (as the start test), then:
      S1 — article×article keeps the hybrid start's random core (approach 2 only);
      S2 — every social core's off-diagonal cells at 5 / 10 / 20 % of the diagonal (init.offdiagonal_start);
      S3 — as S2, the semantic (anchor) cores too.
    130 fits; references: start-test fits (diagonal) and pass-1 fits (random social start), same seeds. Read by
    fit/start_test2_analysis.py; plan plans/ticket107_start_test2.md."""
    base = lambda a, s, **kw: dict(job("start_test2", a, 0, 13, 1, s, FRACTION[1], dtype="float32", max_epochs=8000),
                                   social_link_start="diagonal", **kw)
    out = [base(2, s, random_links=["article_article"]) for s in range(1, 11)]
    out += [base(a, s, offdiag_level=lv, offdiag_semantic=sem)
            for sem in (False, True) for lv in (0.05, 0.1, 0.2) for a in (1, 2) for s in range(1, 11)]
    return out


BUILD_B = "/mnt/hum01-rds/Basov/p91688di/m1_chunk12v3/psych_trial_v3_nogenre/"   # study B: no genre hyperedges (RL-293)


def B_stage0_pass1():
    """Study B (build without genre hyperedges; owner 2026-11-19: "I approve repeating the KL runs", RL-291), pass 1:
    the KL jobs of study A's pass 1 and its K = 32 extension with the study-B build — both approaches × K 3, 5, 8, 13,
    20, 32 × hold-out groups 1–5 × 10 seeds = 600 fits; fraction 0.03, float32, hybrid start, terms off; 5,000-epoch
    ceiling (8,000 at K = 32, as in the extension). Stage name B_stage0_pass1 (separate directory)."""
    return [dict(job("B_stage0_pass1", a, g, K, 1, s, FRACTION[1], dtype="float32", max_epochs=8000 if K == 32 else 5000),
                 build=BUILD_B)
            for a in (1, 2) for K in COARSE_K + (32,) for g in range(5) for s in range(1, 11)]


PASS3_K = (5, 8, 13, 20)                        # owner 2026-11-19 (RL-296); K = 32 only if K = 20 comes out best
PASS3_R = (0.0, 0.3, 1.0)                       # owner 2026-11-19 (RL-298)
PASS3_BASIS = {"A": "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass3_lambda_basis.json",
               "B": "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage0/pass3_lambda_basis_B.json"}


def stage0_pass3(study="A", Ks=PASS3_K):
    """Stage 0 pass 3 (owner 2026-11-19): K and λ_child re-chosen under the decided start, one protocol for both studies
    (A: genre hyperedges in; B: without, RL-290/295). K ∈ {5, 8, 13, 20} (RL-296) × r ∈ {0, 0.3, 1} (RL-298), λ_child =
    r × basis of that K and approach (data loss ÷ (R ÷ S) on the pass-1 λ = 0 solution, hold-out group 1, mean of 10
    seeds; pass3_lambda_basis.py, RL-297), contrast form; start S3 at 10 % (hybrid NNDSVD start, social cores diagonal,
    then social and semantic cores with off-diagonal cells at 10 % of √(d_k d_l); RL-280); KL, both approaches, hold-out
    groups 1–5 × seeds 1–10, fraction 0.03, float32, warm-up 300, 8,000-epoch ceiling (sizing approved 2026-11-19).
    Choice by J1 (RL-299): fit/pass3_choice.py. 1,200 fits per study. `lambda_from_r` marks jobs whose λ_child follows
    from (r, K), so the aggregation groups them by r (aggregate.cell_key). Ks: a top-up passes its own K list (C3,
    grid-end rule)."""
    basis = json.load(open(PASS3_BASIS[study]))
    stage = "stage0_pass3" if study == "A" else "B_stage0_pass3"
    out = []
    for a in (1, 2):
        for K in Ks:
            e = basis[f"pass1|{a}|{K}"]
            for r in PASS3_R:
                terms = {"lambda_child": r * e["basis"], "w_form": "contrast"} if r > 0 else {}
                for g in range(5):
                    for s in range(1, 11):
                        j = dict(job(stage, a, g, K, 1, s, FRACTION[1], dtype="float32", terms=terms, arm={"r": r},
                                     max_epochs=8000),
                                 social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
                        if study == "B":
                            j["build"] = BUILD_B
                        out.append(j)
    return out


def B_repeats():
    """Study B (no genre hyperedges): repeats of study A's KL runs of stage 0 (owner 2026-11-19: "I approve repeating the
    KL runs", RL-291) at K 13 in both approaches as in A (owner 2026-11-20: "I approve option a, K 13 for both
    approaches", RL-304). Every KL job of A's pass 2 (r 0.03 / 0.1 / 0.3, and r = 1), bare swap and follow-ups,
    diagonal-start test, damping test and start test 2, unchanged except: stage "B_<stage>", build = study B's, and
    λ_child = r × study B's basis at K 13 (data loss ÷ (R ÷ S) on B's pass-1 λ = 0 fits, hold-out group 1, mean of 10
    seeds; pass3_lambda_basis_B.json — the quantity of pass2_lambda.py). 688 fits."""
    basis = json.load(open(PASS3_BASIS["B"]))
    out = []
    for gen in (stage0_pass2, stage0_pass2_kl_r1, swap_bare, swap_followup, start_test, damping_test, start_test2):
        for j in gen():
            if j["beta"] != 1:
                continue
            j = dict(j, stage="B_" + j["stage"], build=BUILD_B)
            if (j.get("terms") or {}).get("lambda_child"):
                j["terms"] = dict(j["terms"], lambda_child=float(j["arm"]["r"]) * basis[f"pass1|{j['approach']}|{j['K']}"]["basis"])
            out.append(j)
    return out


LAMCAL_NEW_R = {"low": (0.45, 0.6, 0.8), "high": (1.5, 2.0, 3.0)}     # owner 2026-11-21, point 1 (RL-330)
LAMCAL_SIDE = {"A": {1: {3: "low", 5: "low", 8: "low", 13: "high", 20: "high"},   # from pass 3 r* (R2): 0.3 → low, 1 → high
                     2: {3: "low", 5: "low", 8: "high", 13: "high", 20: "high"}}}


def lambda_cal(study="A", extra=None):
    """λ calibration (owner 2026-11-21, point 1 "I approve point 1", RL-330): λ_child at every coarse K 3 / 5 / 8 / 13 / 20,
    both approaches; pass 3's fits are the grid points r 0 / 0.3 / 1; new r 0.45 / 0.6 / 0.8 where pass 3 chose 0.3 and
    1.5 / 2 / 3 where it chose 1; every other setting as pass 3 (KL, S3 10 %, groups 1–5 × seeds 1–10, fraction 0.03,
    float32, warm-up 300, 8,000-epoch ceiling); λ_child = r × the pass-1 basis of that K; read with pass 3 by the λ rule
    R2 (pass3_choice.py --agg <pass 3> <λ calibration>). extra: {(approach, K): (r, ...)} for a later extension
    (highest-grid-value rule). Stage "lambda_cal" (study B: "B_lambda_cal")."""
    basis = json.load(open(PASS3_BASIS[study]))
    stage = "lambda_cal" if study == "A" else "B_lambda_cal"
    out = []
    plan_r = extra or {(a, K): LAMCAL_NEW_R[side] for a, byK in LAMCAL_SIDE[study].items() for K, side in byK.items()}
    for (a, K), rs in sorted(plan_r.items()):
        e = basis[f"pass1|{a}|{K}"]
        for r in rs:
            for g in range(5):
                for s_ in range(1, 11):
                    j = dict(job(stage, a, g, K, 1, s_, FRACTION[1], dtype="float32",
                                 terms={"lambda_child": r * e["basis"], "w_form": "contrast"}, arm={"r": r}, max_epochs=8000),
                             social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
                    if study == "B":
                        j["build"] = BUILD_B
                    out.append(j)
    return out


def weight_check():
    """W3 check (owner 2026-11-22: "I approve W3, prepare the check"; RL-339/340): KL with mass weights (each relation's
    pull = w_r × T, the decided 50 / 50 domain split; data.fit_data(mass_weights=True)) against the current scaling
    (pass 3, same groups and seeds). Study A, both approaches, K 5 (r* 0.3) and K 13 (r* 1), λ_child = r* × study A's pass-1
    basis (the basis is not recomputed under the new weights; total pull unchanged by construction), hold-out groups 1–5 ×
    seeds 1–10, all other settings as pass 3 → 200 fits; plus the swap at p = 1 for K 13, r 1, hold-out group 1, seeds
    1–10, under mass weights and under the current scaling (p = 0 references: these fits and pass 3) → 40 fits. 240 fits.
    Read by fit/weight_check_analysis.py."""
    basis = json.load(open(PASS3_BASIS["A"]))
    out = []
    base = lambda a, g, K, s_, r, arm: dict(job("weight_check", a, g, K, 1, s_, FRACTION[1], dtype="float32",
                                                 terms={"lambda_child": r * basis[f"pass1|{a}|{K}"]["basis"], "w_form": "contrast"},
                                                 arm=dict(arm, r=r), max_epochs=8000),
                                             social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
    for a in (1, 2):
        for K, r in ((5, 0.3), (13, 1.0)):
            out += [base(a, g, K, s_, r, {"mass_weights": True}) for g in range(5) for s_ in range(1, 11)]
        out += [base(a, 0, 13, s_, 1.0, {"mass_weights": True, "swap_p": 1.0}) for s_ in range(1, 11)]
        out += [base(a, 0, 13, s_, 1.0, {"swap_p": 1.0}) for s_ in range(1, 11)]
    return out


WEIGHT_CURVE_SHARES = (0.65, 0.75)


def weight_curve():
    """Intermediate weighting check (owner 2026-11-23: "I approve option (a), prepare the intermediate weighting check";
    RL-353): points between W2 (semantic share of the KL pull 0.5, weight_check) and W1 (current: 0.827 approach 1,
    0.896 approach 2, pass 3) — semantic_pull 0.65 and 0.75 (data.fit_data, on top of the mass weights). Study A, both
    approaches, K 5, r 0.3 (λ_child = r × study A's pass-1 basis, as the W3 check), hold-out groups 1–5 × seeds 1–10,
    settings as pass 3 → 200 fits. Swap at p = 1, K 5, r 0.3, hold-out group 1, seeds 1–10, at all four points (0.65,
    0.75, W2, W1; the W3 check's swap was at K 13 only) → 80 fits; p = 0 references are the main fits of each point.
    280 fits. Read by fit/weight_curve_analysis.py."""
    basis = json.load(open(PASS3_BASIS["A"]))
    out = []
    base = lambda a, g, s_, arm: dict(job("weight_curve", a, g, 5, 1, s_, FRACTION[1], dtype="float32",
                                           terms={"lambda_child": 0.3 * basis[f"pass1|{a}|5"]["basis"], "w_form": "contrast"},
                                           arm=dict(arm, r=0.3), max_epochs=8000),
                                       social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
    for a in (1, 2):
        for sh in WEIGHT_CURVE_SHARES:
            out += [base(a, g, s_, {"mass_weights": True, "semantic_pull": sh}) for g in range(5) for s_ in range(1, 11)]
        for arm in ([{"mass_weights": True, "semantic_pull": sh} for sh in WEIGHT_CURVE_SHARES] + [{"mass_weights": True}, {}]):
            out += [base(a, 0, s_, dict(arm, swap_p=1.0)) for s_ in range(1, 11)]
    return out


def cc_test():
    """child×child focused test (owner 2026-11-24, RL-377/378): W fitted as a child×child relation with its own weight on
    top of the decided weights (data.fit_data(child_child=...)), regulariser off, against the regulariser runs of pass 3 /
    the λ calibration. Approach 1, K 5 and 13, hold-out groups 1–5 × seeds 1–10, settings as pass 3. Arms: mode full /
    ties-only × weight matched to r 0.3 / 1 (fit/results/stage0/cc_strength.json), and the combined arm (owner): full at
    the r-0.3 weight plus the regulariser at r 0.3 (λ_child = 0.3 × pass-1 basis). 500 fits. Read by
    fit/cc_test_analysis.py."""
    basis = json.load(open(PASS3_BASIS["A"])); cw = json.load(open("fit/results/stage0/cc_strength.json"))
    out = []
    for K in (5, 13):
        arms = [(mo, rr, 0.0) for mo in ("full", "ties") for rr in ("0.3", "1.0")] + [("full", "0.3", 0.3)]
        for mo, rr, reg in arms:
            terms = {"lambda_child": reg * basis[f"pass1|1|{K}"]["basis"], "w_form": "contrast"} if reg > 0 else {}
            arm = {"r": reg, "child_child": {"mode": mo, "matched_r": float(rr), "weight": cw[str(K)][f"weight_{mo}"][rr]}}
            for g in range(5):
                for s_ in range(1, 11):
                    out.append(dict(job("cc_test", 1, g, K, 1, s_, FRACTION[1], dtype="float32", terms=terms, arm=arm,
                                        max_epochs=8000),
                                    social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True))
    return out


W4_CELLS = ((1, 5, 0.3), (2, 5, 0.3), (1, 13, 0.3), (2, 13, 1.0), (1, 20, 1.0))     # (approach, K, chosen r), rule C


def w4_swap():
    """Swap with the word-similarity term on — check W4 (owner 2026-11-26: "I approve the 70 fits and the paired criterion";
    RL-405). Difference-in-differences per cell (approach, K, chosen r): [excess p 1 − p 0] term on − [same] term off,
    paired by seed (same seed = same swap permutation and same start; the term switches on after the 300-epoch warm-up).
    Study A, W1, settings as pass 3, hold-out group 1, seeds 1–10, p = 1 only (p = 0 = pass-3 fits at r 0 / r*). New fits:
    term off (r 0) at every cell (K 5 and 13 both approaches, K 20 approach 1) and term on where no swap exists yet
    (approach 1 K 13 r 0.3, approach 1 K 20 r 1.0); existing term-on swaps reused: weight curve (K 5 r 0.3), weight check
    (approach 2 K 13 r 1.0). 70 fits. Read by fit/w4_swap_analysis.py."""
    basis = json.load(open(PASS3_BASIS["A"]))
    def base(a, K, s_, r):
        terms = {"lambda_child": r * basis[f"pass1|{a}|{K}"]["basis"], "w_form": "contrast"} if r > 0 else {}
        return dict(job("w4_swap", a, 0, K, 1, s_, FRACTION[1], dtype="float32", terms=terms, arm={"r": r, "swap_p": 1.0},
                        max_epochs=8000),
                    social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
    out = []
    for a, K, r in W4_CELLS:
        out += [base(a, K, s_, 0.0) for s_ in range(1, 11)]
    for a, K, r in ((1, 13, 0.3), (1, 20, 1.0)):
        out += [base(a, K, s_, r) for s_ in range(1, 11)]
    return out


# Stage 1 (study A first; owner decisions 2026-11-24..26, RL-383/385/389/402/403): λ rule C with the amendment (RL-373/374)
R_STAR = {1: {3: 0.3, 5: 0.3, 8: 0.45, 13: 0.3, 20: 1.0}, 2: {3: 0.3, 5: 0.3, 8: 0.3, 13: 1.0, 20: 1.0}}
# J4 / J5 under KL (owner DECIDED 2026-11-26, RL-408: "I approve mass restoration and J5 as 1/n_j"): journal_mass "restore"
# keeps J2's visible journal mass; J5 = "inv_n" (1/n_j: equal total per journal of >= 2 articles under KL)
J45 = {"J4": {"journal_form": "idf", "journal_mass": "restore"}, "J5": {"journal_form": "inv_n", "journal_mass": "restore"}}
STAGE1_ARMS = {"J1": {"use_journal": False}, "J2": {}, "J3a": {"journal_multiplier": 0.25},
               "J3b": {"journal_multiplier": 0.125}, "J4": J45["J4"], "J5": J45["J5"],
               "J2_logdamp": {"log_damping": "data"},                                    # robustness (RL-272–279, RL-403)
               "J1_s065": {"use_journal": False, "mass_weights": True, "semantic_pull": 0.65},  # robustness (RL-403)
               "J2_s065": {"mass_weights": True, "semantic_pull": 0.65}}


def stage1(study="A", arms=None):
    """Stage 1 (D1 journal ablation + robustness arms): both approaches × arms × coarse K 3, 5, 8, 13, 20 × hold-out groups
    1–10 × seeds 1–5 (RL-383/385). λ_child = r*(approach, K) × that study's pass-1 basis (absolute λ shared by every arm at
    a K: "stage-1 arms share r* per K", RL-375; the 0.65 arm keeps W1's λ, RL-403 P6). Settings as pass 3 (start S3 at
    10 %, KL, fraction 0.03, float32, warm-up 300, 8,000-epoch ceiling). arm["j"] names the arm (ignored by the fit).
    Study A: 9 arms × 2 approaches × 5 K × 50 = 4,500 fits; study B: journal arms only unless A's robustness arms change a
    conclusion (RL-403 P1)."""
    basis = json.load(open(PASS3_BASIS[study]))
    names = arms or (list(STAGE1_ARMS) if study == "A" else ["J1", "J2", "J3a", "J3b", "J4", "J5"])
    stage = "stage1" if study == "A" else "B_stage1"
    out = []
    for a in (1, 2):
        for K in COARSE_K:
            r = R_STAR[a][K]
            terms = {"lambda_child": r * basis[f"pass1|{a}|{K}"]["basis"], "w_form": "contrast"}
            for name in names:
                arm = dict(STAGE1_ARMS[name], r=r, j=name)
                for g in range(10):
                    for s in range(1, 6):
                        j = dict(job(stage, a, g, K, 1, s, FRACTION[1], dtype="float32", terms=terms, arm=arm, max_epochs=8000),
                                 social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
                        if study == "B":
                            j["build"] = BUILD_B
                        out.append(j)
    return out


STAGE2_R = (0.0, 0.3, 0.45, 0.6, 1.0)              # r grid at a new K ≤ 20 (owner 2026-11-29, option A; RL-445)
STAGE2_R_LARGE = (0.0, 1.0, 1.5, 2.0)              # r grid at K 32 (K 20: r* 1.0, r 0.3 clearly worse; RL-445)
STAGE2_EXTRA_K = (32,)
D1_RESULT = {"A": "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage1/d1_analysis.json",
             "B": "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage1/B_d1_analysis.json"}


def basis_at(study, approach, K):
    """λ basis at any K (RL-445): the pass-1 basis where it was measured (coarse K); otherwise interpolated linearly on
    log K vs log basis between the neighbouring coarse K, or extrapolated from the K 8–20 trend beyond K 20 (leave-one-out
    error ≤ 2 % inside, ≤ 0.6 % one step out). The exact basis at a new K comes from that K's own r = 0 fits afterwards;
    the fits' actual r = λ_child ÷ that basis."""
    import numpy as np
    b = json.load(open(PASS3_BASIS[study]))
    Ks = np.array(COARSE_K, float); B = np.array([b[f"pass1|{approach}|{k}"]["basis"] for k in COARSE_K])
    if K in COARSE_K:
        return float(b[f"pass1|{approach}|{K}"]["basis"])
    if K < Ks[-1]:
        return float(np.exp(np.interp(np.log(K), np.log(Ks), np.log(B))))
    c = np.polyfit(np.log(Ks[-3:]), np.log(B[-3:]), 1)
    return float(np.exp(np.polyval(c, np.log(K))))


def stage2_new_K(study="A"):
    """New K of stage 2 per approach (RL-438/445): every integer strictly between two consecutive coarse K that are both in
    J*'s one-SE band of stage 1 ("refine every integer K inside the band(s) of the coarse curve"), plus K 32 always."""
    d1 = json.load(open(D1_RESULT[study])); out = {}
    for a in (1, 2):
        r = d1[f"approach_{a}"]; js = r["decision"]["J_star"]; band = set(r["bands"][js]["band"])
        new = [k for lo, hi in zip(COARSE_K, COARSE_K[1:]) if lo in band and hi in band for k in range(lo + 1, hi)]
        out[a] = {"J_star": js, "band": sorted(band), "new_K": new + [k for k in STAGE2_EXTRA_K if k not in new]}
    return out


def stage2(study="A"):
    """Stage 2 (owner 2026-11-29: "yes, build the stage-2 job list with option A"; RL-438/439/445): the K search at J*
    (binary journals in both approaches, RL-444) with λ_child calibrated at every new K (option A): at each new K an r grid
    (STAGE2_R; STAGE2_R_LARGE at K 32), 10 hold-out groups × 5 seeds (RL-439), settings as stage 1. λ_child = r ×
    basis_at(K) for r > 0; r = 0 without the term (its fits give the exact basis). The fits at the r* that rule C picks are
    the stage-2 fits; the coarse K at J* are stage 1's. arm["basis"] records the basis used. Re-checks at K₁, K₂ are built
    once K₁, K₂ are known."""
    stage = "stage2" if study == "A" else "B_stage2"
    plan_K = stage2_new_K(study); out = []
    for a in (1, 2):
        js = plan_K[a]["J_star"]
        for K in plan_K[a]["new_K"]:
            bas = basis_at(study, a, K)
            for r in (STAGE2_R_LARGE if K > COARSE_K[-1] else STAGE2_R):
                terms = {"lambda_child": r * bas, "w_form": "contrast"} if r > 0 else {}
                arm = dict(STAGE1_ARMS[js], r=r, j=js, basis=round(bas, 4), basis_source="measured" if K in COARSE_K else "interpolated")
                for g in range(10):
                    for s_ in range(1, 6):
                        j = dict(job(stage, a, g, K, 1, s_, FRACTION[1], dtype="float32", terms=terms, arm=arm, max_epochs=8000),
                                 social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
                        if study == "B":
                            j["build"] = BUILD_B
                        out.append(j)
    out.sort(key=lambda j: (j["K"], j["approach"], j["arm"]["r"], j["group"], j["seed"]))   # tasks homogeneous in K
    return out


STAGE2_K4 = (4,)


def stage2_K4(study="A"):
    """Stage 2, band edge below K 5 (owner 2026-12-01: "plese prepare the code for calibrating and fitting at k=4"): K 4 was
    never fitted (coarse grid 3, 5, 8, …; stage 2 filled only integers inside stage 1's bands, and K 3 lies outside them),
    so under the owner's parsimony rule (smallest K not worse) the smallest K in the band is 4 or 5. Same design as the
    stage-2 new K (option A, RL-445): r grid STAGE2_R, λ_child = r × basis_at(K) (interpolated on log K between the measured
    K 3 and K 5 bases; exact basis from the K-4 r = 0 fits), 10 hold-out groups × 5 seeds, settings as stage 1. The fits at
    the r* that rule C picks are the K-4 fits (no second fitting round). Own stage directory, so stage 2's list is unchanged."""
    stage = "stage2_K4" if study == "A" else "B_stage2_K4"
    js = stage2_new_K(study); out = []
    for a in (1, 2):
        for K in STAGE2_K4:
            bas = basis_at(study, a, K)
            for r in STAGE2_R:
                terms = {"lambda_child": r * bas, "w_form": "contrast"} if r > 0 else {}
                arm = dict(STAGE1_ARMS[js[a]["J_star"]], r=r, j=js[a]["J_star"], basis=round(bas, 4), basis_source="interpolated")
                for g in range(10):
                    for s_ in range(1, 6):
                        j = dict(job(stage, a, g, K, 1, s_, FRACTION[1], dtype="float32", terms=terms, arm=arm, max_epochs=8000),
                                 social_link_start="diagonal", offdiag_level=0.1, offdiag_semantic=True, lambda_from_r=True)
                        if study == "B":
                            j["build"] = BUILD_B
                        out.append(j)
    out.sort(key=lambda j: (j["K"], j["approach"], j["arm"]["r"], j["group"], j["seed"]))
    return out


def rehearsal():
    """CSF3 rehearsal (owner 2026-11-10): 16 tiny real-data fits (K = 3; stopping tolerance 1.0 so every fit stops at
    epoch 21 and counts as converged, letting the aggregation run every check) — approach 1, hold-out groups 0 and 1,
    4 seeds, both losses — plus 1 fit that fails on purpose. Tests: environment and RDS on compute nodes, 8 parallel fits
    per task, outputs, the failure caught and logged, re-submission skipping finished fits, the chained aggregation."""
    out = [dict(job("rehearsal", 1, g, 3, beta, s, PROVISIONAL_FRACTION[beta], max_epochs=40), tol=1.0)
           for beta in (2, 1) for g in (0, 1) for s in (1, 2, 3, 4)]
    out.append(dict(job("rehearsal", 1, 0, 3, 2, 99, 0.03, max_epochs=40), tol=1.0, fail_on_purpose=True))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("which", choices=("checkpoint3", "stage0_pass1", "rehearsal", "kl_fraction_extension", "timing_terms", "stage0_extension", "stage0_pass2", "w_form_test", "binary_test", "swap_bare", "stage0_pass2_kl_r1", "stage0_pass2_se_r01", "swap_followup", "start_test", "damping_test", "start_test2", "B_stage0_pass1", "stage0_pass3", "B_stage0_pass3", "stage0_pass3_K3", "B_repeats", "B_stage0_pass3_full", "lambda_cal", "weight_check", "weight_curve", "cc_test", "w4_swap", "stage1", "stage2", "stage2_K4"))
    ap.add_argument("--seeds", type=int, default=10)
    a = ap.parse_args()
    jobs = {"checkpoint3": checkpoint3, "rehearsal": rehearsal, "kl_fraction_extension": kl_fraction_extension, "timing_terms": timing_terms, "stage0_extension": stage0_extension, "stage0_pass2": stage0_pass2, "w_form_test": w_form_test, "binary_test": binary_test, "swap_bare": swap_bare, "stage0_pass2_kl_r1": stage0_pass2_kl_r1, "stage0_pass2_se_r01": stage0_pass2_se_r01, "swap_followup": swap_followup, "start_test": start_test, "damping_test": damping_test, "start_test2": start_test2, "B_stage0_pass1": B_stage0_pass1, "stage0_pass3": lambda: stage0_pass3("A"), "B_stage0_pass3": lambda: stage0_pass3("B"), "stage0_pass3_K3": lambda: stage0_pass3("A", Ks=(3,)), "B_repeats": B_repeats, "B_stage0_pass3_full": lambda: stage0_pass3("B", Ks=(3,) + PASS3_K), "lambda_cal": lambda: lambda_cal("A"), "weight_check": weight_check, "weight_curve": weight_curve, "cc_test": cc_test, "w4_swap": w4_swap, "stage1": lambda: stage1("A"), "stage2": lambda: stage2("A"), "stage2_K4": lambda: stage2_K4("A")}.get(a.which, lambda: stage0_pass1(a.seeds))()
    for j in jobs:
        print(json.dumps(j, sort_keys=True))
    print(f"{len(jobs)} jobs", file=sys.stderr)


if __name__ == "__main__":
    main()
