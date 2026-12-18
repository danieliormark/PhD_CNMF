"""RL-694, second pass: requested author IDs missing from the filter results (merged in OpenAlex: a filter returns the surviving ID).
Each missing ID is requested singly (/authors/<id> follows the merge) and stored under the ID we requested, with the surviving ID noted.
Usage (fullscale_pipeline/m1): OPENALEX_API_KEY=... PYTHONPATH=. python fit/openalex_fetch_rl694_merged.py"""
import os, json, time, urllib.parse, urllib.request
from fit import data as D
OUT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/openalex_rl694/"; KEY = os.environ["OPENALEX_API_KEY"]
A = json.load(open(OUT + "authors.json")); log = json.load(open(OUT + "fetch_log.json"))
I = json.load(open(D.BUILD_A + "index.json"))
aids = sorted({p.split("openalex.org/")[1] for p in I["persons"] if p.startswith("A:https://openalex.org/")})
short = lambda u: (u or "").rsplit("/", 1)[-1]; lvl = lambda t, k: (t.get(k) or {}).get("display_name")
miss = [a for a in aids if a not in A and a not in {"A5103269604", "A5108214378", "A5123373073", "A5140471920"}]; got = 0; fail = []  # the 4 excluded = 404 on the first run
for a in miss:
    url = f"https://api.openalex.org/authors/{a}?" + urllib.parse.urlencode(dict(select="id,works_count,topics,x_concepts", api_key=KEY))
    try:
        with urllib.request.urlopen(url, timeout=60) as r: x = json.load(r)
    except Exception as e:
        fail.append((a, getattr(e, "code", type(e).__name__))); continue
    A[a] = dict(works_count=x.get("works_count"), merged_into=short(x["id"]),
                topics=[dict(id=short(t["id"]), name=t.get("display_name"), count=t.get("count"), subfield=lvl(t, "subfield"), field=lvl(t, "field"),
                             domain=lvl(t, "domain")) for t in (x.get("topics") or [])],
                x_concepts=[dict(id=short(c["id"]), name=c.get("display_name"), level=c.get("level"), score=c.get("score")) for c in (x.get("x_concepts") or [])])
    got += 1; time.sleep(0.05)
if miss: log.update(second_pass=dict(missing=len(miss), resolved=got, failed=len(fail), calls=len(miss)))
WC = json.load(open(OUT + "works_concepts.json")); wmiss = sorted({w for w in WC["pmcid_to_work"].values() if w not in WC["by_work"]}); wgot = 0
for w in wmiss:                                   # works merged in OpenAlex: same treatment
    url = f"https://api.openalex.org/works/{w}?" + urllib.parse.urlencode(dict(select="id,concepts", api_key=KEY))
    try:
        with urllib.request.urlopen(url, timeout=60) as r: x = json.load(r)
    except Exception as e:
        fail.append((w, getattr(e, "code", type(e).__name__))); continue
    WC["by_work"][w] = [dict(id=short(c["id"]), name=c.get("display_name"), level=c.get("level"), score=c.get("score")) for c in (x.get("concepts") or [])]
    WC.setdefault("merged_into", {})[w] = short(x["id"]); wgot += 1
json.dump(WC, open(OUT + "works_concepts.json", "w"))
if wmiss: log["second_pass_works"] = dict(missing=len(wmiss), resolved=wgot)
json.dump(A, open(OUT + "authors.json", "w")); json.dump(log, open(OUT + "fetch_log.json", "w"), indent=1); print(log.get("second_pass"), log.get("second_pass_works"), fail[:5])
