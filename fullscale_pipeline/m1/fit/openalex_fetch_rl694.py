"""RL-694: OpenAlex context for the Psychology data set. Owner 2026-12-18: "yes, approve measures 1–4 and fetch the author topics and make the
check for concepts as well".
Fetches (1) for every person of approach 1 with an OpenAlex author ID: works_count, top topics (OpenAlex lists 5) and x_concepts; no names;
(2) for every article's OpenAlex work: concepts. Work topics are already cached (diagnostics/author_coverage/openalex_topics.json, RL-188).
Key from the environment only, never written to disk; no e-mail or name in the requests.
Output (RDS): m1_fits/stage4/_analysis/openalex_rl694/{authors.json, works_concepts.json, fetch_log.json}
Usage (fullscale_pipeline/m1): OPENALEX_API_KEY=... PYTHONPATH=. python fit/openalex_fetch_rl694.py"""
import os, json, time, urllib.parse, urllib.request
from fit import data as D
OUT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/openalex_rl694/"; os.makedirs(OUT, exist_ok=True)
KEY = os.environ["OPENALEX_API_KEY"]
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns)   # work(): the project's work choice
I = json.load(open(D.BUILD_A + "index.json"))
def call(path, params):
    url = f"https://api.openalex.org/{path}?" + urllib.parse.urlencode(dict(params, api_key=KEY))
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=90) as r: return json.load(r)
        except Exception as e:
            print("retry", attempt, type(e).__name__, getattr(e, "code", ""), flush=True); time.sleep(4 * (attempt + 1))
    raise RuntimeError("request failed")
short = lambda u: (u or "").rsplit("/", 1)[-1]
lvl = lambda t, k: (t.get(k) or {}).get("display_name")
log = dict(calls=0)
# (1) authors
aids = sorted({p.split("openalex.org/")[1] for p in I["persons"] if p.startswith("A:https://openalex.org/")})
authors = {}
for s in range(0, len(aids), 100):
    chunk = aids[s:s + 100]
    r = call("authors", {"filter": "ids.openalex:" + "|".join(chunk), "per-page": 100, "select": "id,works_count,topics,x_concepts"}); log["calls"] += 1
    for a in r["results"]:
        authors[short(a["id"])] = dict(
            works_count=a.get("works_count"),
            topics=[dict(id=short(t["id"]), name=t.get("display_name"), count=t.get("count"), subfield=lvl(t, "subfield"), field=lvl(t, "field"),
                         domain=lvl(t, "domain")) for t in (a.get("topics") or [])],
            x_concepts=[dict(id=short(c["id"]), name=c.get("display_name"), level=c.get("level"), score=c.get("score")) for c in (a.get("x_concepts") or [])])
log.update(authors_requested=len(aids), authors_returned=len(authors), authors_missing=len(set(aids) - set(authors)),
           authors_returned_not_requested=len(set(authors) - set(aids)))
# (2) work concepts
wid = {p: short(ns["work"](p)["id"]) for p in I["articles"]}; ws = sorted(set(wid.values())); wc = {}
for s in range(0, len(ws), 100):
    r = call("works", {"filter": "ids.openalex:" + "|".join(ws[s:s + 100]), "per-page": 100, "select": "id,concepts"}); log["calls"] += 1
    for w in r["results"]:
        wc[short(w["id"])] = [dict(id=short(c["id"]), name=c.get("display_name"), level=c.get("level"), score=c.get("score")) for c in (w.get("concepts") or [])]
log.update(works_requested=len(ws), works_returned=len(wc), fetched=time.strftime("%Y-%m-%d %H:%M"))
json.dump(authors, open(OUT + "authors.json", "w")); json.dump(dict(by_work=wc, pmcid_to_work=wid), open(OUT + "works_concepts.json", "w"))
json.dump(log, open(OUT + "fetch_log.json", "w"), indent=1); print(log)
