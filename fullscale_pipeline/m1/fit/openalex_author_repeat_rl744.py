"""RL-744: share of authors who appear on only one work of a set: our Psychology data set vs OpenAlex Psychology.
Owner 2026-12-22: "could you please report share of authors who appear on only 1 article in the subset for our pshychology subset;
for openalex psychology works subset and openalex psychology work subsetn without out llm psychology subset?"; options put
(full sets vs size-matched random sets); owner: "yes, run both with parallel streams" (option 2 + the PMC-ID full set).
Populations (as RL-743): OpenAlex primary topic's field Psychology (fields/32), types article|review, publication date
2015-01-01 to 2026-09-23; (all) all such works; (pmc) those with a PMC ID.
Measure: among the distinct OpenAlex author IDs on a set's works, the share that appear on exactly one work of the set
(authorships without an author ID are left out and counted).
A. Full PMC-ID set, downloaded by publication year (12 cursor streams in parallel); share with and without our works.
B. Size-matched random sets: 20 per population, each with our data set's year distribution (OpenAlex year of our 2,136
   works), our works excluded; drawn with OpenAlex `sample` + seed per year (extra drawn, duplicates and our works dropped,
   first n_y kept in returned order). Spread over the 20 sets = yardstick.
Ours: OpenAlex author IDs on our 2,136 cached works (as in the project's work choice).
Key from the environment only. Per-work author-ID lists of the full set stored on RDS (person identifiers stay on RDS).
Usage (fullscale_pipeline/m1): OPENALEX_API_KEY=... PYTHONPATH=. python fit/openalex_author_repeat_rl744.py
  -> RDS m1_fits/stage4/_analysis/openalex_rl744/{author_repeat_rl744.json, pmc_full_works.jsonl.gz}"""
import os, json, time, gzip, collections, threading, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from fit import data as D
OUT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/openalex_rl744/"; os.makedirs(OUT, exist_ok=True)
KEY = os.environ["OPENALEX_API_KEY"]
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns)
I = json.load(open(D.BUILD_A + "index.json")); assert len(I["articles"]) == 2136
short = lambda u: (u or "").rsplit("/", 1)[-1]
lock = threading.Lock(); calls = [0]; last = [0.0]


def call(params):
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(dict(params, api_key=KEY))
    for a in range(8):
        with lock:                                      # global pacing: at most ~8 requests per second
            w = last[0] + 0.125 - time.time()
            if w > 0: time.sleep(w)
            last[0] = time.time()
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                with lock: calls[0] += 1
                return json.load(r)
        except Exception as e:
            print("retry", a, type(e).__name__, getattr(e, "code", ""), flush=True); time.sleep(3 * (a + 1))
    raise RuntimeError("request failed")


def authors(w):
    return [short((a.get("author") or {}).get("id")) or None for a in w.get("authorships") or []]


def measure(work_authors):
    """work_authors: list of author-ID lists (None = no ID). Share of distinct IDs on exactly one work."""
    deg = collections.Counter(); noid = 0; n_auth = 0
    for al in work_authors:
        n_auth += len(al); noid += sum(a is None for a in al)
        for a in set(al) - {None}: deg[a] += 1
    n = len(deg); one = sum(v == 1 for v in deg.values())
    return dict(works=len(work_authors), bylines=n_auth, bylines_without_id=noid, authors=n, one_work=one,
                share_one_work=one / n, bylines_per_work=n_auth / len(work_authors))


BASE = "primary_topic.field.id:32,type:article|review"
POP = {"all": BASE, "pmc": BASE + ",has_pmcid:true"}
YEARS = list(range(2015, 2027))
win = lambda y: f"from_publication_date:{y}-01-01,to_publication_date:{y}-12-31" if y < 2026 else \
    "from_publication_date:2026-01-01,to_publication_date:2026-09-23"

# ours
our_works = [ns["work"](p) for p in I["articles"]]
OURS = {short(w["id"]) for w in our_works}; assert len(OURS) == 2136
ours = measure([[short(a.get("id")) or None for a in w["authorships"]] for w in our_works])
yd = collections.Counter(int(w["year"]) for w in our_works); assert sum(yd.values()) == 2136 and set(yd) <= set(YEARS)
print("ours", ours, dict(sorted(yd.items())), flush=True)


# A. full PMC-ID set, one cursor stream per year
def stream(y):
    cur, got, trunc = "*", [], 0
    while cur:
        d = call({"filter": POP["pmc"] + "," + win(y), "per-page": 200, "cursor": cur, "select": "id,authorships,is_authors_truncated"})
        for w in d["results"]:
            got.append((short(w["id"]), authors(w))); trunc += bool(w.get("is_authors_truncated"))
        cur = d["meta"].get("next_cursor") if d["results"] else None
    return y, got, trunc, d["meta"]["count"]


# B. one size-matched random set
def rset(pop, s):
    sel = []
    for y, n in sorted(yd.items()):
        m = int(n * 1.1) + 10; pages = (m + 199) // 200; seen, take = set(), []
        for pg in range(1, pages + 1):
            d = call({"filter": POP[pop] + "," + win(y), "sample": m, "seed": 1000 * s + y, "per-page": 200, "page": pg,
                      "select": "id,authorships"})
            for w in d["results"]:
                i = short(w["id"])
                if i not in seen and i not in OURS: seen.add(i); take.append(authors(w))
        assert len(take) >= n, (pop, s, y, len(take), n)
        sel += take[:n]
    return pop, s, measure(sel)


t0 = time.time(); full, trunc_tot, meta_cnt = {}, 0, {}
with ThreadPoolExecutor(8) as ex:
    futs = [ex.submit(stream, y) for y in YEARS] + [ex.submit(rset, p, s) for p in POP for s in range(20)]
    rs = collections.defaultdict(dict)
    for f in futs:
        r = f.result()
        if len(r) == 4:
            y, got, tr, c = r; trunc_tot += tr; meta_cnt[y] = c
            for i, al in got: full[i] = al
            print("year", y, len(got), "of", c, round(time.time() - t0), "s", flush=True)
        else:
            rs[r[0]][r[1]] = r[2]
print("downloaded", len(full), "works;", calls[0], "calls;", round(time.time() - t0), "s", flush=True)
assert len(full) == sum(meta_cnt.values()), (len(full), sum(meta_cnt.values()))
with gzip.open(OUT + "pmc_full_works.jsonl.gz", "wt") as fh:
    for i, al in full.items(): fh.write(json.dumps([i, al]) + "\n")
ours_in_full = OURS & set(full)
A = dict(with_ours=measure(list(full.values())), without_ours=measure([al for i, al in full.items() if i not in OURS]),
         our_works_in_set=len(ours_in_full), authors_truncated_works=trunc_tot, counts_by_year=meta_cnt)


def summ(v):
    v = sorted(v); return dict(mean=sum(v) / len(v), min=v[0], max=v[-1], values=v)


B = {p: dict(share_one_work=summ([rs[p][s]["share_one_work"] for s in range(20)]),
             bylines_per_work=summ([rs[p][s]["bylines_per_work"] for s in range(20)]),
             authors=summ([rs[p][s]["authors"] for s in range(20)]), sets=rs[p]) for p in POP}
res = dict(ours=ours, our_year_distribution=dict(sorted(yd.items())), A_pmc_full=A, B_random_sets=B, calls=calls[0],
           seconds=round(time.time() - t0))
json.dump(res, open(OUT + "author_repeat_rl744.json", "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "B_random_sets"}, indent=1))
for p in POP: print(p, {k: {kk: vv for kk, vv in B[p][k].items() if kk != "values"} for k in ("share_one_work", "bylines_per_work", "authors")})
