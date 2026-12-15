# Article titles of the Psychology data set from the raw text headers (RL-659): coverage, agreement with OpenAlex titles, whether
# the title lies outside the model's input (above the content start), length, share naming an LLM (pipeline matcher v3.1).
# No fit is read. Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/titles_rl659.py OUT.json
import csv, json, re, sys, unicodedata
import numpy as np
from textcheck import abstracts as T
ids = T.model_articles(); rows = T.region_rows(set(ids)); ft = T.matcher_modules(); M = ft.Matcher()
norm = lambda s: re.sub(r"[^a-z0-9]+", "", re.sub(r"<[^>]+>", "", unicodedata.normalize("NFKD", s)).lower())
META = re.compile(r"^(PMCID|PMID|DOI|Article ID|Article version|Subjects|.{0,40} ID|Series)\b.*:", re.I)
Tt, outside = {}, 0
for a in ids:
    src, r = rows[a]; L = open(T.RAW[src] + a + ".txt", encoding="utf-8", errors="replace").read().split("\n")
    i = next(k for k, l in enumerate(L) if l.strip() == "ARTICLE INFORMATION") + 2
    while i < len(L) and (not L[i].strip() or META.match(L[i])): i += 1
    Tt[a] = L[i].strip(); outside += i < int(r.content_start_line) and i < int(r.divider_line)
W = json.load(open("../diagnostics/author_coverage/openalex_works.json"))["by_id"]
pm = {r["pmcid"]: r["pmid"] for r in csv.DictReader(open("../corpus_statistics/article_types_valid.csv"))}
O = {str(v["pmid"]).rsplit("/", 1)[-1]: v["title"] for v in W.values() if v and v.get("pmid") and v.get("title")}
cmp_ = [(a, Tt[a], O[pm[a]]) for a in ids if pm.get(a) in O]
bad = [x for x in cmp_ if not (norm(x[1])[:40] == norm(x[2])[:40])]
n = np.array([len(t.split()) for t in Tt.values()])
def named(t):          # Matcher.hits returns (accepted hits, rejected hits); every article is anchored (it has LLM sentences)
    return M.hits(t, True)[0]
H = {a: named(t) for a, t in Tt.items()}
k = [a for a in ids if H[a]]
gen = re.compile(r"\b(AI|A\.I\.|artificial intelligence|chatbots?|conversational agents?|language models?|generative|GPT|LLMs?|transformers?|BERT)\b", re.I)
res = dict(articles=len(ids), titles=sum(bool(t) for t in Tt.values()), outside_model_input=int(outside), compared_with_openalex=len(cmp_), same=len(cmp_) - len(bad),
           words=dict(q5=float(np.percentile(n, 5)), median=float(np.median(n)), q95=float(np.percentile(n, 95)), min=int(n.min()), max=int(n.max())),
           llm_term=len(k) / len(ids), llm_or_general_ai_term=sum(bool(H[a]) or bool(gen.search(Tt[a])) for a in ids) / len(ids))
json.dump(dict(summary=res, titles=Tt), open(sys.argv[1], "w"), indent=1, ensure_ascii=False); print(json.dumps(res))
for x in bad[:8]: print("DIFF", x)
for a in sorted(ids, key=lambda a: len(Tt[a].split()))[:8]: print("SHORT", a, Tt[a])
for a in sorted(ids, key=lambda a: -len(Tt[a].split()))[:3]: print("LONG", a, Tt[a][:200])
