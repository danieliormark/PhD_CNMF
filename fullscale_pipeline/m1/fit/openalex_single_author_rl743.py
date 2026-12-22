"""RL-743: single-author share in our Psychology data set vs OpenAlex. Owner 2026-12-22: "what is the share of articles of
psychology as primary subfield in open alex in total for our timeframe and what is the share of articles written by single
authors in psychology as primary subfield in open alex which are not in our subset?"
Definitions (as in the subset selection, RL-193/194): "Psychology" = OpenAlex primary topic's FIELD is Psychology (fields/32,
seven subfields); time frame = the PMC query window, publication date 2015-01-01 to 2026-09-23 (R1 query date); work types
article and review (2,117 of our 2,136 works). Counts only (OpenAlex aggregate counts, no names, no person data).
Populations: (a) all OpenAlex works; (b) works with a PMC ID (closer to how our corpus was drawn: PMC open access).
"Not in our subset" = OpenAlex count minus the number of our own works that satisfy the same filter today (queried by
ids.openalex, so the same filter semantics; OpenAlex's topic -> field mapping changed since October, RL-711, so some of our
works may no longer satisfy it). Single author = OpenAlex authors_count 1. Year-weighted share: per-year single-author share
of the population, weighted by our data set's year distribution (OpenAlex publication year of our works).
Key from the environment only. Usage (fullscale_pipeline/m1): OPENALEX_API_KEY=... PYTHONPATH=. python fit/openalex_single_author_rl743.py
  -> RDS m1_fits/stage4/_analysis/openalex_rl743/single_author_rl743.json"""
import os, json, time, collections, urllib.parse, urllib.request
from fit import data as D
OUT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/openalex_rl743/"; os.makedirs(OUT, exist_ok=True)
KEY = os.environ["OPENALEX_API_KEY"]
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns)
I = json.load(open(D.BUILD_A + "index.json")); assert len(I["articles"]) == 2136
calls = 0


def call(path, params):
    global calls
    url = f"https://api.openalex.org/{path}?" + urllib.parse.urlencode(dict(params, api_key=KEY))
    for a in range(6):
        try:
            with urllib.request.urlopen(url, timeout=90) as r: calls += 1; return json.load(r)
        except Exception as e:
            print("retry", a, type(e).__name__, getattr(e, "code", ""), flush=True); time.sleep(4 * (a + 1))
    raise RuntimeError("request failed")


count = lambda flt: call("works", {"filter": flt, "per-page": 1})["meta"]["count"]
by_year = lambda flt: {int(g["key"]): g["count"] for g in call("works", {"filter": flt, "group_by": "publication_year"})["group_by"]}
WIN = "from_publication_date:2015-01-01,to_publication_date:2026-09-23,type:article|review"
PSY = "primary_topic.field.id:32"; ONE = "authors_count:1"; PMC = "has_pmcid:true"
pops = {"all OpenAlex": WIN, "with a PMC ID": WIN + "," + PMC}
# our works
works = [ns["work"](p) for p in I["articles"]]; assert all(works)
wid = sorted({w["id"].rsplit("/", 1)[-1] for w in works})
ours = dict(n_articles=len(works), n_works=len(wid), types=collections.Counter(w["type"] for w in works),
            years=collections.Counter(int(w["year"]) for w in works if w.get("year")),
            single_author_cached=sum(len(w["authorships"]) == 1 for w in works))
import csv
rows = {r["pmcid"]: r for r in csv.DictReader(open("../corpus_statistics/subset_candidates_by_article.csv"))}
ours["single_byline"] = sum(int(rows[p]["n_bylines"]) == 1 for p in I["articles"])


def ours_matching(flt):
    return sum(count("ids.openalex:" + "|".join(wid[s:s + 50]) + "," + flt) for s in range(0, len(wid), 50))


res = dict(ours=ours, populations={})
for name, base in pops.items():
    tot = count(base); psy = count(base + "," + PSY); psy1 = count(base + "," + PSY + "," + ONE)
    o_psy = ours_matching(base + "," + PSY); o_psy1 = ours_matching(base + "," + PSY + "," + ONE)
    yp, yp1 = by_year(base + "," + PSY), by_year(base + "," + PSY + "," + ONE)
    yw = ours["years"]; n = sum(yw.values())
    yshare = {y: yp1.get(y, 0) / yp[y] for y in yp}
    res["populations"][name] = dict(
        all_works=tot, psychology=psy, psychology_share_of_all=psy / tot,
        psychology_single=psy1, psychology_single_share=psy1 / psy,
        ours_matching=o_psy, ours_matching_single=o_psy1,
        not_ours=psy - o_psy, not_ours_single=psy1 - o_psy1, not_ours_single_share=(psy1 - o_psy1) / (psy - o_psy),
        by_year={y: dict(works=yp[y], single=yp1.get(y, 0), share=yshare[y]) for y in sorted(yp)},
        year_weighted_single_share=sum(yw[y] * yshare.get(y, 0) for y in yw) / n)
res["calls"] = calls
json.dump(res, open(OUT + "single_author_rl743.json", "w"), indent=1, default=dict)
print(json.dumps(res, indent=1, default=dict))
