"""Abstract-similarity check for the K choice (ticket 107, RL-461 / RL-463): the abstract texts.

Scope (owner): only the articles of the Psychology-trial build (psych_trial_v3), i.e. the 2,136 articles that entered the
model. Their abstracts are taken from the raw full texts on RDS; no API is used.

    python -m textcheck.abstracts build                 # abstract blocks + P2 on them (minutes, CPU, no models but sciSpaCy)
    python -m textcheck.abstracts coref <coref_resolution_v2.py arguments: --shard K --nshards N --resume | --merge --nshards N>
    python -m textcheck.abstracts p7                    # P7 keep rule on the coreference output -> focal text per article
(run from fullscale_pipeline/m1; coref needs PYTHONPATH=$HOME/np1_for_spacy as the P6 runs did)

Two texts per article (both main readings, read together; owner: "I approve option c, include Key Points"):
  * whole abstract: the block between the `=====` divider and the content start (the Introduction heading), with Key Points,
    Highlights, Significance and lay / author summaries kept; publisher boilerplate sections dropped (Supplementary
    Information, trial / systematic-review registration, IRRID, graphical-abstract captions). Only articles whose content
    starts at the Introduction heading (1,916); for the 220 whose content starts at the divider the abstract is inside the
    model's input and its end cannot be found, so they have no abstract here.
  * text (i): the model's own rule applied to that block — P2 v2 (focal sentence ± 1 sentence, focal_extraction_v2.process,
    unchanged), P6 v2 (coref_resolution_v2.py, unchanged: spaCy and LingMess must agree; 2 sentences before a block as
    antecedent context), P7 v2 keep rule (focal_citations_v2.focal_sentences: a sentence is kept when it was focal in P2 or
    a pronoun in it was replaced by a focal term; context sentences dropped). The matcher is focal_terms_v3_1, as in the
    last P2/P6 runs of the build (A3 part 2). Anchoring (ambiguous terms accepted only in an anchored article) is read from
    the article's content regions plus its abstract, so a term means in the abstract what it meant for the model.
    Differences from the model's input, stated: the abstract is raw text (P1 citation masking not applied; abstracts
    rarely cite), and the model's later sentence drop list (AI-use statements, inc_p7) is not applied.

Outputs (RDS, R/m1_textcheck/abstracts/; texts stay on RDS — no author or affiliation data is read or written):
  abstracts.jsonl            one row per model article: pmcid, has_abstract, reason, raw lines, words, dropped sections, text
  clean/<PMCID>.txt          the abstract block as a one-region file (line k = raw line start+k+1), P2's and P6's input
  pp/content_regions_v2.csv  that one region per article (P6 reads its start)
  p6_in/focal_extractions_v2.jsonl, p2_status.csv   P2 records (articles with a focal sentence) and every article's outcome
  p6/ ...                    P6 output (coref_resolved_v2.jsonl after --merge)
  focal_text.jsonl           P7: per article the kept sentences (resolved text), with source p2 / coref
"""
import collections, csv, importlib.util, json, os, re, sys

R = "/mnt/hum01-rds/Basov/p91688di/"
PP, LCS = R + "pmc_preprocessing/", R + "llm_corpus_staging/"
OUT = R + "m1_textcheck/abstracts/"
TRIAL = R + "m1_chunk12v3/psych_trial_v3/"          # fit/data.py BUILD_A
REGIONS = {"main": PP + "content_regions_v2.csv", "gap": LCS + "gap_stage/pmc_preprocessing/content_regions_v2.csv"}
RAW = {"main": LCS + "pure_text_corpus/", "gap": LCS + "pure_text_corpus_gap/"}
DROP_SECTIONS = {"supplementary information", "trial registration", "clinical trial registration",
                 "systematic review registration", "international registered report identifier (irrid)",
                 "graphical abstract", "registration", "trial registration number"}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m


def matcher_modules():
    """focal_terms_v3_1 under the name `focal_terms`, as a3p2_p6.py does (v3.1 imports v3, v3 imports v2)."""
    sys.path.insert(0, PP)
    load("focal_terms", PP + "focal_terms.py")
    load("focal_terms_v3", PP + "focal_terms_v3.py")
    sys.modules["focal_terms"] = load("focal_terms_v3_1", PP + "focal_terms_v3_1.py")
    return sys.modules["focal_terms"]


def is_heading(lines, i):   # P2's rule (focal_extraction_v2.is_heading)
    t = lines[i].strip()
    if not t or len(t.split()) > 12 or t[-1] in ".!?;":
        return False
    return (i == 0 or not lines[i - 1].strip()) and (i == len(lines) - 1 or not lines[i + 1].strip())


def model_articles():
    """The PMCIDs of the trial build's article index, in index order (only the `articles` key is read)."""
    return list(json.load(open(TRIAL + "index.json"))["articles"])


def region_rows(ids):
    import pandas as pd
    rows = {}
    for src in ("main", "gap"):
        d = pd.read_csv(REGIONS[src], dtype=str, keep_default_na=False)
        for r in d[d.pmcid.isin(ids)].itertuples():
            if r.pmcid not in rows:
                rows[r.pmcid] = (src, r)
    return rows


def abstract_block(src, r):
    """(start, lines with dropped sections blanked, dropped headings, whole-article anchoring text) for one article."""
    L = open(RAW[src] + r.pmcid + ".txt", encoding="utf-8", errors="replace").read().split("\n")
    start = int(r.divider_line) + 1
    lines = L[start:int(r.content_start_line)]
    dropped, i = [], 0
    while i < len(lines):
        if is_heading(lines, i) and lines[i].strip().lower().rstrip(":") in DROP_SECTIONS:
            dropped.append(lines[i].strip()); j = i + 1
            while j < len(lines) and not (lines[j].strip() and is_heading(lines, j)):
                j += 1
            for k in range(i, j):
                lines[k] = ""
            i = j
        else:
            i += 1
    content = "\n".join("\n".join(L[int(x["start"]):int(x["end"])]) for x in json.loads(r.regions_json))
    return start, lines, dropped, content


class AnchorFromArticle:
    """Matcher wrapper for P2: anchor_hits answers for the current article (content regions + abstract), not for the text P2
    passes (the abstract alone); hits() is the v3.1 matcher's own."""
    def __init__(self, M):
        self.M, self.anchored = M, {}
        self.current = None

    def anchor_hits(self, _text):
        return [1] if self.anchored[self.current] else []

    def hits(self, *a, **k):
        return self.M.hits(*a, **k)


def build(ids_file=None):
    ft = matcher_modules()
    p2 = load("focal_extraction_v2", PP + "focal_extraction_v2.py")
    import spacy
    os.makedirs(OUT + "clean", exist_ok=True); os.makedirs(OUT + "pp", exist_ok=True); os.makedirs(OUT + "p6_in", exist_ok=True)
    ids = [l.strip() for l in open(ids_file) if l.strip()] if ids_file else model_articles()
    rows = region_rows(set(ids))
    M = ft.Matcher(); W = AnchorFromArticle(M)
    p2._nlp = spacy.load("en_core_sci_sm", disable=["tagger", "ner", "lemmatizer"]); p2._nlp.max_length = 5_000_000
    p2._M = W; p2.CLEAN = OUT + "clean/"
    p2._regions = {}
    c = collections.Counter()
    with open(OUT + "abstracts.jsonl", "w", encoding="utf-8") as fa, open(OUT + "p6_in/focal_extractions_v2.jsonl", "w", encoding="utf-8") as fp, \
         open(OUT + "p2_status.csv", "w", newline="") as fs, open(OUT + "pp/content_regions_v2.csv", "w", newline="") as fr:
        ws = csv.writer(fs); ws.writerow(["pmcid", "status", "focal_sentences", "sentences_out", "blocks", "rejected_hits"])
        wr = csv.writer(fr); wr.writerow(["pmcid", "regions_json"])
        for pm in ids:
            if pm not in rows:
                c["no content-region row"] += 1
                fa.write(json.dumps(dict(pmcid=pm, has_abstract=False, reason="no content-region row")) + "\n"); continue
            src, r = rows[pm]
            if r.start_rule != "introduction":
                c[f"start rule {r.start_rule}"] += 1
                fa.write(json.dumps(dict(pmcid=pm, has_abstract=False, reason=f"content starts at {r.start_rule}")) + "\n"); continue
            start, lines, dropped, content = abstract_block(src, r)
            text = "\n".join(x for x in lines if x.strip())
            nw = len(text.split())
            if nw == 0:
                c["empty block"] += 1
                fa.write(json.dumps(dict(pmcid=pm, has_abstract=False, reason="empty block")) + "\n"); continue
            c["abstract"] += 1; c["dropped sections"] += len(dropped)
            fa.write(json.dumps(dict(pmcid=pm, has_abstract=True, reason="", source=src, raw_line_first=start + 1,
                                     raw_line_last=start + len(lines), words=nw, dropped=dropped, text=text), ensure_ascii=False) + "\n")
            open(OUT + f"clean/{pm}.txt", "w", encoding="utf-8").write("\n".join(lines))
            wr.writerow([pm, json.dumps([dict(id=1, kind="abstract", start=start, end=start + len(lines))])])
            p2._regions[pm] = {1: dict(id=1, start=start)}
            W.anchored[pm] = bool(M.anchor_hits(content + "\n" + text)); W.current = pm
            st, rec, err = p2.process((pm, [pm + ".txt"], None))
            if err:
                raise RuntimeError(err)
            c[f"P2 {st['status']}"] += 1
            ws.writerow([pm, st["status"], st["focal_sentences"], st["sentences_out"], st["blocks"], st["rejected_hits"]])
            if rec:
                fp.write(json.dumps(rec, ensure_ascii=False) + "\n")
    json.dump(dict(c), open(OUT + "build_summary.json", "w"), indent=1)
    print(json.dumps(dict(c), indent=1))


def coref(argv):
    """P6 v2 unchanged, with its module paths pointed at OUT (as a3p2_p6.py does)."""
    matcher_modules()
    m = load("coref_resolution_v2", PP + "coref_resolution_v2.py")
    m.LCS, m.PP, m.CLEAN = OUT + "p6_in/", OUT + "pp/", OUT + "clean/"
    if "--outdir" not in argv:
        argv = argv + ["--outdir", OUT + "p6/"]
    sys.argv = ["coref_resolution_v2.py"] + argv
    m.main()


def p7():
    """P7 v2 keep rule (focal_citations_v2.focal_sentences, copied: that module loads its citation dictionaries on import)."""
    M = matcher_modules().Matcher()
    c = collections.Counter()
    with open(OUT + "p6/coref_resolved_v2.jsonl", encoding="utf-8") as fi, open(OUT + "focal_text.jsonl", "w", encoding="utf-8") as fo:
        for line in fi:
            rec = json.loads(line)
            alltext = " ".join(s["text"] for b in rec["blocks"] for s in b["sentences"])
            anchored = bool(M.anchor_hits(alltext))
            kept = []
            for b in rec["blocks"]:
                for s in b["sentences"]:
                    if s["focal"]:
                        kept.append(dict(sid=s["sid"], source="p2", text=s["text_resolved"]))
                        continue
                    extra = sorted({t for x in s["replacements"] for t, _, _ in M.hits(x["replacement"], anchored)[0]})
                    if extra:
                        kept.append(dict(sid=s["sid"], source="coref", text=s["text_resolved"], terms=extra))
            c["articles"] += 1; c["sentences"] += len(kept); c["from coref"] += sum(k["source"] == "coref" for k in kept)
            c["replacements"] += sum(len(s["replacements"]) for b in rec["blocks"] for s in b["sentences"])
            fo.write(json.dumps(dict(pmcid=rec["pmcid"], n=len(kept), sentences=kept), ensure_ascii=False) + "\n")
    json.dump(dict(c), open(OUT + "p7_summary.json", "w"), indent=1)
    print(json.dumps(dict(c), indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build":
        build(sys.argv[sys.argv.index("--ids") + 1] if "--ids" in sys.argv else None)
    elif cmd == "coref":
        coref(sys.argv[2:])
    elif cmd == "p7":
        p7()
    else:
        raise SystemExit(__doc__)
