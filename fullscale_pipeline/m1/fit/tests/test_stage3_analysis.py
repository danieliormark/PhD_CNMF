# Known-answer tests of fit/stage3_analysis.py on toy inputs (run directly: python -m fit.tests.test_stage3_analysis).
import math
import numpy as np
from fit import stage3_analysis as S


def _groups(m, s, G=10, seed=0):
    """Per-group differences with mean exactly m and SD exactly s (so SE = s / √G)."""
    z = np.random.default_rng(seed).standard_normal(G); z = (z - z.mean()) / z.std(ddof=1)
    return {g: m + s * z[g] for g in range(G)}


def _pair(m, s, base=0.1, **kw):
    d = _groups(m, s, **kw)
    return {g: base for g in d}, {g: base + d[g] for g in d}


def test_tcrit():
    t95, t90 = S.tcrit(10)
    assert abs(t95 - 2.262) < 1e-3 and abs(t90 - 1.833) < 1e-3


def test_compare_classes():
    se = lambda s: s / math.sqrt(10)
    r, a = _pair(0.02, 0.005)                                      # clearly above δ = 0.01
    c = S.compare(r, a, 0.01)
    assert c["class"] == "arm better" and c["non_inferior"] and not c["equivalent"] and c["better_beyond_delta"], c
    assert abs(c["se"] - se(0.005)) < 1e-12 and abs(c["pct_of_scale"] - 20.0) < 1e-9
    r, a = _pair(0.0002, 0.001)                                    # inside ±δ: equivalent and non-inferior
    c = S.compare(r, a, 0.01)
    assert c["class"] == "equivalent" and c["non_inferior"] and c["equivalent"] and not c["better_beyond_delta"], c
    r, a = _pair(-0.004, 0.001 * math.sqrt(10))                    # reliably below 0 but above −δ: equivalent
    c = S.compare(r, a, 0.01)
    assert c["ci95"][1] < 0 and c["class"] == "equivalent" and c["non_inferior"], c
    r, a = _pair(-0.009, 0.002 * math.sqrt(10))                    # bound −0.009 − 1.833·0.002 < −0.01: not non-inferior
    c = S.compare(r, a, 0.01)
    assert not c["non_inferior"] and c["class"] == "inconclusive", c
    r, a = _pair(-0.03, 0.005)
    assert S.compare(r, a, 0.01)["class"] == "arm worse"
    assert S.compare(r, a, 0.01, "approach")["class"] == "approach 1 better"
    assert S.compare(*_pair(0.03, 0.005), 0.01, "L2.4")["class"] == "adds information"
    c = S.compare({0: 1.0, 1: 1.0}, {0: 1.0, 1: 1.0}, 0.1)
    assert c["class"] == "inconclusive" and c["groups"] == 2


def test_compare_gain_beyond_delta_is_non_inferior():
    # O2: an A1 that improves a reading passes non-inferiority (equivalence would reject it); shown as 'better beyond δ'
    c = S.compare(*_pair(0.05, 0.005), 0.01)
    assert c["non_inferior"] and not c["equivalent"] and c["better_beyond_delta"]


def test_count_compare():
    per = {g: ([4] * 5, [3, 3, 4, 3, 3]) for g in range(10)}        # A1 loses 0.8 two-domain communities per fit
    r = S.count_compare(per, "less", seed=1)
    assert abs(r["delta_bar"] + 0.8) < 1e-12 and r["p"] < 0.01 and r["verdict"], r
    per = {g: ([4] * 5, [4] * 5) for g in range(10)}                # at the ceiling: nothing to lose
    r = S.count_compare(per, "less", seed=1)
    assert r["delta_bar"] == 0 and r["p"] == 1.0 and not r["verdict"], r
    per = {g: ([0, 0, 0, 0, 1], [0, 1, 0, 0, 0]) for g in range(10)}  # p small cannot pass without the 0.2 minimum
    r = S.count_compare(per, "greater", seed=1)
    assert r["delta_bar"] == 0 and not r["verdict"]
    per = {g: ([0, 0, 0, 0, 0], [1, 1, 0, 1, 1]) for g in range(10)}
    r = S.count_compare(per, "greater", seed=1)
    assert r["verdict"] and r["verdict_at_0.5"] and abs(r["delta_bar"] - 0.8) < 1e-12


def test_team_shaped():
    n = 200
    lab = -np.ones(n, int); lab[0:10] = 0; lab[10:20] = 1; lab[20:24] = 2; lab[24:25] = 3   # group 3: one article
    P = np.zeros((n, 2)); P[:, 1] = 1.0
    P[0:10] = [0.9, 0.1]                                            # community 0 = co-author group 0
    r = S.team_shaped(P, lab, np.random.default_rng(0), n_sh=199)
    assert r["team_shaped"] == 1 and r["shaped_detail"][0]["k"] == 0 and abs(r["shaped_detail"][0]["s_k"] - 1.0) < 1e-12, r
    assert r["groups_ge2"] == 3 and r["tied_articles"] == 25
    # community 1: group 1 holds 10 of its 191 units of mass (untied articles count in the total) → s = 0.052 < 0.25
    assert abs(r["s_k_max"] - 1.0) < 1e-12 and abs(r["mass_in_shaped"] - 9 / n) < 1e-12


def test_band_index():
    assert S.band_index([0, 1, 2, 3, 4, 7, 8, 100]).tolist() == [-1, 0, 1, 1, 2, 2, 3, 3]
    assert [S.band_name(b) for b in range(4)] == ["1", "2–3", "4–7", "8+"]


def test_derived_membership():
    P = np.array([[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]])
    X = np.array([[1.0, 0.0, 1.0], [0.5, 0.5, 0.0], [3.0, 0.0, 1.0]])
    D = S.derived_membership(X, P)
    assert np.allclose(D, [[0.75, 0.25], [0.5, 0.5], [0.875, 0.125]]), D
    assert abs(S.agreement(P, P) - 1.0) < 1e-12 and S.agreement(P[:1], P[1:2]) < 0.5


def test_readings_and_actions():
    assert S.reading_3a("approach 2 better", False).startswith("lead with approach 2")
    assert S.reading_3a("equivalent", False).startswith("representation does not matter")
    assert S.reading_3a("equivalent", True).startswith("report both")
    assert S.reading_3a("inconclusive", True) == "report both, no ranking"
    assert S.action_3c("misleads", False, True).startswith("fallback")
    assert S.action_3c("redundant", True, True).startswith("the owner decides")
    assert S.action_3c("redundant", False, True) == "keep; reported as redundant"
    assert "little effect" in S.action_3c("adds information", False, False)


def test_a1_verdict():
    v = S.a1_verdict({"B1a": True, "B1b": True, "B2": True, "B3": True, "B4": True})
    assert v["with_B1a"] == v["with_B1b"] == "B1–B4 met, text check pending" and v["failing"] == []
    v = S.a1_verdict({"B1a": False, "B1b": True, "B2": True, "B3": True, "B4": False})
    assert v["with_B1a"] == "not met: B1a, B4" and v["with_B1b"] == "not met: B4"
    assert v["failing"] == ["B1a", "B4"] and v["B1_readings_disagree"]
    v = S.a1_verdict({"B1a": True, "B1b": True, "B2": None, "B3": True, "B4": True})
    assert v["with_B1a"].startswith("incomplete")


def test_presence_and_coherence():
    meas = {"domain_presence": {"semantic": {"mean": [1.2, 0.4, 0.9]}, "social": {"mean": [0.8, 1.5, 0.5]}}}
    r = S.presence_readings(meas)
    assert r["two_domain"] == 2 and abs(r["min_mean"] - (0.8 + 0.4 + 0.5) / 3) < 1e-12
    P = np.random.default_rng(3).dirichlet(np.ones(3), size=8)
    C = P @ P.T; iu = np.triu_indices(8, 1)
    masks = {"x": (np.array([0, 2]), np.array([1, 5]))}
    want = np.mean([C[0, 1], C[2, 5]]) - C[iu].mean()
    assert abs(S.coherence(P, masks)["x"] - want) < 1e-12


def _wm(P):
    return {"P": P, "Y": P * 2.0, "mass": np.full(len(P), 2.0), "w": np.ones(P.shape[1])}


def test_pair_readings_identical():
    rng = np.random.default_rng(5)
    w = {f: _wm(rng.dirichlet(np.ones(3), size=30)) for f in ("article", "child")}
    placed = {f: np.ones(30, bool) for f in w}; live = {f: np.ones(30, bool) for f in w}
    r = S.pair_readings(w, w, ["article", "child"], placed, np.ones(30, bool), live, np.random.default_rng(0))
    assert abs(r["A_article"] - 1) < 1e-9 and abs(r["R2_article"] - 1) < 1e-9 and abs(r["A_child"] - 1) < 1e-9, r


def _toy_units(cp_shift, ca_shift, two_domain_x=4, G=10, seeds=5):
    """Synthetic within-approach units (approach 1, K 4): arms J2 (A0) and J2_A1 with known c_cp, c_ca, S, presence."""
    rng = np.random.default_rng(7)
    units = {}
    for g in range(G):
        fits = {}
        for arm, dcp, dca, td in (("J2", 0.0, 0.0, 4), ("J2_A1", cp_shift, ca_shift, two_domain_x)):
            for s in range(1, seeds + 1):
                e = lambda: 0.002 * rng.standard_normal()
                c = {"parent_child": 0.30 + dcp + e(), "child_article": 0.50 + dca + e(), "author_article": 0.2 + e()}
                fits[f"{arm}-{g}-{s}"] = {
                    "arm": arm, "seed": s, "heldout": {"existence_sem": 0.127 + 0.001 * rng.standard_normal(),
                                                       "reference_sem": 0.0986, "value_sem": 0.12, "social_gain": {"author_affiliation": 0.01}},
                    "m3": {"c": c, "s": {r: 1 / 3 for r in c}, "p": {r: 1 / 3 for r in c}, "s_semantic": 2 / 3,
                           "s_journal": None, "p_journal": None, "flag": None},
                    "presence": {"two_domain": td, "min_mean": 0.9 + e()}, "coherence": {"author": 0.1 + e()},
                    "idea": {"idea_corr_w": 0.2 + e(), "idea_excess": 0.05 + e()}}
        units[(1, 4, g)] = {"fits": fits, "fam": {"J2|J2_A1": {"pairs": {}}}, "order": list(fits), "gate": {}}
    return units


def test_summary_3b_known_answers():
    r = S.summary_3b(_toy_units(cp_shift=0.05, ca_shift=-0.01), 1, 4)     # c_cp +0.05 (margin 0.03), c_ca −0.01 (margin 0.05)
    assert r["criteria"] == {"B1a": True, "B1b": True, "B2": True, "B3": True, "B4": True}, r["criteria"]
    assert r["verdict"]["with_B1a"] == "B1–B4 met, text check pending"
    r = S.summary_3b(_toy_units(cp_shift=0.01, ca_shift=-0.10), 1, 4)     # reliable rise below 10 %; c_ca costs 0.10
    assert r["criteria"]["B1a"] is False and r["criteria"]["B1b"] is True and r["criteria"]["B2"] is False
    assert r["verdict"]["failing"] == ["B1a", "B2"] and r["verdict"]["B1_readings_disagree"]
    r = S.summary_3b(_toy_units(0.05, 0.0, two_domain_x=3), 1, 4)       # one two-domain community lost per fit
    assert r["criteria"]["B3"] is False and r["B3"]["delta_bar"] == -1.0


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn(); print("ok", name)
