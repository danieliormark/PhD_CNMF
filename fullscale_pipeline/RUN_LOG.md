# Full-scale run log (append-only)

> **Terminology note (2026-12-09, RL-533):** in this record "reading" has three meanings — a **measure** (an instrument with a formula and a value: AP, β, seesaw score, membership share), a **measurement** (a procedure applying measures after the fit or to the data), or an **interpretation** (what we conclude). Rewritten in place on 2026-12-09 at the owner's request (RL-534: "yes, rewrite the historical records too") to those three words (GLOSSARY term 21; SESSION_PROTOCOL §L); "content reading" became "content inspection". Kept: owner quotes, ordinary-English uses (reading a file, an article or a sample; blind reading and reading checks of texts), file and job names (`readings.json`, re-readings job), and RL-532/533, which discuss the word itself.


Every action on full-scale data or code is recorded here, newest at the bottom. Rules:
`SESSION_PROTOCOL.md` §J. Stage IDs refer to [`PIPELINE.md`](PIPELINE.md). Entries are never edited
afterwards; a correction is a new entry that cites the old one.

**Entry types.** `RUN` a stage was executed · `CODE-CHANGE` a script or list was edited ·
`AUDIT` read-only check. **Provenance.** `LIVE` written when the action happened ·
`RECONSTRUCTED` rebuilt on 2026-09-24 from logs and file times, with the evidence named.

**Script version at run time.** A script whose modification time precedes the run, and which has
not been changed since, is taken to be the version that ran (sha256 in PIPELINE.md, Appendix C).
Where a script was edited after the run, the run-time version is stated as *not recoverable*.

Exploratory diagnostics (searches, trials, sample scans) are not logged here; they go to a
separate diagnostics log (SESSION_PROTOCOL.md §J).

Paths use the abbreviations of PIPELINE.md (`R`, `LCS`, `PP`, `PG`).

---

## Reconstructed history (2026-05 to 2026-06)

**RL-001 · 2026-05-09 · R2 · RUN · RECONSTRUCTED**
`python3 fetch_s3_pmc.sh` under `nohup`. Input: a target list of **34,453** IDs (its generating
query is not preserved). Result: 34,398 downloaded, 55 not found. Evidence: `LCS/modern_download.log`.
Script version: mtime 2026-05-09 18:33, before the run.

**RL-002 · 2026-05-13 · R1 · RUN · RECONSTRUCTED**
`query_pmc_entrez.py` under `nohup`. Output `LCS/target_pmcids.txt` and `target_metadata.json`,
**34,800** IDs. Evidence: `R/pmc_metadata_log.txt`. Script version: *not recoverable* (edited
2026-09-23).

**RL-003 · 2026-05-14 · R3 · RUN · RECONSTRUCTED**
`isolate_delta.py`, then `fetch_delta_pmc.py`. The script states 402 missing IDs
(34,800 − 34,398). Texts on disk afterwards: 34,751 `[DERIVED]`. No log survives; evidence: script
mtimes 2026-05-14 and the comment in `fetch_delta_pmc.py`. Script version: as on disk.

**RL-004 · 2026-05-14/15 · P0 · RUN · RECONSTRUCTED · GAP**
`PP/sequence_metadata.csv` (05-14) and `PP/sequence_metadata_relaxed.csv` (05-15, 31,511 rows) were
produced by code that was not preserved. Evidence: file times only.

**RL-005 · 2026-05-16 · P1 · RUN · RECONSTRUCTED**
`nohup python3 citation_standartization_soft_masking.py`. 28,284 documents masked. Evidence:
`PP/masking_execution.log`. Script version: as on disk (mtime 05-16 01:03).

**RL-006 · 2026-05-16 · P2 · RUN · RECONSTRUCTED**
`nohup python3 focal_window_extraction.py`. 22,795 documents with focal windows, written to
`LCS/focal_extractions_v1.jsonl` (23:18). Evidence: `PP/extraction.log`. Script version:
*not recoverable* (edited 2026-09-23; the earlier hardcoded list lacked the chatbot names).

**RL-007 · 2026-05-17 · P2d · RUN · RECONSTRUCTED**
`exclusion_diagnostics.py` → `PP/exclusion_report.csv`, 5,489 rows. Evidence: script and file times.

**RL-008 · 2026-05-18 · P3, P4, P5 · RUN · RECONSTRUCTED**
`citation_resolution_1_inventory.py` (13,271 documents), `citation_resolution_2_api.py` (105,389
tokens mapped), `citation_resolution_3_translate.py` (22,795 documents to
`LCS/focal_extractions_v2_resolved.jsonl`). Evidence: `PP/phase2.log`, `PP/phase3.log`, output files.
Script versions: as on disk.

**RL-009 · 2026-05-19/20 · P6 · RUN · RECONSTRUCTED**
`citation_resolution_4_coref.py`: 22,795 processed, 22,572 kept, 223 dropped, 0 failed.
Evidence: `PP/phase4.log`. Script version: as on disk (mtime 05-19 20:01).

**RL-010 · 2026-05-20 21:58 · P7 · RUN · RECONSTRUCTED**
`citation_resolution_4b_restore.py`: 223 documents appended to v3, flag `restored_from_v2`.
v3 now 22,795 unique PMCIDs. Evidence: v3 file contents (verified 2026-09-24); no log.

**RL-011 · 2026-05-21 00:35 · G1 · RUN · RECONSTRUCTED**
`01_matrix_partition.py` → 50 shards, 22,795 lines. Evidence: file times and contents.

**RL-012 · 2026-05-21/22 · G2 (v1) · RUN · RECONSTRUCTED · SUPERSEDED**
`sbatch submit_array.sh` (array 1-50%15), job **15138115**, `02_transformer_node.py`. 50 databases in
`PG/output_sqlite/`, no provenance link. Evidence: `PG/scripts/logs/node_15138115_*`.

**RL-013 · 2026-05-30 19:22–19:50 · G3 · RUN · RECONSTRUCTED**
`sbatch submit_4h.sh` (array 1-500; tasks 1–50 worked), `chunk_4h_hpc.py`. 50 curated databases.
SLURM job ID not recorded in the logs. Evidence: `PG/logs/cluster_*.log`, file times. Note: the raw
v2 databases it read were regenerated on 2026-06-01 (RL-014); a first v2 parse before 05-30 is
implied but has no log `[INFERENCE]`.

**RL-014 · 2026-06-01 00:44–23:08 · G2 (v2) · RUN · RECONSTRUCTED**
`sbatch submit_v2.sh` (array 1-50%15), job **15772611**, `parse_stage_v2.py` (mtime 05-31 18:29).
50 databases `PG/output_sqlite_v2/db_provenance_NN.sqlite`. Evidence: `PG/scripts/logs_v2/`.

## Live entries

**RL-015 · 2026-09-23 · P2, P6, G3 word list · CODE-CHANGE · LIVE**
33 general LLM/chatbot names added to `focal_window_extraction.py` (hardcoded list) and
`PP/focal_words.txt` (both 13:31). Reason: the May list lacked ChatGPT, Claude, Grok and related
names; exact-phrase policy (bare GPT, Llama, PaLM, Perplexity collide with other biomedical uses).
Deviation D1. **P2 not re-run.**

**RL-016 · 2026-09-23 · R1 · CODE-CHANGE · LIVE**
The same 33 names added to `BASE_QUERY` in `query_pmc_entrez.py` (`[Title/Abstract]`).
Backups made first: `LCS/target_pmcids.pre_llm_terms_backup_20260923_133436.txt` and
`target_metadata.pre_llm_terms_backup_20260923_133436.json`.

**RL-017 · 2026-09-23 13:34–13:43 · R1 · RUN · LIVE**
`nohup python3 -u query_pmc_entrez.py` on the `incline` host, no SLURM, anonymous NCBI rate
(0.35 s). Result: **46,241** unique PMCIDs, `LCS/target_pmcids.txt` and `target_metadata.json`
(both 46,241 entries). About 9 minutes. Script version at run time: *not recoverable* (the
API-key edit of RL-018 followed). Deviation D1.

**RL-018 · 2026-09-23 13:47 · R1 · CODE-CHANGE · LIVE**
`query_pmc_entrez.py`: NCBI key read from `NCBI_API_KEY`, interval 0.11 s with a key. No key is
stored in the script. Deviation D2. Not yet used in a run.

**RL-019 · 2026-09-24 13:05 · R3 · RUN · LIVE**
`python3 isolate_delta.py` on `incline`. 11,555 IDs written to `LCS/delta_pmcids.txt`.
sha256 `8b3877541844`.

**RL-020 · 2026-09-24 13:15 · R3 · CODE-CHANGE · LIVE**
New `submit_delta_fetch.sh` (sha256 `69545e630577`). A first version requested four cores and was
rejected by SLURM on the `serial` partition; corrected to one core. Deviation D5.

**RL-021 · 2026-09-24 13:18–16:07 · R3 · RUN · LIVE**
`sbatch submit_delta_fetch.sh`, job **21295326**, `fetch_delta_pmc.py` (sha256 `b620c1b961d8`), CSF3
`serial`. 11,491 downloaded, 64 not found; empty error log. Evidence: `R/slurm-21295326.out`.

**RL-022 · 2026-09-24 ~19:30 · R2/R3 · AUDIT · LIVE**
Read-only checks: 46,242 texts on disk, no empty files; the 64 unfetched IDs equal the 64 failure lines
of the job; 65 files on disk are not in the current target list; `aws s3 ls` for all 64 unfetched IDs:
22 exist under versions outside 1–4, 42 have no folder. Deviation D4 opened. No file under `R`
was modified. Scratch files only in `/tmp`.

**RL-023 · 2026-09-24 · G1–G3 · AUDIT · LIVE**
Read-only: 50 shards (22,795 lines), 50 raw v2 and 50 curated databases; every curated database is
older than its raw database (50 of 50); v3 has 22,795 unique PMCIDs of which 223 are flagged
`restored_from_v2`; 22,756 of them are in the current 46,241 list. Recorded in PIPELINE.md §3, §6.

**RL-024 · 2026-09-24 21:56 · P0 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/build_content_regions.py` (sha256 `16b485d1f3ea`) replaces the lost May generator.
Rules and reasons: PIPELINE.md D8. Created in the RDS directory: this script and, by RL-025, one
output file. `sequence_metadata_relaxed.csv` was not touched. Deviation D8.

**RL-025 · 2026-09-24 21:56–21:58 · P0 · RUN · LIVE**
`python3 build_content_regions.py` on `incline32`, no SLURM, 1 min 43 s. Inputs: `LCS/target_pmcids.txt`
(46,241; 46,177 have a text) and `LCS/pure_text_corpus/`. Output `PP/content_regions_v2.csv`, 46,177 rows:
`ok` 41,243, `no_closing_heading` 2,796, `headingless` 1,635, `no_end_marker` 503; start rule
Introduction 38,179, divider 7,998; 9,807 articles with at least one extra region (Supplementary 3,216,
Ethics 7,269). Downstream stages P1–G3 not re-run. Deviation D8.

**RL-026 · 2026-09-25 13:46 · F1 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/build_article_blacklist.py` (sha256 `b6b7ccc67a19`). Created in the RDS directory:
this script and, by RL-027, `llm_corpus_staging/article_blacklist.csv`. Batch 1 removes four paper types
chosen by the project owner: correction/erratum/retraction, case report, unclassified, guideline/consensus.

**RL-027 · 2026-09-25 13:46–13:47 · F1 · RUN · LIVE**
`python3 build_article_blacklist.py` on `incline`, no SLURM, 20 s. 46,177 articles classified; 1,714
blacklisted (unclassified 1,259, case report 337, correction/erratum/retraction 97, guideline/consensus 21).
Output `LCS/article_blacklist.csv` (pmcid, title, reason, basis, added). No later stage reads it yet.

**RL-028 · 2026-09-25 13:57 · F1 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/append_blacklist_preprints.py` (sha256 `0b2adc269c48`). Rule: an article is a preprint
only if its header says `Article version: preprint` AND its journal is a preprint server. Reasons: avoids
duplicates of published papers; preprint repositories are excluded by agreement with colleagues.

**RL-029 · 2026-09-25 13:57 · F1 · RUN · LIVE**
`python3 append_blacklist_preprints.py` on `incline`, no SLURM, 35 s. Backup first:
`LCS/article_blacklist.before_preprints_20260925.csv`. Appended 1,475 rows with reason `preprint` (bioRxiv 657,
medRxiv 408, ArXiv 222, Research Square 188); none was already on the list. The header status, the journal
and (for the 1,144 articles with a May lookup) PubMed's Preprint type agree with no exceptions. List now
3,189 rows, 3,189 distinct articles. No later stage reads it yet.

**RL-030 · 2026-09-25 14:02 · F1 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/fetch_pubmed_types_unclassified.py` (sha256 `140dd1cccd80`): reads the PMID from each
text header and queries PubMed esummary for publication types. Key read from `NCBI_API_KEY`, not stored.
No contact e-mail is sent; only a tool name.

**RL-031 · 2026-09-25 14:02:41–14:02:52 · F1 · RUN · LIVE**
`python3 fetch_pubmed_types_unclassified.py` on `incline`, no SLURM, with the API key, 6 requests of 200.
Input: the 1,098 blacklisted "unclassified" articles never looked up in May. 1,006 had a PMID in the header and
all returned publication types; 92 had no PMID. Output `PP/pubmed_types_unclassified_20260925.csv`.

**RL-032 · 2026-09-25 14:03 · F1 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/refine_blacklist_unclassified.py` (sha256 `6c4defcb9e3e`). Rules by the project owner:
no PubMed record or type Address stay on the list; blacklisted categories stay with an updated reason; any other
type is admissible and is removed.

**RL-033 · 2026-09-25 14:03 · F1 · RUN · LIVE**
`python3 refine_blacklist_unclassified.py` on `incline`, 2 s. Backup first:
`LCS/article_blacklist.before_unclassified_refine_20260925.csv`. Of 1,259 unclassified: 952 admissible and removed
(research article 721, review 172, editorial 28, letter 13, systematic review 11, perspective/news 6, protocol 1;
written to `LCS/article_blacklist_removed_20260925.csv`); 252 stay as `no_pubmed_record` (160 from the May
lookup plus 92 with no PMID in the header); 40 stay as `case_report`; 14 as `correction_erratum_retraction`;
1 as `address`. List now 2,237 rows, all distinct articles. No later stage reads it yet.

**RL-034 · 2026-09-25 14:12 · F2 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/title_levenshtein_duplicates.py` (sha256 `a4bcd509b52c`); new package `rapidfuzz` 3.14.5
installed into `tensor_env` (`pip install --no-deps`). Created in the RDS directory: the script and the folder
`llm_corpus_staging/title_screen/`.

**RL-035 · 2026-09-25 14:13–14:14 · F2 · RUN · LIVE**
`python3 title_levenshtein_duplicates.py --workers 8` on `incline`, no SLURM, 63 s. 43,940 articles not on the
blacklist, 43,921 with a usable title. 825 pairs at normalised distance 0.30 or less (distance 0: 46; up to
0.05: 83; up to 0.10: 134; up to 0.15: 235; up to 0.20: 319; up to 0.25: 476). 101 clusters (219 articles) at 0.10
or less. Random pairs: median distance 0.76, lowest 1% at 0.66. No article was blacklisted from this result.

**RL-036 · 2026-09-25 14:36 · F2 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/resolve_duplicate_pairs.py` (sha256 `06b6bc5a0975`). Rules by the project owner: keep
originals and blacklist comments and replies; blacklist both members when authors are the same or partly
overlapping; blacklist articles with no PubMed record; erratum and retracted-and-republished links blacklisted;
for different authors, compare the openings and blacklist both members at low distance. "Blacklist" and
"remove" mean the same. Two dry runs preceded the apply run; they changed the rules once (a PubMed type alone
counts as a comment signal only when the titles are within 0.15) and added title patterns.

**RL-037 · 2026-09-25 14:37 · F2 · RUN · LIVE**
`python3 resolve_duplicate_pairs.py --apply --intro-threshold 0.5` on `incline`, no SLURM, 18 s, with the API key
(PubMed efetch, 6 requests). Backup first: `LCS/article_blacklist.before_duplicates_20260925.csv`. 825 pairs from
the title screen: comment or reply 232, no PubMed record 29, different authors 25, same authors 16, overlapping
authors 11, retracted-republished 1, no signal 511 (series and shared templates, left alone). Different-author
opening distances: 0.40, 0.41, then 0.70 and above; threshold 0.5 blacklisted two pairs (conference-abstract
editions). Appended 293 rows: comment_or_reply 194, no_pubmed_record 42, same_authors 29, overlapping_authors 22,
similar_introduction 4, retracted_republished_or_reprint 2. List now 2,530 rows, all distinct articles.
Decisions file: `LCS/title_screen/duplicate_decisions_v1.csv`. No later stage reads the blacklist yet.

**RL-038 · 2026-09-25 14:46 · F2 · CODE-CHANGE · LIVE**
`resolve_duplicate_pairs.py` edited (sha256 now `5a53f637e7eb`; RL-036 version `06b6bc5a0975`). The PubMed-link, no-record
and author rules now reach title distance 0.30 (before: 0.15); the introduction check and the PubMed-type comment
signal stay at 0.15; new `--tag` option for output names. Reason: the project owner asked for the 32 same or partly
overlapping-author pairs and the 15 no-record pairs in the 0.15 to 0.30 band to be blacklisted as well.

**RL-039 · 2026-09-25 14:48 · F2 · RUN · LIVE**
`python3 resolve_duplicate_pairs.py --apply --tag v2 --intro-threshold 0.5` on `incline`, no SLURM, 13 s, with the
API key. Backup first: `LCS/article_blacklist.before_duplicates_v2_20260925.csv`. Appended 68 rows (overlapping
authors 31, same authors 22, no PubMed record 15). List now 2,598 rows, all distinct articles. Decisions file:
`LCS/title_screen/duplicate_decisions_v2.csv`. No later stage reads the blacklist yet.

**RL-040 · 2026-09-25 18:24–18:34 · F1/F2 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/article_blacklist.py` applies every blacklist rule in one command (R1 preprints, R2 paper
types, R3 no usable type, R4 duplicate screen and pair decisions, R5 comment-like titles) and replaces the six
scripts of RL-026 to RL-039 and the heading screen. Rules: PIPELINE.md, stage rows F1 and F2. Differences from the
incremental build, all agreed with the project owner: a preprint is recognised by the header status alone; comment-like
titles are blacklisted with or without a partner; same or overlapping-author pairs are blacklisted only as definite
copies (50% shared phrases), the rest are left pending for a test on the focal windows; PubMed types now come from one
fresh esummary lookup of every article, cached. First version (sha256 `e5d422ede9c3`, 18:24): its output was discarded
because a generic PubMed "Journal Article" beat a specific Subjects label, contrary to the stated rule (79 type reasons
differed from the previous list). Corrected version sha256 `27f6f58fec51` (18:34).

**RL-041 · 2026-09-25 18:24–18:36 · F1/F2 · RUN · LIVE**
`python3 article_blacklist.py --out ../llm_corpus_staging/article_blacklist_consolidated.csv --compare
../llm_corpus_staging/article_blacklist.csv --workers 8` on `incline`, no SLURM, with the API key. The first run
built the PubMed cache (45,398 esummary records, about 9 minutes, and 951 efetch records); the corrected run took 92 s
from the cache. 46,177 articles, 824 title pairs at 0.30 or less, 2,683 blacklisted, 43,494 remaining. By reason:
preprint 1,475; case report 447; no PubMed record 256 (article level) and 57 (in pairs); comment or reply 194 (in
pairs) and 83 (unpaired); correction/erratum/retraction 112; guideline/consensus 39; definite copies 13; similar
introduction 4; retracted-republished 2; address 1. Against the previous list (2,598): 94 only in the old one (90
same or overlapping-author articles now pending, 4 PubMed changes), 179 only in the new one (83 unpaired comments, 72
case reports and 20 guideline/consensus items found through the Subjects line, 4 with no PubMed record). 49
same or overlapping-author pairs are `pending_window_check`. The output was then renamed to
`LCS/article_blacklist.csv`; the previous list is kept as `LCS/article_blacklist.previous_incremental_20260925.csv`.
Other outputs: `LCS/blacklist_decisions.csv`, `LCS/blacklist_summary.json`, `LCS/blacklist_diff.csv`,
`LCS/blacklist_cache/`. No later stage reads the blacklist yet.

**RL-042 · 2026-09-25 18:57 · F3 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/author_rules_expansion.py` (sha256 `54ac879abe13`): author-based rules appended to the existing
blacklist so that `article_blacklist.py` need not be rerun now. Rules by the project owner: articles with no authors in
PubMed, with only group or consortium authors, and Springer conference chapters whose author block lists the volume
editors are blacklisted; one-author articles are kept. Two additions of mine, both small: articles with no PubMed record
and no author line in the header (12), and the editor detector (header Journal ID is an ISBN, 33 articles). The PubMed
author cache (43,053 records from an esummary lookup made earlier the same day) was copied to
`LCS/blacklist_cache/pubmed_esummary_authors.json`.

**RL-043 · 2026-09-25 18:58 · F3 · RUN · LIVE**
`python3 author_rules_expansion.py` (dry run) then `--apply` on `incline`, no SLURM, 6 s, one PubMed request. Backup first:
`LCS/article_blacklist.before_author_rules_20260925.csv`. 43,494 whitelist articles; 116 blacklisted: no authors in
PubMed 50, volume-editor book chapters 33, group-only 21, no author line in the header 12. List now 2,799 rows, all
distinct articles; 43,378 remain. Decisions file `LCS/author_rules_decisions.csv`. No later stage reads the blacklist yet.

**RL-044 · 2026-09-25 19:06 · F4 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/build_exclusion_list.py` (sha256 `fb8362059530`). It combines the article blacklist with the P0
structural status into one exclusion list and a whitelist, so later stages read one file. Reason: the structural rule
existed only as the `status` and `include` columns of `content_regions_v2.csv`, which no other script read.

**RL-045 · 2026-09-25 19:07 · F4 · RUN · LIVE**
`python3 build_exclusion_list.py` on `incline`, no SLURM, 4 s. 46,177 articles: 6,878 excluded (blacklist 2,799; P0
structure 4,079: no closing heading 2,484, headingless 1,234, no end marker 361); whitelist 39,299. Outputs
`LCS/article_exclusions.csv` and `LCS/article_whitelist.txt`. Nothing later reads them yet.

**RL-046 · 2026-09-25 20:04 · P1 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/citation_masking_v2.py` (sha256 `4b1914d65aa6`), with a built-in self-test of 68 cases. Rules and
reasons: PIPELINE.md D9. It replaces `citation_standartization_soft_masking.py` and the citation resolution of P3 to P5
in the chain; the old scripts and their outputs are untouched.

**RL-047 · 2026-09-25 20:04 · P1 · RUN · LIVE (test only)**
`python3 citation_masking_v2.py --selftest`: 68 of 68 passed. `python3 citation_masking_v2.py --limit 200 --workers 8
--outdir <scratch folder>` on `incline`, no SLURM. 200 random whitelist articles; all outputs went to a scratch folder
outside the RDS directory. Deleted: 5,540 numeric brackets, 1,115 numeric parentheses, 1,419 parenthetical
author-year groups; 575 narrative citations became tokens; 1,710 cited works in the dictionary, 82% of them matched to
the visible reference list (17 of the 200 articles have no visible list); 250 matches ambiguous. Not run on the
whole whitelist.

**RL-048 · 2026-09-25 20:25 · P1 · CODE-CHANGE · LIVE**
`citation_masking_v2.py` edited (sha256 now `8e468a30f3ea`; RL-046 version `4b1914d65aa6`). New narrative forms become one
token: an author followed by a journal and a year ("Dong et al. (Eur J Radiol, 2026)", only when a journal-like word is
present), and "et al." or multi-author names followed by a reference number ("Dong et al. [12]", number = position in
the reference list). Self-test 81 of 81. A rerun on the same 200-article sample in a scratch folder gave 1,222 narrative
tokens (575 before), of which 477 cited works came from the "Author [n]" form. Still not run on the whole whitelist.

**RL-049 · 2026-09-25 20:33 · P0 · CODE-CHANGE · LIVE**
`build_content_regions.py` (sha256 now `64e959d673a0`; RL-024 version `16b485d1f3ea`): extra windows are capped (next heading of any
kind, 60 lines after their heading, or the References heading). Reason and effect: PIPELINE.md D10.

**RL-050 · 2026-09-25 20:33–20:36 · P0 · RUN · LIVE**
`python3 build_content_regions.py` on `incline`, 2 min 22 s. The previous output was first renamed to
`PP/content_regions_v2.before_region_cap.csv`. 46,177 rows; every column except `regions_json` is identical, so main windows, statuses and
the whitelist are unchanged (F4 not rerun). `regions_json` changed for 2,637 articles; extra windows 10,485 to 9,120; longest 61 lines.

**RL-051 · 2026-09-25 20:36–21:02 · P1 · CODE-CHANGE · LIVE**
`citation_masking_v2.py` (sha256 now `cee75d17e1d4`; RL-048 version `8e468a30f3ea`): superscript rule (evidence and vetoes in the
script's docstring), deletions that keep line breaks (before, 20 of 495 regions lost up to 8 lines), heading lines skipped by the
superscript rule, removal of empty parentheses left by deleted citations, and a fix for author names starting with letters outside
Latin-1 (the first full run crashed on "Šaltenis" after 4 seconds; its partial outputs were deleted with the project owner's approval).
Self-test 116 of 116. New input file `PP/citation_lexicon_v1.json` (sha256 `da5024dfdaa3`, built by `--build-lexicon` in 33 s).

**RL-052 · 2026-09-25 21:03–21:09 · P1 · RUN · LIVE**
`python3 citation_masking_v2.py --workers 8` on `incline`, no SLURM, 373 s. The previous complete run (20:54–21:00, script sha256
`81a6ccf60932`, without the empty-parenthesis cleanup) was renamed to `*.previous` and is kept until its deletion is approved. Input:
`LCS/article_whitelist.txt` (39,299) with `PP/content_regions_v2.csv`. Output in `LCS/`: `masked_corpus_v2/` (47,619 region files, exactly the
regions P0 defines; 0 regions changed their line count), `citation_dictionary_v2.jsonl` (412,616 cited works; 355,911 of 397,650 matched to the
visible reference list in articles that have one, 90%; 3,295 articles have no visible list), `citation_marks_v2.jsonl` (283,362 deleted
parenthetical citations), `superscript_residuals_v2.jsonl` (17,570 weak superscripts for post-processing), `citation_masking_v2_summary.json`.
Removed: 1,088,039 numeric brackets, 188,086 numeric parentheses, 283,362 parenthetical author-year groups, 320,707 superscripts (11,956
articles cite by superscript); 213,485 narrative citations became tokens. Old P1 outputs and P3 to P5 are untouched. P2 does not read
the new files yet.

**RL-053 · 2026-09-25 21:15–21:23 · P1 · CODE-CHANGE · LIVE**
`citation_masking_v2.py` (sha256 now `2d378caabeb6`; RL-051 version `cee75d17e1d4`): a token that touches a letter or digit in the raw text
gets a space, so it no longer fuses with the next word ("a9761198r25A new", "a13245614r71and"). Found by a line-by-line alignment test of the
RL-052 outputs (293 of 9.2 million lines were not the raw line with deletions only; 143 articles). Self-test 119 of 119.

**RL-054 · 2026-09-25 21:23–21:29 · P1 · RUN · LIVE**
`python3 citation_masking_v2.py --workers 8`, 370 s, on `incline`. Same counts as RL-052 (39,299 articles, 47,619 region files, 412,616 cited works;
deletions and tokens unchanged). The RL-052 outputs were renamed to `*.run2103`; the first run's outputs remain as `*.previous`. Alignment test of
every masked region against its raw region (read-only): line counts equal in all 47,619; no region ends after its reference heading; the first line
is identical in all 47,619 regions; the last line is identical in 47,610 and differs by deletions only in 9; of the last non-empty lines 44,111 are
identical and 3,508 differ by deletions only; 46 of 9.2 million lines are not deletions-only, all of them inserted commas (47) or one curly possessive,
from tokens joined for a citation with several years. This run supersedes RL-052.

**RL-055 · 2026-09-25 · P1 · CLEANUP · LIVE**
Deleted, with the project owner's approval, the two superseded complete runs of P1 v2 outputs: `LCS/masked_corpus_v2.previous/` (the 20:54 run) and
`LCS/masked_corpus_v2.run2103/` (the 21:03 run), about 11 GB each, together with the matching `.previous` and `.run2103` copies of
`citation_dictionary_v2.jsonl`, `citation_marks_v2.jsonl`, `superscript_residuals_v2.jsonl` and `citation_masking_v2_summary.json`. They were replaced
by the run of RL-054 (21:23) and had no diagnostic value. The final outputs are intact (47,619 masked files). The sizes named earlier in the session were wrong.

**RL-056 · 2026-09-25 21:40–22:14 · P1b · CODE-CHANGE · LIVE**
New `pmc_preprocessing/nonprose_removal_v1.py` (sha256 `098d19ecbfde`). Rules and reasons: the script's docstring and PIPELINE.md stage row P1b.
Built from a survey of 500 articles (16% of the main-window lines are table rows) and a small graphbrain probe (a parenthetical such as "(p < 0.05)"
adds a junk argument to the main relation; "L = a + b" pollutes the subject; a bare "≥" becomes an atom while "at least" parses cleanly).
Four audit rounds on scratch samples changed the rules: equation-like lines need a real operator ("2-13b-chat" and "Run 2/3" had been blanked),
scale legends such as "(1=extremely likely)" and "(correct=1)" are kept, decimals without a leading zero ("p < .001") and fit indices (CFI, TLI,
CMIN/DF, chi-square with degrees of freedom) are removed, and space-free tokens with a Unicode math operator are removed. Self-test 85 of 85.

**RL-057 · 2026-09-25 22:11–22:16 · P1b · RUN · LIVE (tests only)**
Runs on random samples of the whitelist (300 articles, then three of 600), all outputs in a scratch folder outside the RDS directory. Last sample:
726 files, 137,439 lines; no line count changed; 0 cleaned lines that are not the masked line with removals only; 17.7% of the lines that mention
ChatGPT, GPT-4, LLM or BERT changed (mostly table rows and statistics). Not run on the corpus.

**RL-058 · 2026-09-25 22:20–22:50 · P1b · CODE-CHANGE · LIVE**
`nonprose_removal_v1.py` edited (sha256 now `282bc1d24475`; RL-056 version `098d19ecbfde`), after the project owner asked why symbols and captions were kept. Added: caption lines
("Table 3", "Fig. 1", "Figure 2" followed by a capitalised word) are blanked while running sentences ("Table 5 shows ...") stay (in 600 articles 2,800 caption-like lines and
519 running sentences); symbols become words or disappear (degrees, micro-units, squared, cubed, times; "±" deleted); "=" deleted inside formula fragments and "equals" only
for plain statements; hexadecimal codes deleted. Order fixed so equation lines are recognised before symbols are rewritten; web addresses are protected. Self-test 107 of 107.

**RL-059 · 2026-09-25 22:40–22:50 · P1b · RUN · LIVE (tests only)**
Fresh random samples of 700 articles into scratch folders outside the RDS directory. Last: 849 files, 163,001 lines, no line count changed, no line that is not the masked
line with removals and inserted words; symbols left: "=" in 36 lines (inside web addresses); 268 "equals" conversions (539 before the last tightening). Not run on the corpus.

**RL-060 · 2026-09-25 22:49–22:51 · P1b · RUN · LIVE**
`python3 pmc_preprocessing/nonprose_removal_v1.py --selftest` (107 of 107), then `python3 pmc_preprocessing/nonprose_removal_v1.py --workers 8` (host incline, about 2 minutes;
console log `PP/nonprose_removal_v1_run.log`). Script sha256 `282bc1d24475`. Input: `LCS/masked_corpus_v2/` (47,619 files, 39,299 articles), raw texts, `PP/content_regions_v2.csv`.
Outputs: `LCS/clean_corpus_v1/` (47,619 files), `LCS/nonprose_removal_v1_summary.json`, `LCS/nonprose_examples_v1.jsonl`.
Checked afterwards: 0 files with a changed line count against the masked file, no missing file. Words 255,410,914 -> 231,282,656 (9.4% removed).
Removals by rule: T1 table rows 1,308,321; T2b captions 152,676; T2 label-only lines 5,296; T3 LaTeX 251,168; T4 dollar math 77; T5 math-symbol tokens 56,303, sub/superscripts and commands 12,053,
unspaced formulas 72,223; T6 statistics 395,487; T7 comparison words 27,518; T8 enumeration lines 32,154, equation-like lines 17,194, number lines 229; T9 symbols 195,160.
URLs and DOIs were kept (open decision, PIPELINE.md §6 item 21).

**RL-061 · 2026-09-26 · P1c · CODE-CHANGE · LIVE**
New `pmc_preprocessing/nonprose_extra_rules_v1.py` (sha256 `d34e1c6f9d81`), stage P1c, a complement to P1b (D11). Written after a survey of the cleaned corpus found
about 2,425 abbreviation-list lines, about 1,541 table-footnote-like lines and 246 "Alt text:" lines with no removal rule; most footnote lines sit directly after a table
block (839 of 1,171 "Note/Abbreviations" lines in 6,000 articles). Rules T10, T11, T12 are in the script's docstring. Self-test 18 of 18, including the cases that must stay
(an inline gloss "(C: hypercalcemia; R: renal failure)", "Category 1: mild; Category 2: moderate", the same footnote sentence away from a table).

**RL-062 · 2026-09-26 · P1c · RUN · LIVE**
Test first: 700 random articles into a scratch folder outside the RDS directory (97 abbreviation lists, 10 alt-text lines, 257 footnotes; the removed lines were read, one
mixed footnote paragraph was flagged and judged correct). Then `python3 pmc_preprocessing/nonprose_extra_rules_v1.py --workers 8` (host incline, 19:01 to 19:06, 4.5 minutes).
Input `LCS/clean_corpus_v1/` (47,619 files). Outputs `LCS/clean_corpus_v2/` (47,619 files), `LCS/nonprose_extra_v1_summary.json`, `LCS/nonprose_extra_examples_v1.jsonl`.
Removed: T10 5,655, T11 246, T12 17,327 lines. Checked afterwards: 0 files with a changed line count, no missing file, every changed line became empty (23,228 lines),
words 231,282,656 to 230,803,527 (0.21%). Lines still matching the survey patterns: abbreviation lists 2,425 to 670, table-footnote-like 1,541 to 529.

**RL-063 · 2026-09-26 · P2 · CODE-CHANGE · LIVE**
New `pmc_preprocessing/focal_terms.py` (sha256 `ae5962450379`; word list and guard rules; self-test 18 of 18) and `pmc_preprocessing/focal_extraction_v2.py` (sha256 `78e3e9e5599e`; sentence extraction), D12.
`focal_words.txt` regenerated from `focal_terms.py --write-flat-list`: 185 to 208 terms, sha256 `5a163624bf28` to `87abdc416191`; the old list is kept as `focal_words.before_v2_20260926.txt`.
This is a deviation from the list that P6 and G3 read. Built after a review of the original P2 script and list (findings in the local diagnostics log): no traceability, whole-text splitting that glued headings to sentences, blocks up to
8,996 words, silent skips, the wrong input text, and a list without bare BERT, GPT, Gemini, Llama and "language model". Test runs on 300 and 600 random articles in scratch folders outside the RDS directory (0 errors, 0 duplicate sentence
ids, 97 to 98% of sampled sentences found on their raw line by text, the rest edited by masking or cleaning).

**RL-064 · 2026-09-26 · P2 · RUN · LIVE**
`PYTHONPATH=<scratch numpy 1.26.4> python pmc_preprocessing/focal_extraction_v2.py --workers 8` (host incline, 19:08 to 19:22, 803 s; env `tensor_env` with numpy 1.26 from a scratch folder, item 17; console log `PP/focal_extraction_v2_run.log`).
Input `LCS/clean_corpus_v2/` (47,619 files, 39,299 articles). Outputs `LCS/focal_extractions_v2.jsonl` (34,662 articles, 268,532 blocks, 1,297,393 sentences of which 684,366 focal; 637 MB), `LCS/focal_status_v2.csv`, `LCS/focal_errors_v2.jsonl` (empty),
`LCS/focal_extraction_v2_summary.json`. Outcome: 34,662 ok, 4,637 without a focal sentence, 0 errors, 0 duplicate sentence ids. Blocks: median 83 words, 95% under 302, longest 2,009; 5.1% over 300 words; median 3 sentences, longest 98; 267,151 blocks in
main windows and 1,381 in extra windows. Hits inside headings skipped: 20,614; hits rejected by the guard rules: 10,050. Afterwards, on a 1% sample (360 articles): 5,810 of 5,899 sentences found on their raw line by text (98.5%), all 32 extra-window
sentences, and all 5,899 hashes verify. Most frequent terms: ChatGPT 177,079, LLMs 166,953, LLM 133,156, BERT 57,413, GPT-4 37,039, "language model" 35,795, Gemini 28,801, GPT 26,760.

**RL-065 · 2026-09-26 · P6 · CODE-CHANGE · LIVE (not yet run on the corpus)**
New `pmc_preprocessing/coref_resolution_v2.py` (sha256 `5a1e21746d2b`) and `pmc_preprocessing/submit_coref_v2.sh` (sha256 `77ef164cc5ee`, CSF array job of 100 shards); new folder
`pmc_preprocessing/logs_coref_v2/`. Rules and reasons in D13. Built from a review of P6 v1 and scratch experiments recorded in the local diagnostics log (D-027 to D-031): spaCy and LingMess
agree on 94 of 97 pronoun resolutions in 143 blocks; the apposition handling comes from the dependency parse and gives identical results with either model's clusters on 15 hard sentences.
Tests with scratch outputs outside the RDS directory: self-test 10 of 10 (including the owner's ChatGPT apposition example, a pronoun chain over four sentences, an antecedent found only in
the context, a partitive, two entities, a demonstrative, a noun phrase); 30 articles in 2 shards and merged: 0 errors, ids, hashes, raw lines and text identical to P2, every resolved sentence
equal to its original plus the listed replacements (no context text in the output), 175 of 243 pronouns replaced, 38 rejected (models disagree 16, no noun antecedent 11, number 10,
LingMess not clustered 1); 6 articles to test resume and the merge checks (missing shard refused, rerun without --resume refused, resume skipped finished articles, merge passed).
Context changed afterwards from two preceding paragraphs to two preceding sentences (owner decision); self-test rerun, not re-run on a sample. Environment check on a CSF compute
node (job 21401159, node1223): all models load and run with `PYTHONPATH=$HOME/np1_for_spacy` (item 17).

**RL-066 · 2026-09-27 · P6 · RUN (trial) · LIVE**
CSF trial of the array job: `sbatch --array=0-1 --export=ALL,NSHARDS=2,LIMIT=20,SAMPLE=1,OUTDIR=LCS/coref_v2_trial pmc_preprocessing/submit_coref_v2.sh` (job 21401371, node1235, 4 cores per task, CPU,
script sha256 `5a1e21746d2b`). Both tasks exited 0 (10 articles each, 180 s and 509 s). Merge: `python pmc_preprocessing/coref_resolution_v2.py --merge --nshards 2 --limit 20 --sample 1 --outdir LCS/coref_v2_trial`,
passed (20 articles, all present once, no errors). Outputs in `LCS/coref_v2_trial/` (3.9 MB; a test folder, not the run's output folder). 160 blocks, 730 sentences: 83 of 120 pronouns replaced
(6 with an antecedent in the context sentences), 26 rejected (models disagree 11, number 10, LingMess not clustered 3, no noun antecedent 2), 206 noun-phrase links, 5 demonstratives in clusters.
Verified against the P2 records: for all 730 sentences sid, hash, raw line, text, focal flag and terms are identical, hash_resolved verifies, and every text_resolved equals the original text plus the
listed replacements. Speed on CSF: 686 s for 20 articles (median 11 s, longest 214 s per article), about 34 s per article per 4-core task; the full run is therefore expected to take roughly 3 to 4 hours
per shard with 100 shards.

**RL-067 · 2026-09-27/28 · P6 · RUN · LIVE**
Full CSF array run: `sbatch pmc_preprocessing/submit_coref_v2.sh` (job 21401638, 100 tasks, 4 cores, 16 GB, 12 h, script sha256 `5a1e21746d2b`), started 2026-09-27 00:38, all 100 tasks exited by
2026-09-27 ~04:20. 99 of 100 exited 0; task 86 was OOM-killed (exit 137) partway through (125 of 346 articles done) on `PMC12211737`, whose largest block is 2,009 words (the largest in the corpus;
measured peak memory 17.5 GB on incline, of which 6.5 GB is the four loaded models). Resubmitted `sbatch --array=86 --mem=32G pmc_preprocessing/submit_coref_v2.sh` (job 21489427, 2026-09-28
13:57 to 15:56, 8,628 s), `--resume` skipped the 125 done articles and completed the remaining 221; exit 0.

Merge: `python pmc_preprocessing/coref_resolution_v2.py --merge --nshards 100 --outdir LCS/coref_v2` (2026-09-28), passed: 34,662 articles, all present once, no errors. Outputs in `LCS/coref_v2/`
(3.3 GB): `coref_resolved_v2.jsonl`, `coref_np_links_v2.jsonl` (340,271 rows), `coref_rejected_v2.jsonl` (48,906 rows), `coref_status_v2.jsonl`, `coref_errors_v2.jsonl` (empty),
`coref_v2_summary.json`. 268,532 blocks, 1,297,393 sentences; of 285,941 personal pronouns in blocks, 203,493 replaced (11,445 with an antecedent in the two context sentences), 48,906 rejected
(models disagree 20,182, number mismatch 18,002, no noun antecedent 7,694, LingMess did not cluster 3,028); 34,025 demonstratives left unresolved in clusters; 340,271 noun-phrase mentions linked
without changing the text.

Verified afterwards: a 1% random sample (355 articles, 13,685 sentences) checked against the P2 records — sid, hash, raw_line, text, focal flag and terms identical; hash_resolved verifies;
every text_resolved equals the original text plus the listed replacements (no context text in the output) — 0 problems found.

**RL-068 · 2026-09-28 · P7 · CODE-CHANGE + RUN · LIVE**
New `pmc_preprocessing/focal_citations_v2.py` (sha256 `49e9a3a64c5b`), stage P7 v2, D14. Built after a check that P1 v2's `doi` field is empty (malformed DOI pattern, item 27) and that only 12,644 citation tokens occur in
focal sentences. Tests before the run (scratch outputs outside the RDS directory, local diagnostics log D-032): self-test 21 of 21; audit of 15 random works with two or more DOIs (all one paper each);
three defects found and fixed (truncated DOIs merging unrelated papers, DOIs glued to PMIDs or to their own repeat, BERT split into two works by a same-year rule).
Run: `python3 pmc_preprocessing/focal_citations_v2.py` (host incline, 2026-09-28 19:22 to 19:23, 29 s; console log `PP/focal_citations_v2_run.log`). Inputs `LCS/coref_v2/coref_resolved_v2.jsonl`,
`LCS/citation_dictionary_v2.jsonl` (not modified), raw texts, `PP/content_regions_v2.csv`. Outputs `LCS/focal_sentences_v2.jsonl` (610 MB), `LCS/citation_works_v2.jsonl` (5.7 MB),
`LCS/focal_citations_v2_summary.json`. 34,662 articles; 702,948 of 1,297,393 sentences kept (18,582 only through a coreference replacement); 14,154 citation occurrences of 12,644 tokens; 10,350 works
(5,498 identified by DOI or PMCID, 2,637 by reference text only, 2,215 unresolved and given an id of their own), 1,008 cited in two or more articles; 510 title links joined 202 works; 23 truncated DOIs
not used for linking. Verified afterwards on all 702,948 sentences against P6: sid, hash, raw line, text and resolved text identical; hash_final verifies; text_final equals the resolved text with each
token replaced by its work's id; no per-article token left; every id exists in the works file; every kept sentence has a focal term. 0 problems found.
*[Superseded by RL-069: the figures in this entry (10,350 works, 1,008 cited in two or more articles, script `49e9a3a64c5b`) come from a run with a DOI-cleaning bug; its outputs are kept as `*.before_doi_fix_20260928` and must not be used.]*

**RL-069 · 2026-09-28 · P7 · CODE-CHANGE + RERUN · LIVE (supersedes RL-068)**
Validation of the RL-068 output (local diagnostics log D-033) found a bug in `focal_citations_v2.py`: the DOI cleaner cut a final ".NNNNNNN" from every DOI to remove PMIDs glued onto DOIs, but IEEE, ACM, Frontiers and
Taylor & Francis DOIs end that way themselves, so 963 of 12,644 tokens (670 works) had a proceedings- or issue-level DOI shared by unrelated papers and different papers were merged (for example six CHI papers in one
id). Fix: only a PMID glued to a bioRxiv/medRxiv DOI (10.1101/YYYY.MM.DD.NNNNNN) is cut. New script sha256 `e9fd4bf14862` (self-test 23 of 23, including ACM and IEEE DOIs); the version of RL-068 (`49e9a3a64c5b`)
is kept as `pmc_preprocessing/focal_citations_v2.before_doi_fix_20260928.py`. The three outputs and the console log of RL-068 were renamed with the suffix `.before_doi_fix_20260928` (no file deleted) and the script was rerun:
`python3 pmc_preprocessing/focal_citations_v2.py` (2026-09-28 19:40, 29 s). Outputs `LCS/focal_sentences_v2.jsonl`, `LCS/citation_works_v2.jsonl`, `LCS/focal_citations_v2_summary.json`. Same 702,948 sentences and 12,644 tokens as
before; 10,555 works (was 10,350: 5,696 identified by DOI or PMCID, 2,644 by reference text only, 2,215 unresolved), 964 cited in two or more articles (was 1,008, the difference being false merges), 563 title links
joining 226 works, 167 truncated DOIs not used for linking (was 23).
Checks repeated on the real output: all 702,948 sentences against P6 (ids, hashes, raw lines, text; text_final rebuilt from the resolved text; no per-article token left; every id in the works file; every kept
sentence has a focal term): 0 problems; output byte-identical to the scratch run on which the labelled samples were drawn; detector for "identifier shared by clearly different papers" (title-word Jaccard < 0.15
and different first author) with the old cleaner on the old output 43 works / 415 pairs, with the fixed cleaner on the new output 1 work / 3 pairs; structural checks (226 works joined by title across identifier groups,
21 least-similar works read, threshold sensitivity) and labelled samples as recorded in PIPELINE.md item 28.

**RL-070 · 2026-09-28 · G2 · CODE-CHANGE + TEST · LIVE**
New `phase5_graphbrain/scripts/graphbrain_parse_v2.py` (sha256 `e14d9ada997f`), `submit_g2_v2.sh` (`b4ef2b872a31`) and the CSF check `check_csf_g2.sh` (`0523eec595e8`), stage G2 v2, D15. New log folder `PG/scripts/logs_g2_v2/`; no existing file changed.
Tests on incline (tensor_env with `PYTHONPATH=$HOME/np1_for_spacy`; outputs in the session scratch folder, not in the RDS directory): graphbrain 0.7 with spaCy 3.4.4 / `en_core_web_trf` 3.4.0 loads; without `parser.atom2token = {}` every sentence fails inside graphbrain and comes back without an edge. 200 random focal sentences: 209 units (9 sentences split in two by graphbrain), all with an edge, every edge and lemma edge restored identically from its string, 0.08 s per sentence (4 threads), 3.3 GB peak. `check_csf_g2.sh` run directly on incline: ALL G2 CHECKS OK (150 sentences incl. the longest, 548 words, parsed as one unit; `REF000053` parses as `ref000053/Cp.s`). Script trial on the first 40 articles (770 sentences, 3 shards): all 770 sentences ok, 807 units, 0 error lines; a task killed mid-run with a torn last line resumed and gave output byte-identical to an uninterrupted run; the merge refused while a shard was unfinished and refused to overwrite its output. Full run on CSF: pending (to be submitted by the owner after `check_csf_g2.sh` passes on CSF).

**RL-071 · 2026-09-28 · G2 · CSF CHECK + CODE-CHANGE + TEST · LIVE**
CSF check `sbatch phase5_graphbrain/scripts/check_csf_g2.sh` (owner, job 21504977, node1221): ALL G2 CHECKS OK; 0.26 s per sentence, 3.3 GB peak, estimate about 1 h per task with 50 tasks.
Owner request: keep the graphbrain SQLite output that G3 reads. `graphbrain_parse_v2.py` (now sha256 `3eec8b0b256c`) builds per shard `PG/g2_v2/shards/db_provenance_NNN.sqlite` with `('source', PMCID, main_edge)` and the lemma edges; each source edge carries the attribute `occurrences` (sid, hash_final, unit, text, atom-to-word positions); built on the node's local disk in one transaction and copied, then its source-edge count is checked (also by --merge). The JSONL keeps the same content (and now atom2word). Recursion limit raised to 20,000, round-trip check protected, maximum edge depth recorded per shard, edges deeper than 100 levels noted. `submit_g2_v2.sh` comment updated (sha256 `c279b391f6cf`).
Checks of the May outputs (read-only): G2 (job 15772611) parsed 22,601 of 22,795 articles (all 456 in 49 shards; shard 48 262 of 456); all 826 lines of its error logs are SQLite `disk I/O error`s in shard 48 (195 articles). G3 (`db_curated_NN.sqlite`, 2026-05-30) holds only 359 articles in total (1 to 50 per shard). A scratch copy of `chunk_4h_hpc.py` (output path changed only) rerun on the finished `db_provenance_10.sqlite` crashed with a RecursionError inside `hg_raw.search(('source','*','*'))`, outside the per-sentence try block, and wrote 0 articles: the May source edges reach depth 383 (keys up to 15,070 characters) because whole blocks were parsed. G3 must raise the recursion limit and guard the loop before it is rerun (§3 G3 row).
Tests of the revised G2 (scratch folder): 40-article trial in 3 shards: 807 units, 806 source edges (one edge occurs twice in an article, both occurrences recorded), 0 errors; JSONL identical to the RL-070 trial; a task whose database was deleted rebuilt it on resubmission; merge refused while a database was missing. Unchanged G3 copy on the new shard-0 database: runs without error, 1,152 curated links in 8 of 14 articles (G3's focal filter decides the rest; to be reviewed at G3). 40 longest sentences of the corpus (197 to 548 words): maximum depth 93, 2 partial parses, no exception. Database size about 43 MB per 300 sentences, about 100 GB expected for the full run (7.9 TB free).

**RL-072 · 2026-09-28/29 · G2 · RUN · LIVE**
Full run of `graphbrain_parse_v2.py` (sha256 `3eec8b0b256c`) on the whole corpus, after the CSF check (RL-071, job 21504977, ALL G2 CHECKS OK) and the local trials (RL-070, RL-071).
CSF: `sbatch phase5_graphbrain/scripts/submit_g2_v2.sh`, job 21506341, array 0-49 (`multicore`, 4 CPUs, 8 GB, 6 h); all 50 tasks exited 0, running 2026-09-28 22:26 to 22:54 (about 25-35 min each, in parallel; 0.14-0.26 s per sentence on a CSF node). No task failed or needed a resubmission. Aggregated from the 50 `g2_done_NNN.json` files: 34,662 articles, 702,948 sentences, 730,292 parse units (701,237 ok, 1,711 partial, 0 no_edge, 0 exception), 725,513 database source edges, maximum edge depth 93 (May's whole-block parse reached 383, RL-071). 1,734 lines across the 50 error files (all partial-parse notes, not crashes). 50 `db_provenance_NNN.sqlite` databases, 118 GB total, in `PG/g2_v2/shards/`.
Merge (incline, tensor_env, `PYTHONPATH=$HOME/np1_for_spacy python phase5_graphbrain/scripts/graphbrain_parse_v2.py --merge --nshards 50`, 32m35s): checked all 50 shards done, every database's source-edge count matching its done file, every input article present exactly once, and every sentence id and hash matching `LCS/focal_sentences_v2.jsonl`. Output `PG/g2_v2/g2_parsed_v2.jsonl` (34,662 articles, 1.8 GB, sha256 `ad8a4bcc630c`), `PG/g2_v2/g2_v2_summary.json` (totals matching the shard aggregate exactly, including all 50 job ids). 0 problems found.

**RL-073 · 2026-09-29 · G2, G3 · DESIGN + TEST (prototype, no pipeline file changed) · LIVE**
G3 revision discussed with the owner and recorded as PIPELINE.md item 29 (agreed: recursion guard, new input and provenance, auxiliary verbs dropped only as `Mv`, hyphenated-word merge, removal of mathematical signs and table/list/equation remnants; open: focal-word filter, modal verbs, comparison with `toy_large/7.5postprocessing_4hbased_correct.py`). Checked on the G2 v2 output (read-only): main-verb be/have are typed `P`/`Pd` and auxiliaries `Mv`, so the May test `role.startswith(('P', 'Mv'))` deletes "is" from "An LLM is a type of AI"; of the modal verbs (type `Mm`) only "will" is dropped, through the stop list.
G2 sentence units (PIPELINE.md item 30): 22,091 of 702,948 sentences were split by graphbrain in G2 v2; 2,032 sentences (2,164 places) hold a citation number glued to a sentence-final period. Prototype `diagnostics/g2_prototype/sentence_units_v2.py` (local, not in the RDS directory; v1 kept as the record of a rejected first rule). Tests: two samples of 120 graphbrain cuts labelled by hand (72 and 68 real); the first rule (keep a cut only if `en_core_sci_sm` also finds it) kept 3/72 and 4/68 real boundaries and was rejected as circular; this also withdraws the "271 of 271 successful merges" reported in the session on 2026-09-29, which counted valid trees rather than correct segmentation. The punctuation rule, refined on sample 1 and frozen, scored on sample 2: real kept 58/68, false dropped 50/52, 12 errors (keep-all 52, `en_core_sci_sm` rule 64). Glued-citation detector: 59/60 sampled cuts correct, then section numbers ("A.3") excluded. Self-test 25/25. Against G2 v2 on 1,147 random, 300 split and 300 glued-citation sentences: 1,131/1,147 random sentences byte-identical, 207 kept and 171 dropped cuts in the split sample, all glued samples changed, 0 parse failures, 0 exceptions, 0 round-trip failures, all preset boundaries respected, maximum depth 20. Nothing was written to the RDS directory. Next step (G2 v3 script and CSF rerun) awaits the owner's go-ahead.

**RL-074 · 2026-09-29 · G2 · CODE (new script) + TEST · LIVE**
New `phase5_graphbrain/scripts/graphbrain_parse_v3.py` (sha256 `7a9ff453771e`), `submit_g2_v3.sh` (`09da9d8ea668`) and the CSF test `check_csf_g2v3.sh` (`24f91cd5b287`); new log folder `PG/scripts/logs_g2_v3/`. Scope as agreed with the owner (PIPELINE.md item 30, scope paragraph; G3 parts in item 29). Placeholder test: URL, WEB, LINK and REF-style tokens all parse as ordinary concept atoms (C/Cc/Cp); URL + 8 digits chosen. Hyphen test on 150 sentences: no parse failures; hyphenated verbs lose their object when not joined. URL test on 150 sentences with a URL or DOI: no failures either way; unjoined URLs become one escaped atom each. Self-test 54/54. Trial on incline (shards 0 and 1 of 50, 40 articles each, scratch folder): 1,266 sentences, 14 non-prose, 6 glued captions and 1 glued label removed, 4 glued citations, 3 URLs, 6 symbols, 886 hyphen joins, 0 errors, all ids, hashes and database counts verified, 0.08-0.09 s per sentence, 3.2 GB peak. The CSF test script was also run directly on incline (ALL G2 v3 CHECKS OK); its output folder `PG/g2_v3_csftest/job_manual/` was deleted afterwards. Next: `check_csf_g2v3.sh` on a CSF node (owner), then `--prepare` and the full run.

**RL-075 · 2026-09-29 · G2 · CODE-CHANGE + TEST · LIVE**
Owner decision: hyphenated words whose parts contain a focal term (any term of `PP/focal_words.txt`, single or multi-word) are not joined. `graphbrain_parse_v3.py` now sha256 `0e23963b5360` (also: each task computes the caption-body list itself; `--prepare` only writes it for inspection); `submit_g2_v3.sh` `a6ac2ec80db2`, `check_csf_g2v3.sh` `85838f5aa8e8` (preparation step removed). Self-test 57/57. Trial (shards 0 and 1, 40 articles each, scratch folder): 768 hyphenated words joined, 118 kept because of a focal part, 1,022 caption bodies found, verification OK, 0 errors.

**RL-076 · 2026-09-29 · G2 · CODE-CHANGE (new script) · LIVE**
Owner request: keep the shard-merge step as a separate script from the parser, for pipeline reproducibility (parsing needs graphbrain and spaCy; merging needs neither). Moved `merge()` out of `graphbrain_parse_v3.py` into a new, self-contained `merge_g2_v3.py` (sha256 `7cb4b1d7f1c9`) that re-derives every check from the raw input and the shard files (article/sentence counts, sid/hash_final match, unit id and hash verification, database source-edge count) rather than trusting the shards' own done files beyond a basic consistency check; `--verify` (used only by the CSF test) stays in `graphbrain_parse_v3.py`, now sha256 `a3d7f986d292` (the `--merge` option and its function were removed). Tests (scratch folder): a 4-article, 2-shard run (no `--limit`) merged cleanly (4 articles, 44 sentences, all checked), correctly refused to overwrite its own output on a second run, correctly refused a shard run with `--limit` (mismatched with the merge's own full-corpus expectation), correctly refused an unfinished shard (missing done file), and correctly refused a shard file with a tampered sentence id. One bug found and fixed before any of this: `max_depth` was summed into the total AND passed separately to the summary, a duplicate-keyword crash on the very first successful merge attempt. Self-test of `graphbrain_parse_v3.py` still 57/57 after removing `merge()`. Nothing in the RDS directory was touched other than the two script files and the scratch test folders (removed after). The full run (job 21557322, submitted after RL-075's CSF test passed) is unaffected by this change; it was still running when this edit was made.

**RL-077 · 2026-09-29 · G2 · RUN · LIVE**
Full run of `graphbrain_parse_v3.py` (sha256 `0e23963b5360`) on the whole corpus, after RL-075's CSF test passed.
CSF: `sbatch phase5_graphbrain/scripts/submit_g2_v3.sh`, array job 21557322 (0-49, `multicore`, 4 CPUs, 8 GB, 6 h). Only shard 49 finished under this array job itself (its own `g2_done_049.json` records job `21557322`); the other 49 shards each finished under a separate, individually-submitted job id instead (`21557693`-`21558717`, one id per shard, spread from 2026-09-29 shortly after submission to the evening — the full list is in `g2_v3_summary.json`'s `jobs` field). Cause not diagnosed here (most of the original array's tasks did not themselves produce the done file later found) — flagged for the owner rather than guessed at; every shard's own done file nonetheless matches this run's input and nshards with no `--limit`, so the merge's checks below are unaffected either way.
Merge: extracted into its own script per the owner's reproducibility request (RL-076); run directly on incline rather than through `sbatch` (the owner's own attempt failed with `sbatch: error: This does not look like a batch script` — `sbatch` needs a real script file, and the merge needs neither graphbrain nor spaCy, so it does not need CSF at all): `python3 phase5_graphbrain/scripts/merge_g2_v3.py --nshards 50` (incline, 2026-09-29 21:56 to 22:34, about 38 min). Checked all 50 shards done with matching input/nshards and no `--limit`, every database's source-edge count against its done file, every input article present exactly once with unchanged sid/hash_final, every unit's id and hash, and the url tables' agreement on shared tokens.
Output `PG/g2_v3/g2_parsed_v3.jsonl` (34,662 articles, 2.2 GB, matches `LCS/focal_sentences_v2.jsonl`'s article count exactly), `PG/g2_v3/g2_v3_summary.json`, `PG/g2_v3/url_table_v3.json` (1,674 distinct URL/DOI tokens).
Totals: 702,948 sentences (696,351 ok, 6,591 dropped as non-prose, 6 empty), 710,869 units (36 dropped), maximum edge depth 101, 2,164 glued citations removed, 2,947 URLs tokenised, 1,500 symbols normalised, 362,204 hyphenated words joined (62,652 kept apart for containing a focal term), 582 labels removed, 1,542 captions removed. 1 line across all 50 error files: `PMC12476623.r1.L92.S3.U1`, a single sentence that is a long comma-separated list of AI-related search terms, nested 101 levels deep — a genuine structural edge case, not a parsing defect. 0 problems found on verification.
G2 v3 (item 30) is now complete on the whole corpus; next is G3's revision (item 29).
*[Corrected by RL-081: all 50 shards ran in array job 21557322 (the 50 different ids are each task's own `SLURM_JOB_ID`, which the done files record), with no resubmission; the script of the run is sha256 `a3d7f986d292` (recorded in all 50 done files), not `0e23963b5360`, which is the version the CSF test job 21557049 ran.]*

**RL-078 · 2026-09-30 · G3 · CODE (new test script) + TEST · LIVE**
Comparison of `chunk_4h_hpc.py`, the toy `postprocessing_4h.py` and `7.5postprocessing_4hbased_correct.py` (PIPELINE.md item 29(j)); owner decision: G3 is built on 7.5.
New `phase5_graphbrain/scripts/g3_curation_test.py` (sha256 `2ba55f6100dc`) with the item-29 fixes (a, b, c, e, f, g, h) and provenance ids/hashes; scope in PIPELINE.md item 29, last paragraph. Checks before writing it (scratch, read-only on RDS): the two stop lists differ only in be (toy) / also (RDS); the RDS list holds "been", "am", "will"; in 3,000 articles of G2 v3, "no" is `Md` 995 times, "%" is an atom of its own, "e.g."/"i.e." are `M` and "vs." `Br`; chunk12 never reads `source_fringe`.
Tests (tensor_env with `PYTHONPATH=$HOME/np1_for_spacy`, outputs in the session scratch folder): self-test 34/34 (28 canonical-name cases, 6 synthetic units: main-verb "is" kept, auxiliaries dropped, negation, modal tag, "no"/%, stop-listed "been", multi-word focal term). Shard 0, 200 articles: 4,103 units, 0 errors, 0 provenance problems, 4,871 parents, 16,769 cousins, 5,755 focal mentions (118 surface forms -> 68 canonical atoms), 0.013 s per unit. Two changes after reading its report: the stop-list exemption narrowed to main-verb be/have/do (a wider exemption let `where/P`, `that/P`, `a/P` through), and type `Cm` kept (1,040 content atoms such as human, cancer, research were dropped). Rerun: self-test 34/34; the deepest unit of the corpus (depth 101, PMC12476623) 0 problems; shard 25, 300 articles: 5,605 units, 0 errors, 0 problems, database read back in chunk12's way. Found upstream: "LLM" (PLAIN, no guard) used for lipid-lowering medication in PMC8815195. Nothing written to the RDS data folders.

**RL-079 · 2026-09-30 · G3 · CODE-CHANGE + TEST · LIVE**
Owner decisions: ChatGPT-<version> merged into GPT-<version>; model sizes and snapshot dates dropped. `g3_curation_test.py` now sha256 `bf53c0404fb7`. Sizes and dates are removed from the surface form before separators are normalised (a first version on the normalised form turned "Llama-2-70B" into `llama`); ESM-1b, ESM-MSA-1b and ProtST-ESM-1b keep their "1b"; "Chat GPT-4.0" now merges; a token is extended beyond the matched name only by a one-digit-major version or a size, so "GPT-44", "GPT-418" (GPT-4/GPT-2 with a glued citation) read as `gpt`. Self-test 52/52. Shard 0, 700 articles: 14,225 units, 0 errors, 0 problems, 191 surface forms -> 91 canonical atoms, no two-digit version left.
Evidence for the owner (scratch): atom provenance — of 264,726 atom records, 10.7% have a source atom whose word occurs more than once in the unit, so the record lists every position of that word (graphbrain edges do not carry positions); 731 records merge several source atoms (all listed). Stop lists — the RDS and toy lists are NLTK's 198 English stop words minus 77 (negations, be/have/do and modal forms, more/most/few/same/both/each, above/below/against/under/through/until/before, we/our/ours/she) plus also/whilst; the RDS list holds "also", the toy list "be". On otherwise-kept atoms the list decides mainly and, such, also, other, as, when, only; frequent kept low-content atoms not in the list: our (778), well (444), however (391), two (342), three (294), first (282), on (220, a phrasal particle), therefore, additionally, respectively, furthermore.

**RL-080 · 2026-09-30 · G3 · CODE-CHANGE + TEST · LIVE**
Owner decision on modal verbs: an atom of the compound verb group (`dummy_sibling`, `dummy_cousin`), not a tag; verbs like "allows" stay independent predicates. `g3_curation_test.py` now sha256 `2a5e01342bf4`: `--modals keep` is the default; a modal is type `Mm` or a modal word the parser typed as another modifier ("can/M" 29, "ca/Mm" from "can't"); kept modal atoms count as part of the verb group when verb groups are joined upward or collected in the periphery. In G2 v3 (700 articles) modals are `Mm` (can 1,173, may 603, could 350, should 232) and allow/enable are `P`/`Pd`. Self-test 54/54 (new cases: "should be approached", "allows" as an independent predicate, a modal inside a `dummy_cousin`). Shard 0, 700 articles: 14,225 units, 0 errors, 0 problems; modal atoms: 1,510 in `dummy_sibling`, 1,542 in `dummy_cousin`, 349 in argument hyperedges, of which 341 also hold the verb of the embedded clause they belong to ("features of ChatGPT that a novice author can use"). Checked earlier in the session (scratch, same sample): with `keep`, distinct `dummy_sibling` hyperedges rise from 1,808 to 2,381, distinct parents from 16,043 to 16,057; focal-term replacement reached a non-focal occurrence of the same word in 3 of 19,971 mentions.

**RL-081 · 2026-09-30 · G2, G3 · DOC + CORRECTION · LIVE**
New stage documents `fullscale_pipeline/G2_PARSING.md` (G2 v3: rules, output format, provenance, run, checks, results, limitations, history) and `fullscale_pipeline/G3_POSTPROCESSING.md` (G3: target schema, choice of the 7.5 base, agreed decisions, canonical focal atoms, provenance, open questions, test script and results); PIPELINE.md links them and gains deviations D16 (G2 v3) and D17 (new G3), a stage-table row for the new G3 and an updated M1 contract. No code changed.
Checked from the files on disk while writing them (read-only):
- **CSF test of G2 v3, not recorded before:** job 21557049, `PG/scripts/logs_g2_v3/g2v3_check_21557049.out`, finished 2026-09-29 16:36: self-test, shards 0 and 1 limited to 40 articles each (617 and 649 sentences, 0 error lines, 0.38 and 0.15 s per sentence, 3.21 GB peak), `--verify`: ALL G2 v3 CHECKS OK; script `graphbrain_parse_v3.py` at that time sha256 `0e23963b5360` (edited to `a3d7f986d292` at 16:44, RL-076). Test output `PG/g2_v3_csftest/job_21557049/` is still on disk and can be deleted.
- **RL-077 corrected:** the logs `g2v3_21557322_0..49.out` show every task as "task i of job 21557322" and 50 × "exit 0" (start 16:53-17:29, end 17:20-17:59, about 0.1 s per sentence); the done files record `SLURM_JOB_ID`, SLURM's per-task id, so RL-077's "only shard 49 finished under the array job; the other 49 under separately submitted jobs" was a misreading. All 50 done files record script `a3d7f986d292` (saved 16:44, before the first task started at 16:53); RL-077 named `0e23963b5360`. The two versions differ only in the removed merge code.
- Breakdown of the merged G2 v3 output: non-prose sentences 6,591 = captions 3,865, DOI captions 1,398, caption bodies 694, reference lines 574, headings 60; dropped units 36 = debris 30, heading 3, reference line after prose 2, caption after prose 1; 2,032 sentences cut at a glued citation; units per sentence: 1 for 683,675 sentences, 2 for 11,325, 3 or more for 1,351; 708,631 database source edges; output 2.5 GB JSONL and 117 GB of shard files.
- G3 test rerun for the document (scratch): `g3_curation_test.py` `2a5e01342bf4`, shard 0 (all 694 articles), `--db`: 14,225 units, 0 errors, 0 problems, 16,983 parents, 56,989 cousins, 280 units with a focal term but no parent, database read back in chunk12's way.

**RL-082 · 2026-10-07/08 · G3 · TEST (read-only) + DOC · LIVE**
Evidence runs for the owner's decisions on G3_POSTPROCESSING.md §6 items 1–3 (passive voice, embedded clauses, lexical
modal verbs). Host incline, `tensor_env`; nothing written to the RDS data folders; no pipeline script changed.
- `g3_curation_test.py` (sha256 `2a5e01342bf4`, unchanged) on shard 0 with `--limit 60` and `--limit 300`
  (1,236 and 5,829 units, 0 problems), outputs in the session scratch folder. Used to re-verify the §6 item 2 example
  (the earlier quoted fragment was truncated; corrected in commit 857d8ba) and to count how lexical modal verbs come out
  today [LOG: this session's output].
- Lexical modal verbs (§6 item 3): first detectors (scratch scripts, shard 0, 300 articles; files lost from the session
  scratch folder before they were saved, figures as reported in §6 item 3) [INFERENCE from the session record], then
  the rule implemented in `fullscale_pipeline/g3_modal_check/modal_rules.py` (final sha256 `3f993e0ff164`; edited during
  the session as guards were added and narrowed). It reads `PG/g2_v3/shards/g2_parsed_NNN.jsonl` and recomputes every
  decision with each guard switched off. Runs: `pool` on shards 0; 20,30 (seed 7); 1–4 (all candidates); 40–42 (seed
  31); all 50 shards for force, empower, instruct, help in V-ing, allow/enable V-ing (seeds 11, 23) and whole-corpus
  sweeps for need, let and the gerund groups (`WORDS` / `SAMPLE_POOLS` filters); `hard` on the 40 constructed cases
  (`hard_cases.json`, parsed with graphbrain `create_parser(lang="en", lemmas=True)` with `PYTHONPATH=$HOME/np1_for_spacy`,
  as G2): 33/40 with the final rule. Outputs (contain corpus text, so local only):
  `fullscale_pipeline/diagnostics/g3_modal_check/` [LOG].
- Results, labels and accepted residual errors: G3_POSTPROCESSING.md §6 item 3. Decisions recorded there and in §6 items
  1–2 (commits d7d3f4d, 857d8ba and this one).

**RL-083 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Evidence for G3_POSTPROCESSING.md §6 item 4 (stop list). Host incline, `tensor_env`:
`python g3_curation_test.py --shard 0 --limit 700 --outdir fullscale_pipeline/diagnostics/g3_stoplist/shard0 --show 0`
(script sha256 `2a5e01342bf4`, unchanged): 694 articles, 14,225 units, 0 problems, 116,938 structures, 45,746 distinct
argument hyperedges. Counts per candidate class (structure occurrences, hyperedges made only of candidate words, distinct
hyperedges lost if the class were stop-listed) computed in a scratch pass over `g3_test_000.jsonl` [LOG]. Also found:
in the periphery "not" is left as a `cousin_he` of its own (355 in shard 0: "will not be known" →
`(dummy_cousin know will) (cousin_he not)`), while in parents negation joins the verb group [LOG]. Output local only
(`fullscale_pipeline/diagnostics/g3_stoplist/`); nothing written to the RDS data folders.
Follow-up tests the same day, on modified **copies** of the script in that folder (the RDS script is unchanged):
`g3_negfix.py` (negation counted as a verb-group member in `sweep`, as `extract` already does): self-test 54/54; shard 0:
parents unchanged, standalone negation cousins 360 → 17, negation in `dummy_cousin` 12 → 553 [LOG]. `g3_q4.py`
(`ONLY_MODE=keep`: "only" off the stop list; `vg`: also a verb-group member like negation): "only" alone as a hyperedge
111 (keep) vs 12 (vg); in verb groups 130 (vg) [LOG]. Scratch passes over shard 0 for "overall / finally / notably /
similarly" (60 labelled occurrences), "as well (as)" (217 occurrences by context) and single-adverb hyperedges (3,894;
50 labelled with the verb they would attach to) [LOG].
Second round (2026-10-08, same folder): `hard_g3.py` runs the current script, `g3_negfix.py` and `g3_q4.py`
(`ONLY_MODE=vg2`: "only" joins the verb group only when a predicate follows it, directly or after one adverb, and not
after "if") on 24 constructed sentences parsed with graphbrain as G2 (`hard_neg_only.json`): current script 5/10 negation
cases, negfix 9/10 (the 10th an expectation error, meaning kept), vg2 14/14 "only" cases [LOG]. Negation fix on shards
20 and 30 (`--limit 400`, 16,727 units) against the current script: parents unchanged, standalone negation cousins
411 → 26, no other change [LOG]. "only" guard on shard 0: 21 removals from verb groups, all restrictions on numbers or
nouns [LOG]. `adverb_check.py` on shards 20 and 30: 6,257 single-adverb hyperedges categorised (attach 3,000, connective
1,215, opener 755, stance opener 45, left 1,242) [LOG]. "as well (as)" contexts on G2 shards 20, 30, 40: 343 [LOG].
Third round (2026-10-08): `g3_q4full.py` = `g3_q4.py` plus the question-4 rules switched on by `Q4=1` (connectives incl.
although/thereby/though/since/whereas and "even though/if"; opener drop list; "as well (as)" with the degree guard; "not
only/just/merely/simply/solely" fused into one non-negating atom `not_only`; plain adverbs (type M) as verb-group members;
position rules applied only when every occurrence of an identical atom qualifies). Self-test 54/54; shards 0 and 20
(`--limit 400`, 16,526 units, 0 problems): single-modifier hyperedges 7,556 → 1,375, distinct verb groups about +40%,
`not_only` 139, 12 ambiguous positions [LOG]; samples read: 15 stance/time openers (14 correct; error: "Historically Black
Colleges"), 25 attached adverbs (22 correct; errors: subordinators since/though, then added to the connectives), 8 not_only
(8 correct) [LOG]. Hard cases `hard_q4.json` (25): 23 pass, A10 an over-specified expectation, A12 a parse with no
predicate in every version; a duplicate-atom leak of "only" (A25) found and fixed (all occurrences must qualify) [LOG].
Fourth round (2026-10-08): "but also" fusion added to `g3_q4full.py` (`also` → `but_also` when "but" stands at most three
tokens before it with only auxiliaries, modals, be/have/do forms or pronouns in between and no punctuation; when the parser
attaches "also" to the conjunction, `(also/M but/J) A B`, it is moved into the predicate of the conjunct after "but").
Self-test 54/54; hard cases `hard_but.json` 7/8 (B06: no predicate path in the parse of an inverted "Not only did…");
shards 0 and 20, 0 problems: not_only/but_also 238 (verb group 130, argument 101, alone 7), 32 sampled, about 29
attributed correctly [LOG]. Parents whose verb group holds 2+ verbs (upward climbing now also passes adverbs): shard 0
4.9% → 5.6% [LOG]. `hard_q4.json` unchanged at 22/25 (the three known non-defects) [LOG].

**RL-084 · 2026-10-08 · G3 · WORD LIST (new) · LIVE**
New G3 word list `PG/g3_word_lists/adverb_roles.tsv` (sha256 `486043050b18`, 499 words; copy of the tracked
`fullscale_pipeline/g3_word_lists/adverb_roles.tsv`, built by `build_adverb_roles.py`, sha256 `7aced43f9054`, from the
single adverbs the tested question-4 rule attaches in G2 v3 shards 0 and 20, RL-083). Columns: rank, word, attachments,
role, action, flag, example. Roles by the assistant from the owner's decisions of 2026-10-08 (G3_POSTPROCESSING.md §6
item 4, to be written): keep (attach to the verb group) degree, frequency, manner, focus, likelihood hedges; drop time,
stance/attitude, certainty boosters, other hedges, in-clause discourse words, subordinators; leave (no attachment, no drop)
nouns the parser typed as modifiers; particles deferred to §6 item 5. Share of attachments: keep 73%, drop 25%, leave 1%,
particles 0.5%; 24 rows flagged for the owner's review. Not yet read by any G3 script. Host incline. [LOG]

**RL-085 · 2026-10-08 · G3 · WORD LIST (revision) · LIVE**
`PG/g3_word_lists/adverb_roles.tsv` revised after the owner's review (commit 03d29d8, comments now in the `owner_note`
column): sha256 `f109f358b15b`, 513 words, built by `build_adverb_roles.py` (sha256 `f8f291e2a29d`). Owner's changes: drop often,
consistently, typically, even, mainly, closely, automatically; keep in-clause first and instead; similarly kept only before
"to"; above dropped at the end of a clause, else kept. Applied by analogy (assistant, flagged in the table): the other
high-frequency generalisers and scalar focusers dropped (frequently, commonly, always, usually, continually, continuously,
repeatedly, regularly, constantly, normally; specifically, primarily, particularly, especially, largely, mostly,
predominantly); rather kept like instead; below conditional like above; unexpectedly as stance; 14 negative or
low-frequency forms added and kept (counts from the text of G2 v3 shards 0-9). Share of attachments: keep 58%, drop 40%.
Host incline. [LOG]

**RL-086 · 2026-10-08 · G3 · WORD LIST (revision) · LIVE**
`PG/g3_word_lists/adverb_roles.tsv` revised after the owner's second review round: sha256 `f66d153f5efa`, 513 words, built by
`build_adverb_roles.py` (sha256 `4b6f4ae541e0`). Owner's decisions: keep yet, drop still, drop generally, drop actually, keep
periodically (unchanged, already kept), simply left to the assistant's judgement (not sure), otherwise left to the
assistant's judgement (not sure). Assistant's recommendation, applied: keep otherwise (120 of 127 occurrences in G2 v3
shards 0-9 carry a conditional/counterfactual meaning, e.g. "unless specified otherwise"; moved from discourse to a new
contrast role beside instead/rather) and keep simply (8 of 10 sampled occurrences are the exclusive/minimising sense, the
same class as merely/purely/solely, already kept; 1 booster sense accepted as a residual, as elsewhere in this table).
Host incline. [LOG]

**RL-087 · 2026-10-08 · G3 · DOC · LIVE**
G3_POSTPROCESSING.md §6 item 4 (stop list) written up as decided, consolidating RL-083 to RL-086 and the owner's two
review rounds on `g3_word_lists/adverb_roles.tsv`: "our" kept off the list; numbers unchanged; "only" a guarded
verb-group member; the negation fix; "not only"/"but also" fused into non-negating atoms (flagged for a later
drop decision); core connectives plus the subordinator extension dropped everywhere; the opener rule for
overall/finally/notably/similarly and a matching discourse/sequence opener list; the single-adverb role table;
"as well as"/"as well" with the degree-word guard. §1 schema row and §3 g2 row updated; §8 and the status line
mark items 1-4 decided. No code changed; `g3_curation_test.py` is unchanged on disk. Host incline. [LOG]

**RL-088 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Evidence for G3_POSTPROCESSING.md §6 item 5 (leftover phrasal particles). Host incline, `tensor_env`,
`PYTHONPATH=$HOME/np1_for_spacy`: `python g3_curation_test.py --shard 0 --limit 700 --outdir
fullscale_pipeline/diagnostics/g3_stoplist/q5 --show 0` (script sha256 `2a5e01342bf4`, unchanged): 694 articles,
14,225 units, 0 problems. Scratch pass over `g3_test_000.jsonl` [LOG]: standalone (unfused) `PHRASAL_PARTICLES`
atoms sitting alone in a `cousin_he`/`sibling_he`/`focal_he` — on 60, up 36, out 36, over 13, in 6, off 5, down 5
(161 total); distinct fused phrasal-verb lemmas (`stand_out`, `break_down`, `set_up`, `point_out`, `follow_up`,
`carry_out`, `feed_in`, `bake_in`, `go_on`, `speed_up`, `scale_up`, `pick_up`, `skip_over`, `come_out`, etc.) mostly
correct. 5 of ~35 distinct fused `_on`/`_in` lemmas are wrong attachments (`employ_on`, `embed_on`, `improve_in`,
`present_in`, `provide_on`), traced to the particle being far from its real verb in the text (1 case, a token-
adjacency guard would catch it) or to an upstream G2 parse-attachment error / garbled source sentence (4 cases, not
fixable by a G3-side guard). Output local only (`fullscale_pipeline/diagnostics/g3_stoplist/q5/`); nothing written
to the RDS data folders.
*[Corrected by RL-089: the five wrong fusions are all particles typed `Mt` or `C` and are removed by a type guard; on
four shards adjacency would catch 2 wrong fusions and lose 9 correct separable ones, so it was not adopted.]*

**RL-089 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Q5 follow-up after the owner's request to check the flip for false positives/negatives and to assess a token-adjacency
guard. Host incline, `tensor_env`. Copies in `fullscale_pipeline/diagnostics/g3_stoplist/q5/` (RDS script unchanged):
`g3_q5flip.py` (sha256 `4c543643ef94`; particles no longer exempt from the stop list; a particle survives only inside a fused verb) and
`g3_q5fix.py` (sha256 `e02344cdb57e`; flip + type guard: only particles typed `Ml` or plain `M` fuse, not `Mt`/`C` + chain fusion: an `Ml`
particle wrapping a predicate under a chain of one-argument modifiers, e.g. `(out/Ml (should/Mm (be/Mv carried/P)))`,
fuses with it). Both: self-test 54/54; shards 0, 20, 30, 40, `--limit 700` each (2,780 articles, 56,126 units), 0
problems [LOG]. Particle types from the G2 v3 shard files (`q5_types.py`) [LOG]. Results (orig -> fix): `Ml` 216 fused /
200 left over -> 400 fused / 0 left (16 unfused, parse errors, now dropped); `Mt` 16 fused (16/16 wrong: "based on",
"depending on" glued to a participle) / 1,096 left -> all dropped; plain `M` 9 fused (mostly right, kept) / 315 left
(quantity phrases: over N, up to N, N out of M) -> dropped. Fusions: 269 kept, 185 gained (40/40 sampled correct), 17
lost (17/17 wrong). Side effects: 13 cousins merged by de-duplication; 8 units where a fused verb-only argument now joins
the verb group below (existing join rule; about 5 wrong). Hard cases (`hard_q5.json`, 24 constructed sentences parsed as
in G2): fix recovers make_up, look_up, switch_off, turn_on, speed_up; loses feed_in where "in" is typed `C`. Token
distance verb->particle over the fix's 454 fusions: 1 for 394, 2-4 for 11 (9 correct separable: "made this information
up", "breaking DNA sequences down"), -1 for 3, unknown for 46 (single-token compounds such as follow_up). Outputs local
only; nothing written to the RDS data folders.

**RL-090 · 2026-10-08 · G3 · TEST (read-only) + DOC · LIVE**
Owner decisions on G3_POSTPROCESSING.md §6 item 5: fusion-conditional particle exemption, type guard (`Ml` or plain `M`
only) and chain fusion approved; no token-adjacency guard; `feed_in` loss and the 8-unit verb-group residual accepted
(unit ids listed in §6 item 5). Written up in §6 item 5; status line, §8 and §9 updated. Tracked:
`fullscale_pipeline/g3_phrasal_check/` (`g3_q5fix.patch` sha256 `d7c40968b4cb`, diff of
`diagnostics/g3_stoplist/q5/g3_q5fix.py` `e02344cdb57e` against `PG/scripts/g3_curation_test.py` `2a5e01342bf4`;
`hard_q5.json` `69873d864054`; `hard_q5.py` `b1428685f3e2`; `q5_types.py` `5b105b053aed`; `q5_compare.py`
`47dfbc208df2`). Read-only count, host incline, over `PG/g2_v3/shards/g2_parsed_000.jsonl`: atoms typed `C#` with
letters 733 (257 spelled-out numbers, mostly "one"; 476 alphanumeric labels such as "8A", "7e-6"), all dropped by the
`KEEP_TYPES` filter; `M#` with letters 1,524, kept. Recorded as a correction under §6 item 4 and flagged with the
number-comparison question for the owner after items 5–7. No pipeline script changed; nothing written to RDS. [LOG]

**RL-091 · 2026-10-08 · G3 / P2 · TEST (read-only) · LIVE**
Evidence for G3_POSTPROCESSING.md §6 item 6 ("LLM" and other focal-name homonyms). Host incline, `tensor_env`; scripts in
`fullscale_pipeline/diagnostics/g3_homonym/` (local; outputs contain corpus text): `llm_scan.py` (every "LLM(s)" in all
50 `PG/g2_v3/shards/g2_parsed_NNN.jsonl`, per article: forms, definitions, evidence), `llm_classify2.py` (a definition
counts only if its word initials spell L-L-M), `anchor_scan.py` (P2's `focal_terms.Matcher` over every article: anchor
and accepted hits per term), `name_scan.py` (ProGen, BioBridge, PaLM 2, ESM-2 with exact case). Results [LOG]: 34,662
articles; "LLM" in 15,215 (329,474 occurrences). Defined as language model 13,424 articles (306,332 occ.); undefined
but "language model" in the article 1,379 (40/40 sampled language model); undefined with other evidence 230 (30/30);
defined as something else 73 (66 homonyms by hand, 5 misspelt "large language model", 1 uncertain, 1 both senses);
undefined with no evidence 109 (hand-labelled: 66 homonym, 43 language model). Homonyms: 133 articles, 4,863
occurrences (1.5%); 128 of them have no other accepted focal term. Rule R1 (accept "LLM" only if the article has another
accepted focal term besides LLM/LLMs/transformer model(s), and does not define LLM as something else unless it also
defines it as a language model): removes 132 of 133 homonym articles (4,826 occ.), loses 115 language-model articles
(590 occ., 0.18%). Cue rules ("LLMs", "LLM-based", ...) recover about 100 occurrences but readmit 8-11 homonym
articles. Other names: "transformer model(s)" is the only focal term in 6,349 articles (29/30 sampled neural
transformers, mostly non-LLM; 1 electrical); homonyms found for ProGen (9 of 87 articles: company Progen), BioBridge (6
of 8), PaLM 2 (1 of 307: protein "Palm 2" domain), ESM-2 (1 of 454: climate model); the same evidence rule removes
7/9, 6/6, 1/1, 1/1 of them and loses 1, 0, 1, 6 model-sense articles. Nothing written to RDS; no script changed.

**RL-092 · 2026-10-08 · G3 / P2 / R1 · TEST (read-only) · LIVE**
Follow-up to RL-091 after the owner's first decisions on §6 item 6 (remove the 73 articles defining LLM otherwise, the 109
with no definition and no evidence, and the ProGen/BioBridge/PaLM 2/ESM-2 homonym articles; asked about "transformer
model"). Host incline. Read-only. (1) Why the transformer-only articles reached G2: R1's query
(`query_pmc_entrez.py`, sha256 `1d057b072f50`) includes `"Transformer model"[Text Word]`, `"Transformer models"[Text
Word]` and `"LLM"[Title/Abstract]`; P2 accepts "transformer model(s)" as a PLAIN focal term and only excludes it from
article evidence (`NOT_ANCHOR`), so its sentences pass to P7 and G2. (2) `transformer_fulltext.py`: full raw texts
(`LCS/pure_text_corpus/`) of the 6,349 articles whose only accepted focal term is "transformer model(s)": 4,710 have no
LLM-related word anywhere; 1,639 have one somewhere (754 "generative AI"/chatbot, 634 "language model", 355 BERT-family,
175 ChatGPT, 49 LLM; 290 also an electrical-transformer word); 25 sampled: 23 peripheral (generative-AI statements,
references, AI-use disclosures, passing mentions), 2 borderline (an mBERT/XLM-RoBERTa study; one sentence on future
multimodal LLMs). (3) Of the 73 articles defining LLM otherwise, 7 are about language models: 5 misspell the expansion
("Large Languge Models"), 1 uses both senses (PMC12647564), 1 uncertain (PMC10967767). (4) The 74 articles in the
LLM classes with no other accepted focal term are language-model uses; several write "large-language model(s)", which
P2's PLAIN list does not match (a P2 matching gap). (5) PMC12405693 ("LLM-MK2", a cell line) was kept by rule R1
only because a ProGen homonym counted as evidence; it is in the ProGen homonym set. Exclusion set sizes: 6,548 articles
(18.9% of 34,662) with all 73 and all 6,349; 6,541 keeping the 7; 4,902 (14.1%) keeping the 7 and the 1,639. [LOG]

**RL-093 · 2026-10-08 · G3 / P2 · TEST (read-only) · LIVE**
Owner decisions on §6 item 6 (second round): remove 67 articles defining LLM otherwise (the 66 homonyms plus the uncertain
PMC10967767); keep 6 (5 misspelt "large language model", PMC12647564 with both senses) and correct their spelling by
hand; remove the 109 undefined/no-evidence articles and the 17 name homonyms; remove the 6,349 transformer-only articles
unless they refer to LLM-related transformers such as BERT; exclusion by a separate short script, ideally part of
preprocessing. Host incline. `transformer_regions.py`: the 6,349 searched in P0's analysed regions
(`PP/content_regions_v2.csv`, raw text in `LCS/pure_text_corpus/`) for BERT-family, GPT-family, T5, LLaMA/Gemini/Claude/
Mistral/PaLM/Qwen/DeepSeek and "language model"/LLM: 6,094 none; 255 some. All 255 read and labelled by hand
(`transformer_255_labels.json`, one context per article): 76 use or compare such a model (text models: DistilBERT,
ClinicalBERT, XLM-RoBERTa, BERTopic, SBERT; and BERT/GPT-style models of other data: scGPT, scBERT, ProtBERT, HuBERT,
SleepGPT, TimeGPT, BERT4Rec), 122 mention one in passing (examples in an introduction, "similar to BERT", a related-work
list), 31 only vision-language models (CLIP, BLIP, LLaVA), 26 false hits or peripheral (Gemini as a scanner, virus,
camera or serum supplier; a stress-tensor symbol mT5; ASR n-gram language models; AI-use statements; a reviewer
comment). Misspellings in the 5 kept articles: 6 occurrences in 6 G2 units ("Large Languge Models", "Large Langue
Model", "large langaue model's", "Large learning models (LLMs)" x3). Nothing written to RDS; no script changed. [LOG]

**RL-094 · 2026-10-08 · G3 / P2 · CODE (new) + OUTPUT + DOC · LIVE**
Owner decisions on G3_POSTPROCESSING.md §6 item 6 (third round): also exclude the 122 passing-mention and 31
vision-language-only transformer articles; correct the 3 "large learning models" misnomers; implement and document.
Host incline, `tensor_env`. New tracked folder `fullscale_pipeline/g3_scope_exclusions/`: `decisions/` (hand-checked
lists: `llm_defined_otherwise.csv` 6589528cfbfb, 67 exclude / 6 keep; `llm_no_definition_no_evidence.csv` 54539bf05cdb,
109; `name_homonyms.csv` c47f861aad32, 17; `transformer_only.csv` 823a90e9142c, 6,273 exclude / 76 keep), `evidence/`
(the scans of RL-091 to RL-093: `llm_scan.py` 5859451cb840, `llm_classify2.py` 57eb6cb4f935, `anchor_scan.py`
3e10ca288ac9, `name_scan.py` 2a9ef07da2a1, `transformer_fulltext.py` e604967ebcc3, `transformer_regions.py`
c882a11f5a54; their outputs hold corpus text and stay in `diagnostics/g3_homonym/`). `python build_scope_exclusions.py`
(sha256 `3a5de5167371`): checks every listed article is in G2 v3 and every correction matches its unit once; wrote
`scope_exclusions.csv` (`5b71d844d9af`, 6,466 articles: llm_defined_otherwise 67, llm_no_definition_no_evidence 109,
name_homonym 17, transformer_only_not_llm 6,273) and `spelling_corrections.csv` (`d0a70f6c1a20`, 6 units). A first
version corrected only the unit text; `test_corrections.py` (`dd18ca3aca3e`, runs `g3_curation_test.py`
`2a5e01342bf4` unchanged) found the misspelt word left as an atom (`languge/C/en`) in 5 of 6 units, because G3 maps
tokens through `atom2word`; the hook now corrects the same token in `atom2word` too: 6 of 6 units give one
`llm/C/focal` atom and no stray atom. Copied to RDS for CSF: `PG/g3_scope_exclusions/` (`scope_exclusions.csv`,
`spelling_corrections.csv`, `build_scope_exclusions.py`; sha256 identical to the tracked files; new folder, nothing
overwritten). Documented in G3_POSTPROCESSING.md §6 item 6 (status line, §8, §9 updated), with dated notes in
G2_PARSING.md and PIPELINE.md item 24. No pipeline script changed; P2 and G2 not rerun. [LOG]

**RL-095 · 2026-10-08 · P2 word list / G3 · CODE-CHANGE + TEST · LIVE**
Owner: add hyphenated "large-language model(s)" to the word list if needed. Checked first (`hyphen_scan.py`, sha256
`a0320bbc44ed`, over all G2 v3 units of the kept corpus): 87 mentions in 85 units of 76 articles, none matched by
P2's matcher (`large-language-model` 37, `large‐language models` 21, ...); 12 of the articles would gain article
evidence. Edited `PP/focal_terms.py` (sha256 `ae5962450379` -> `892f98bb986e`; backup
`PP/focal_terms.before_hyphen_20261008.py`, `ae5962450379`): `EXTRA_PLAIN` gains `large[-‐‑]language[-‐‑ ]models?`;
new self-test case; `--selftest` 19 of 19. Rerun: 87 of 87 matched; `g3_curation_test.py` `canonical()` maps every
variant to `llm`. `focal_words.txt` not regenerated (the pattern is a regex, not a surface form; G3 uses the matcher).
P2, P6, P7 not rerun: the change acts in G3 only. Among the 6,466 excluded articles only PMC13486626 (class "no
definition, no evidence") contains the form and so now has evidence; left excluded pending the owner. Host incline. [LOG]

**RL-096 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Evidence for G3_POSTPROCESSING.md §6 item 7 (focal terms with no governing verb). Host incline, `tensor_env`. Scratch
passes over the RL-089 outputs of `g3_curation_test.py` (`2a5e01342bf4`, shards 0, 20, 30, 40, 700 articles each), with
the 6,466 articles of `g3_scope_exclusions/scope_exclusions.csv` left out, and over the matching G2 v3 edges [LOG]:
54,620 units, 53,735 with a focal term, 908 (1.7%) with no parent and no cousin. By G2 edge: no predicate anywhere 411
(abbreviation glosses 76, short labels/heading-like 82, captions/footnotes 36, "X: ..." list items 34, reference lines
21, other verbless 162); predicate present but the top edge a conjunction/colon and the focal term in a verbless
conjunct 341; predicate present, focal term in a modifier outside it 156. A fallback (nearest ancestor with a clause
child; that clause's verb), 40 sampled units with a predicate, hand-labelled: verb found 38, correct 26, wrong 10
(3 speaker labels "ChatGPT response:", 2 junk predicates "’"/"–", wrong clause), 2 unclear. Outputs local only
(`diagnostics/g3_stoplist/q5/q7_*.json`); nothing written to RDS; no script changed.

**RL-097 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Owner on §6 item 7: PMC13486626 stays excluded; the 411 verbless units (group A) are dropped (as now: no structure);
test the group-B fallback with its guards. Copy `fullscale_pipeline/diagnostics/g3_q7/g3_q7.py` (final sha256 `b863c03286be`; the
RDS script is unchanged): when no predicate lies above a focal term, the nearest ancestor holding a clause beside the
focal branch gives the verb group (`Q7=1`); guards by environment: `Q7_JUNK` (reject a clause whose predicate atoms
have no letters), `Q7_LABEL` (verbless focal branch before a ":" edge), `Q7_LABEL2` (focal words in a prefix of <= 5
words before the first ":"), `Q7_LABEL3` (narrow: such a prefix with a response word, or a quotation after ":").
Self-test 54/54 each time. Shards 0, 20, 30, 40, `--limit 700`, 0 problems; baseline `Q7=0` with the current
`focal_terms.py` (so the RL-095 word-list change is not counted) [LOG]. Results, excluded articles left out: no guards
+648 parents in 622 units, 356 of 908 empty focal units recovered, no baseline parent lost; colon guards +614; colon and
prefix guards +601 (removed 47 parents: 17 correctly, 30 wrongly, mostly "Model: description" definition lists such as
"GPT-4o (URL): Introduced by OpenAI..."); narrow guard + junk guard +640 parents in 614 units, 348 recovered, removed 8
parents, 8/8 correctly ("ChatGPT response: '...'"); the junk guard fired 4 times and changed no parent. Hand labels: 50
random added parents (colon and prefix guards) 38 correct, 11 wrong (verbs invented by the parser, wrong clause), 1
unclear; the 39 parents the narrow guard keeps back are 30 correct, 9 wrong. Constructed cases (`hard_q7.json`, 24,
parsed as in G2, `hard_q7.py`): original 21, no guards 21, colon guards 21, prefix 22, narrow 22 of 24 (the 2 failures
fail in every version: "Prompt to ChatGPT:" parsed with "prompt" as verb; a "’" junk predicate with no other clause).
Outputs local only; nothing written to RDS. Host incline.

**RL-098 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Owner on §6 item 7: drop label-colon units ("BERT encoder: ...") where the fallback would apply, rather than recover
them; delete text reproducing LLM output, so that it is not conflated with researchers' text about LLMs. Host incline,
`tensor_env`, all 50 G2 v3 shards, kept corpus (689,197 units). `response_scan.py` (sha256 `a182e5950bef`): units whose
<= 6-word prefix before ":" holds a focal term: with a response word 147 (86 articles; also researcher headings such as
"LLM invocation and output handling:"), with a quotation after ":" 153 (86; also researchers' prompts), other labels
3,252 (1,743; definitions, headings, a few transcript turns). `llm_output_units.py` (`0c8b9e6a92ab`): a unit is LLM
output if its prefix holds a model name plus only a response word and filler, or only the model name with a quotation
after ":"; prompt labels (prompt, asked, instructed, query, input, question) are kept; a curly double quotation left
open continues into the next unit only if it is the next unit of the same sentence or the next sentence (G2 holds only
focal sentences, so non-adjacent units were wrongly joined in two earlier versions: 458, then 224 false
continuations). Result: 155 label units + 7 continuations = 162 units in 55 articles; 30 sampled labels all model
output; known misses: outputs introduced by "asked"/"questions" ("When asked why ..., Gemini says: '...'"). On shards 0,
20, 30, 40 with the fallback and the colon/prefix guards (`guard2`, RL-097): +601 fallback parents, 327 empty units
recovered, 572 focal units without parent; 24 LLM-output units dropped (15 baseline parents, 19 cousins). Outputs
local only (`diagnostics/g3_q7/`); nothing written to RDS. [LOG]

**RL-099 · 2026-10-08 · G3 · TEST (read-only) · LIVE**
Re-examined RL-097's 50-case fallback sample against the actual G2 parse tree (not just the sentence text), after the
owner asked for misattribution detail. Host incline. Of 50, 36 correct (72%), 14 wrong (28%, revised down from the
earlier 38/50 eyeball read). Five causes identified, each with a traced example: (1) wrong-conjunct choice — the
fallback returns the first predicate sibling in left-to-right order, not the one nearest the focal term, when an
"and"/"but" ancestor has more than one ("Web_interface access was chosen... but... parents... chose a commercial
LLM" attaches LLM to the wrong, same-lemma "choose"; "featured... and was developed based on GPT-4's..." attaches
GPT-4 to "feature" not "develop"); (2) verb-lemma collision, a special case of (1) where two separate clauses share
one verb root and the dummy_sibling groups them by lemma; (3) a present participle used adjectivally but typed `Mv`
by the parser ("existing embeddings", "as evidenced in") is accepted by `is_pred()` as a real predicate; (4) the
sibling check looks only at the immediate head of each candidate (`has_pred(c[0])`), so a true predicate one level
down under a bare adverb ("llms (often (generate ...))") is missed and the fallback climbs further, often onto one
of the (3)-type false predicates; (5) upstream G2 attachment ambiguity independent of the fallback (a passive agent
or an em-dash clause attached to the wrong head). A sixth, softer pattern: "kitchen-sink" parents whose `focal_he`
absorbs many unrelated words from a loosely-related clause, correlated with wrongness (mean 5.4 words in the 14
wrong vs 2.9 in the 36 correct); a `focal_he` >= 8-word cap would catch 4 of 14 wrong cases with 0 false positives on
this sample, tested but not adopted pending the owner. Separately verified the LLM-output continuation rule (RL-098):
tightened to require true text adjacency (same sentence, i.e. the unit split at a clause boundary, or the next
sentence by raw line), which rejects one real multi-turn dialogue continuation 5 lines later in the same article
(G2 keeps only focal sentences, so "next focal sentence" skips non-focal ones in between and is not the same as
"next sentence") in favour of never joining two unrelated sentences; 7 of the 162 LLM-output units are continuations
under the strict rule. Outputs local only; nothing written to RDS. [LOG]

**RL-100 · 2026-10-08 · G3 · CODE (new) + OUTPUT + DOC · LIVE**
Owner's final decision on §6 item 7: drop the fallback entirely (persistent ~28% error rate on recovered parents,
RL-099) and leave both groups (verbless units; predicate-elsewhere units) without a parent, as today; keep the
LLM-output unit deletion. Host incline, `tensor_env`. No change to `g3_curation_test.py` or any pipeline script for
this item: the fallback was never adopted, so there is nothing to revert. New tracked folder
`fullscale_pipeline/g3_llm_output/`: `build_llm_output_units.py` (sha256 `cbceaf621848`; cleaned, deterministic
version of `diagnostics/g3_q7/llm_output_units.py`, checked it loads `g3_scope_exclusions/scope_exclusions.csv` and
excludes those articles) run over all 50 G2 v3 shards: 162 units, 55 articles (155 label, 7 continuation), matching
the diagnostic run exactly; wrote `llm_output_units.csv` (`b71d5717e250`). Copied to RDS for CSF:
`PG/g3_llm_output/` (same two files, identical sha256). Documented in G3_POSTPROCESSING.md §6 item 7 (all 7 items
now decided); status line, §8 and §9 updated. [LOG]

**RL-101 · 2026-10-09 · G3 · TEST (read-only) · LIVE**
Owner: commit the synonym-merging decision (done, 2e650bc); identify where in the rule sequence to drop the fused
`not_only` / `but_also` atoms (§6 item 4 flag), accuracy first, speed second. Host incline, `tensor_env`. Copy
`diagnostics/g3_notonly/g3_q4drop.py` (sha256 `3f3eb2a404b5`; from `diagnostics/g3_stoplist/g3_q4full.py`, RDS script unchanged),
switch `NOTONLY_DROP`: 0 keep, 1 drop both atoms in `Ctx.curate()` (option C), `paired` drop `but_also` always and
`not_only` only when "but", "also" or "as well" follows it in the unit. Option D (keep, then strip the atoms from the
finished structures and remove emptied hyperedges) computed from the keep output as the reference for pure removal.
Text level (A) not possible without re-running G2; edge level (B) not built: it would rebuild modifier edges for no
speed gain, since `curate()` decisions are cached per atom. Self-test 54/54 in all three settings. Shards 0, 20, 30,
40, `--limit 700` (56,126 units), 0 problems; run times within noise (31-36 s per shard in every setting) [LOG]. C
equals D in all 359 units with a fused atom and changes no other unit; no parent invalidated (`compare_cd.py`). Hard
cases of question 4 (57, `hard_cd.py`): C equals D in 57/57; no "not" left as negation. Pairing (`pairing.py`): 297
fused not-only occurrences, 273 paired in their unit, 24 unpaired, 0 paired only across units of the sentence; in most
unpaired cases dropping reverses or distorts the claim ("risks are not merely theoretical", "not solely relying on
ChatGPT's responses", "not simply due to ...", "an adjunct, not simply a replacement"). `paired` setting: equals keep
minus exactly the intended atoms in all 56,126 units (`but_also` removed in 291 units, `not_only` kept in the 27
unpaired units); hard cases as intended. Pre-existing limitation, unchanged: 3 of 319 units with a not-only
construction are not fused because the unit has another identical "not" atom (all positions must qualify). Outputs
local only; nothing written to RDS. [LOG]

**RL-102 · 2026-10-09 · G3 · TEST (read-only) · LIVE**
Owner questions dropping "not only"/"but also" ("help clinicians but also mislead patients": "but" is contrastive) and
asks whether the cases that read as "and" can be told apart deterministically. Scratch pass over the RL-101 keep
outputs (shards 0, 20, 30, 40) [LOG]: "but (...) also" 313 occurrences, 248 after a "not only/just/merely/simply/
solely", 65 bare. Hand labels: 20 sampled "not only X but also Y" all additive, whatever the valence (both positive,
"improved learning efficiency... but have also expanded applicability"; both negative, "not only misleading, but also
deceptive"); 30 sampled bare "X but also Y" 26 contrastive (a positive and a negative property, "can greatly improve
academic work but also brings up ethical issues", "highest AUC but also cost the longest training time"), 4 additive.
The valence of a conjunct ("reduced costs" good, "reduced accuracy" bad) is not needed to tell the two apart, and could
not be read deterministically anyway. Nothing written to RDS; no script changed.

**RL-103 · 2026-10-09 · G3 · TEST (read-only) · LIVE**
Owner on the "not only"/"but also" question: paired "not only X but also Y" reads as "and" and may be dropped, but a
bare contrastive "X but also Y" (no "not only") does not and must keep `but_also`; checked whether the pairing rule
holds on hard cases where the two halves are far apart in complex clauses, before adopting it. Host incline,
`tensor_env`. Same copy as RL-101/102, `diagnostics/g3_notonly/g3_q4drop.py` (sha256 `980b89fd4682`, fixed during this round,
see below): `NOTONLY_DROP=paired` drops `but_also` always and `not_only` only when paired.
`q4_paired()` found a partner anywhere later in the unit, with no distance limit, which is correct for distance (true
pairs up to 25 words apart, heavily embedded, are all still found) but open to a later, unrelated "but"/"also" in a
different independent clause of the same unit. 10 constructed adversarial cases (`hard_pairing.json`) built to
trigger exactly that: 5 of 5 wrongly paired on the first version. Checked against real data (300 fused `not_only`
occurrences, shards 0/20/30/40): only 1 of 273 "paired" cases is a genuine error, and it is exactly this kind
("does not simply vanish...; Its F1 increment is null... but significantly positive again...", a semicolon-separated,
unrelated "but"); every other sampled case (29 "but" not immediately followed by "also"/an auxiliary, 23 relying on
"but" alone with no "also" in the unit) read by hand is a genuine additive pair, including a 21-word gap with no
"also" at all ("Not only will future versions of ChatGPT supersede GPT-4, but the current GPT-4 sits behind a
paywall."). Fix: `q4_paired` now works on `ctx.text` directly (punctuation has no token position of its own, unlike
words, so the position-based version never saw the ';' it was built to detect) and stops the search for a partner
at the next ';'. Self-test 54/54. Re-run on the real one error: fixed. Only 2 of 56,126 test-shard units change
between the old and fixed version (the one real error, and one real true pair that also happens to have a ';',
which the fix now keeps rather than drops — safe, conservative). 10 constructed cases re-checked: 10/14 pass (7 true
pairs across embedded clauses, the real fixed error, 2 correctly-kept unpaired cases); 3 of 5 adversarial cases still
wrongly paired — a comma-spliced independent clause with a new subject, no ';' and no "also" anywhere ("ChatGPT is
not only widely used..., but hospital administrators, who also track budget constraints, raised separate... concerns
entirely unrelated to ChatGPT."). This residual pattern has 0 confirmed occurrences in the ~300 real cases sampled.
Outputs local only; nothing written to RDS. [LOG]

**RL-104 · 2026-10-09 · G3 · AUDIT + CODE-CHANGE (test copy) + TEST · LIVE**
Owner: audit the RL-103 tests and results (made with Sonnet 5) and, if valid and reliably good, vote on option 2 with
the fix. Host incline, `tensor_env`. Findings on RL-103 (copy kept as `diagnostics/g3_notonly/g3_q4drop_rl103.py`,
sha256 `980b89fd4682`): (1) it did not implement option 2 -- in `paired` mode `but_also` was dropped always, so the bare
contrastive "X but also Y" the owner asked to keep was deleted, and no test checked that half of the rule; (2) the
text-based `q4_paired` located "not" with `\bn't\b`, which never matches inside "doesn't"/"isn't", so contraction
pairs never paired; (3) it located the n-th "not" by counting tokens while the regex cannot see the "not" of
"cannot" (tokenized "can" + "not"), so a "cannot" earlier in the unit shifted the count; (2) and (3) fail in the safe
direction and are rare (whole corpus: 3 contraction pairs, 3 "cannot" cases); (4) "273/273, 100%" overstated: 52 of
273 paired cases were read, 240 were classed safe by a regex. The hard-case harness and the semicolon diagnosis were
otherwise sound. Fixed in `diagnostics/g3_notonly/g3_q4drop.py` (sha256 `02b35e6278f8`): `Ctx.spans` from the script's own
`token_spans()`; `q4_paired` finds a partner after the not-only word, before the next ';'; new `q4_also_paired`
drops `but_also` only when a not-only stands before its "but", after the last ';' (option 2). Self-test 54/54 in all
settings. Hard cases `hard_option2.json` (23: the RL-103 set, contractions, "cannot", bare contrastive, mixed;
`hard_option2.py`): fixed 19/23, RL-103 11/23; failures: the 3 constructed comma-spliced new-subject clauses (also in
RL-103) and one constructed unit with two "but ... also" (identical "also" atoms are decided together). Shards 0, 20,
30, 40 (56,126 units), 0 problems: structure equals keep apart from the two atoms in every unit; `not_only` 271
dropped, 29 kept (same decisions as RL-103 in these shards); `but_also` 236 dropped, 55 kept. Hand-read: 30 of 30
sampled dropped `but_also` are not-only partners; of the 55 kept, about 43 contrastive, about 12 additive (marker kept,
no meaning lost). Corpus has no observed unit with two "but ... also" after a not-only. Outputs local only; nothing
written to RDS. [LOG]

**RL-105 · 2026-10-09 · G3 · CODE-CHANGE (test copy) + DOC · LIVE**
Owner: adopt option 2 and document the not-only/but-also mechanisms and guards. Host incline, `tensor_env`.
`diagnostics/g3_notonly/g3_q4drop.py` (sha256 `c6d3edf8682a`): option 2 is now the default (`NOTONLY_DROP` unset =
`paired`; `0` and `1` remain for tests). Self-test 54/54; shard 0 (`--limit 700`, 14,225 units, 0 problems)
identical to the explicit `paired` run of RL-104. New tracked folder `fullscale_pipeline/g3_notonly/`:
`g3_q4_option2.patch` (`99ec4a8c84fa`, the whole question-4 rule set with option 2 as a diff against
`PG/scripts/g3_curation_test.py` `2a5e01342bf4`; supersedes `diagnostics/g3_stoplist/g3_q4full.py` as the reference
for porting), `hard_option2.json` (`66b11a9a5144`) and `hard_option2.py` (`b000aae90c5b`, re-run from the tracked
folder: 19/23), `compare_cd.py` (`fa7300335dc2`). G3_POSTPROCESSING.md §6 item 4: the not-only/but-also bullet
rewritten as decided (fusion, attribution, identical-atom guard, option-2 drop with the ';' boundary and token-span
alignment, why `curate()`, evidence, history, accepted limits); §8 item 1 and 1a and §9 updated. Nothing written to
RDS; the RDS script is unchanged. [LOG]

<!-- Append new entries below. Format: **RL-nnn · date/time · stage · TYPE · LIVE** then command,
host, job ID, script sha256, inputs, outputs, outcome, deviation reference. -->

**RL-106 · 2026-10-09 · G3 · AUDIT (read-only) · LIVE**
Owner's four points (traceability and identity, junk atoms, stop list vs adverb table, duplicates) checked on the
existing shard-0 output of `diagnostics/g3_notonly/g3_q4drop.py` (`c6d3edf8682a`, `vdef_0/`, 694 articles, 14,225
units). Host incline32. `python3 diagnostics/g3_audit/g3_audit.py vdef_0/g3_test_000.jsonl PG/g2_v3/shards/g2_parsed_000.jsonl`
(sha256 `55ca4ef2aec3`), plus inline follow-up counts (duplicate categories, P6 reflexive replacements over all 50 G2
shards; units listed in `diagnostics/g3_audit/emph_units.json`). Findings: 0 traceability problems; content identity
parent 95% / child 50% / cousin 44% distinct; a token in two children of one parent in 647 parents (3.8%), all one
pattern, a focal term inside an "X-based/-generated/-assisted ..." modifier that is both clause head and focal
argument; tokens in two cousins of one unit 725, of which 2 within one parent's cousin set (the rest are different
parents' views); emphatic reflexives replaced by their antecedent in P6 ("the model the model") in 1,675 P6 sentences,
887 G2 units (17 in shard 0: focal mention counted twice in 5, word in two children in 2); junk atom occurrences:
letters+digits 2,103 (mostly legitimate: f1, model sizes 8b/13b/70b, o1, r1), inner symbols 1,157 (escaped ".", "(",
")", "&", "@", U+2010 hyphen, glued citation digits), layout words 1,035 (table, fig, figure, supplementary,
appendix), single letters 534, REF citation tokens 341, URL tokens 29; 1,112 structures made only of such atoms;
38 units repeated within an article (abbreviation glossaries, table notes). Stop list vs adverb table: one shared
word ("only", handled by its own rule); 12 table rows still say "open question 5". Nothing written to RDS or the
scripts. [LOG]

**RL-107 · 2026-10-09 · G3 · SCRATCH TEST (copy) · LIVE**
Owner's question on "X-based" focal phrases (4a after RL-106). Host incline32, `tensor_env`. Copy
`diagnostics/g3_audit/g3_xbased.py` (sha256 `0f0c5bcc0a22`) = `g3_notonly/g3_q4drop.py` plus `XBASED` (default 1):
an edge counts as a clause only if graphbrain types it as a relation (`R`); a noun phrase holding a participle
("LLM-based chatbots", typed `Mv`) is not a clause and does not split cousins; edges that cannot be typed after focal
replacement (`(llm/Cp/focal based/Mv)`) count as non-clauses (first run without this guard: 725 unit errors, discarded).
Self-test 54/54. `Q4=1 ONLY_MODE=vg2 XBASED=0|1 python g3_xbased.py --shard 0 --limit 700 --outdir xb0_0|xb_0`; the
`XBASED=0` control is byte-identical to `g3_notonly/vdef_0`. Shard 0, 14,225 units, 0 errors, 0 problems: parents
16,985 -> 16,888; parents with a token in two children 647 -> 8; cousins 53,609 -> 47,061; units changed 2,198 (616
with an X-based word); 44 units lose all parents, none with a predicate at the top of the parse (headings, fragments).
Samples: the X-based phrase now sits in the focal argument of the clause's real verb ("LLM-based assessment tools ...
could promote ..." -> `(dummy_sibling could promote) (focal_he assessment base llm tool) ...`). [LOG]

**RL-108 · 2026-10-09 · G3 · AUDIT (read-only) · LIVE**
Owner's questions 4a (headings), 4b (reflexive pronouns), 4c (several parents per clause). Host incline32,
`tensor_env`. `python diagnostics/g3_audit/refl_dep.py` (sha256 `68e708eb7bf2`): every reflexive replaced by P6 (3,157, from
`LCS/coref_v2/coref_resolved_v2.jsonl`) parsed in its original text with spaCy `en_core_web_trf` (49 s); output
`refl_dep.json`. Dependency labels: appos 1,914, dobj 597, pobj 307 (by 111, in 48, for 41, among 25, of 21), npadvmod
248, nsubj 46, attr 22, dative 9, conj 6, other 4. Hand-read samples: appos 8/8, npadvmod 8/8, attr 8/8 and "in itself"
10/10 emphatic; dobj 8/8, dative 8/8 object; nsubj 7/8 object; "by itself" 8/10 adverbial ("alone"), 2/10 passive
agent. Inline counts on `diagnostics/g3_audit/xb_0` (shard 0, units with a parent 13,676): heading-like or non-prose
candidates 73 (21 numbered and <= 15 words, 12 without end punctuation and <= 15 words, 40 longer without end
punctuation; they include reference entries, pseudocode lines and figure-panel captions as well as real numbered
sentences); units with 2+ parents 2,674; clauses whose verb tokens give 2+ parents 836. [LOG]

**RL-109 · 2026-10-09 · G3 · AUDIT (read-only) · LIVE**
Inline counts for the owner's 4c and 5.2 questions. Host incline32, `tensor_env`. Shard 0, units with a parent in
`diagnostics/g3_audit/xb_0`: clause levels down to the focal term (graphbrain relations with a predicate connector,
approximate focal list of 12 names; 14,726 occurrences): 1 level 59.7%, 2 levels 30.2%, 3 levels 7.7%, 4 or more 1.8%,
none 0.6%. Participle properties typed as verbs inside arguments (source type `Mv`, output `/P`): focal_he 1,659,
sibling_he 1,542, cousin_he 1,529; most frequent base 527, generate 305, exist 137, propose 128, increase 69;
19 structures consist only of such words. Searched the docs, scripts and this project's transcripts for a decision
to write numbers as words ("ninety percent"): none recorded. [LOG]

**RL-110 · 2026-10-09 · G3 · SCRATCH TEST (copy) + DOC · LIVE**
Owner decisions after RL-106 to RL-109: hyphen-only participle rule, cousin grouping, no parent merging, no kinship
types, content key, numbers option (c), junk and non-prose rules, emphatic reflexives restored. Host incline32,
`tensor_env`. Test copy `diagnostics/g3_audit/g3_rules2.py` (sha256 `53f3162ddb83`; from `g3_xbased.py`):
`XBASED=hyphen` (a participle hyphen-joined to the token before it, or a G2-joined hyphen word containing "_", is a
noun property: its phrase is not a clause, the word is kept as written and typed M, and it is never a predicate;
the hyphen's own token position is skipped and a hyphen glued to the previous token, "LLM- based", is found),
`GROUP=1` (a phrase cut open to reach a nested clause keeps its other words as one cousin). Self-test 54/54. Shard 0
(`Q4=1 ONLY_MODE=vg2 ... --limit 700`), 0 errors, 0 problems; `XBASED=0 GROUP=0` byte-identical to
`g3_notonly/vdef_0`. Base → hyphen → group → both: parents 16,985 → 16,939 → 16,985 → 16,939; parents with a token
in two children 647 → 27 → 647 → 27; tokens in 2+ cousins of a unit 725 → 595 → 212 → 191; one-word cousins 12,398
→ 11,474 → 10,916 → 10,183; units losing all parents 0 → 29 → 0 → 29 (focal phrase outside any clause in the parse).
Rejected variant `GROUP=2` (loose single words only): 725 → 697, 13/15 hard cases. Hard cases
`g3_audit_rules/hard_rules2.json` (`51f577bd1bfe`), runner `hard_rules2.py` (`d77b9859b754`): before 4/15, final
15/15. Intermediate runs during development (no hyphen found because the hyphen has its own token position; a
first patch that failed and left the code unchanged) were discarded. G3_POSTPROCESSING.md §6 item 8 written; status
line, §8 items 1 and 1a, §9 updated. Nothing written to RDS. [LOG]

**RL-111 · 2026-10-09 · G3 · AUDIT (read-only) · LIVE**
Owner's follow-up questions on §6 item 8. Host incline32. (1) Cousin grouping on real units: shard 0, `r_base` vs
`r_gr1` (RL-110), 1,570 units changed (538 with 2+ parents, 1,032 with one); 30 sampled (15 + 15, seed 21, uids in
`diagnostics/g3_audit/grp_sample.json`) read by hand: 26 correct (the pieces of one phrase joined, or the rendering
another parent already had adopted), 4 join items that are separate (3 coordinated list items, 1 run-in label
"Fragility of key conclusions:" with the clause after it). Over all changed units: 643 only adopt or share an
existing cousin, 927 create a larger cousin. (2) The 29 units that lose every parent under the participle rule,
read by hand: 9 headings, titles or labels; 20 real sentences in which the parser attached the focal phrase outside
every clause (e.g. the subject phrase parsed as the head of the whole sentence, or the focal phrase under a top-level
"on"/"than"/"in" connector); before the rule the participle acted as a fake verb for them. The RL-110 log line saying
all 29 were headings or captions was wrong. (3) Numbers: `python3 diagnostics/g3_audit/numbers_scan.py
PG/g2_v3/shards/g2_parsed_000.jsonl r_new/g3_test_000.jsonl` (sha256 `5a56dba58c10`): 10,401 numbers in 13,688
kept units (4,537 units with a number): part of a focal name 2,864; percentage 1,564; integer 0-10 1,390; integer
> 10 1,362; decimal 1,123; label (Table 2, Section 2.3) 685; year 375; range 326; inside square brackets 244;
statistic notation 196; bracketed list label 195; enumerator at unit start 77. [LOG]

**RL-112 · 2026-10-09 · G3 · CODE (new test script, stages 1-3) · LIVE**
Owner: start building the G3 test script with all decided rules (§8 item 1a). Host incline32, `tensor_env`. New tracked
folder `fullscale_pipeline/g3_v2/`: `g3_curation_v2.py` (from `diagnostics/g3_audit/g3_rules2.py`, i.e. the RDS test
script + item 4 + item 8 participle and cousin rules), stage by stage:
(1) item 5 merged by hand from `g3_phrasal_check/g3_q5fix.patch` (particles off the stop-list exemption, type guard,
chain fusion); decided defaults fixed (`Q4=1`, `ONLY_MODE=vg2`, `GROUP=1`, `XBASED=hyphen`; switches kept for comparison
runs only); the adverb role table implemented for the first time in a G3 script (it had been built and reviewed but no
G3 copy applied it; the item-4 copy attached every plain adverb): drop / keep / leave (mistyped nouns: kept, never
attached) / "similarly" only before "to" / "above", "below" dropped at a clause end; the 12 rows marked "open question
5" (forward(s), behind, ahead, throughout, back, under, before, around, despite, beside, away) are not covered by item
5's decision and are kept, provisional, for the owner. (2) items 6 and 7: input lists read from RDS with sha256 checks
(`scope_exclusions.csv` 5b71d844d9af, `spelling_corrections.csv` d0a70f6c1a20, `llm_output_units.csv` b71d5717e250,
`adverb_roles.tsv` f66d153f5efa), excluded articles and LLM-output units skipped before focal matching (each list's
unit hash checked), corrections applied to text and atom2word, the unit hash verified on the original text, article
evidence (`anchored`) taken from the kept, corrected units; test input of 18 affected articles: 5 excluded, 23
LLM-output units skipped, 6 corrections, each now matching `llm`, 0 problems. (3) item 1: measured first, as the
decision requires (`g3_v2/measure_be.py`, sha256 `8cbfe1c89631`, shard 0, auxiliary-typed "be" by the first content
word after it): passive main verb 3,594 (86.5%), other main verb 450 (10.8%), non-verb 110 (2.7%; mostly degree words
or coordination before a verb, about 15 real mistyped copulas such as "are capable"). Rule: an auxiliary "be" whose
next content word (adverbs, negation, auxiliaries, modals, "to", degree words, coordinators skipped) is a main verb
with the passive-subject role is kept as `be/M/en` (typed M, so it is not the copula `be/P/en`); every occurrence of
the same atom must qualify. A bug found by the self-test and fixed: a type without a role field ('Pd.<pf--') had its
feature field read as roles. Self-test 54/54 (one case updated: "should be approached" now keeps be, as decided).
Hard cases, runner `g3_v2/run_hard.py` (sha256 `80b9ca527b8f`, parses cached in `g3_v2/hard/parsed_cache.json`):
v2 copies of the item-4 sets with expectations updated where they predate later decisions (role table, option 2,
item 1), each marked with a note and its old expectation kept: item 4 adverbs 22/25, but-also 7/8, negation/only
22/24, option 2 19/23, item 8 15/15, new passive set `hard_passive.json` 9/10 (V08 a parser limitation); every
remaining failure is a known one, also failing in the item-4 reference copy. Shard 0 (`--limit 700`): 694 articles,
132 excluded, 13,845 units, 0 errors, 0 problems, 13,332 units with a parent, 16,557 parents, 47,731 cousins. Script
sha256 `eb990f331bb9`. Outputs local only. [LOG]

**RL-113 · 2026-10-09 · G3 · CODE (test script v2, stage 4: §6 item 3) · LIVE**
Host incline32, `tensor_env`. New module `g3_v2/modal_merge.py` (sha256 `f398b16b0042`): the tested decision rule copied from
`g3_modal_check/modal_rules.py` (3f993e0ff164; decisions now return atoms) plus the edge rewrite that had not existed:
all decisions are taken on the parse as G2 gave it and applied in sentence order, before focal replacement (graphbrain
cannot type sub-edges such as `(llm/Cp/focal generated/Mv)`: a first version applied after replacement raised 8 unit
errors on shard 0); the trigger's clause and its complement clause(s) become one clause (connector = trigger +
complement verbs, arguments = both clauses' arguments; participle guard: an -ing trigger keeps no subject-role
argument); "be able / unable": the target is the copula clause holding able, the copula leaves the connector, modals
and negation stay, `able/M/en` is a verb-group member, and a complement the parser attached to another clause is moved
into it (anchor verb after "able to"); a decision whose complement verb has no clause of its own in the parse is not
applied (counted); any exception inside the merge leaves the unit unmerged (counted, never lost). Bugs found and fixed
on the way: be-able first merged into a neighbouring clause (the smallest clause holding both), and dropped the modal
in "may be able to". `g3_curation_v2.py` (sha256 `c304a9dfcb5d`): `be/M` (item 1) and `able/M` counted as verb-group atoms
(this restores the pull-up of verb-only levels such as "which is detailed as follows" that applied before item 1 kept
"be"). Tests: decision hard cases `g3_modal_check/hard_cases.json` through the copy 33/40, identical to the original;
self-test 54/54 (one case updated: "LINS allows users to integrate LLMs" now gives `(dummy_sibling allow integrate)`,
as decided); new G3-level set `g3_v2/hard/hard_modal_g3.json` (sha256 `7abb48991a41`) 13/14 (M09: hortative "let us" is
blocked by the guard but pulled into the verb group by the pre-existing rule for verb-only levels); all other sets
unchanged (107/119 in total, every failure a known one). Shard 0: 621 merges (allow group 293, able 66, prompt 46, fail
46, ask 41, need 38, tend 33, instruct 26, have to 12, help in 5, force 3, gerund 3, empower 2), 38 not applied, 11 be-able
complements moved, 0 errors, 0 problems; parents 16,557 → 16,555; 358 units with changed parents. 20 changed units
read by hand: 14 correct merges, 2 be-able errors (both fixed above and re-checked), 4 changes from the restored
pull-up, not from the merge. [LOG]

**RL-114 · 2026-10-09 · G3 · CODE (test script v2, stage 5: §6 item 8 atom, number and unit rules; content key) · LIVE**
Host incline32, `tensor_env`. `g3_v2/g3_curation_v2.py` (sha256 `fad8e5e394fb`): layout words dropped when they name a non-text
object by a label, with the label ("Table 2", "Fig. 1b", "Supplementary Table S1"; the period of "Fig." can be its own
token); numbers: non-text ones dropped (labels incl. Section/Question/Step/Phase/Version N, inside square brackets,
"(1)", an enumerator opening the unit, statistical notation after p, CI, ±, OR/HR/r/n/t =, <, >, and the second number
of such an interval), all others kept as written (years included), integers 0-10 as words; spelled-out numbers typed
C# kept; comparison words next to a kept number kept (over, under, above, below, up, more, less, fewer, least, most,
nearly, approximately, about, around, almost, roughly); URL tokens and model sizes (8b, 70b) dropped; atoms cleaned of
glued citation digits and edge punctuation, Unicode hyphens inside atoms written "_", single letters dropped (checked
only where an atom would otherwise be kept, so other drop reasons keep their counts); a version written as the next
token joins a versioned focal name ("DeepSeek-V3" → deepseek_v3, "ChatGPT 4o" → gpt_4o); non-prose units skipped
(headings: no end punctuation and Title Case, or a section number such as "9.5"; reference entries; pseudocode; panel
captions), written to `g3_nonprose_NNN.jsonl` for review; glossary parents dropped (verb equal/indicate/denote/stand/
refer, a focal argument and at least one more argument made only of focal terms; first version without the
two-sided condition also dropped "the websites that GPT-4 referred to", 2 of 13 wrong); content key on every child,
cousin (sha1 of the sorted atoms, 16 hex) and parent (of its children's keys), verified by the checks. Self-test 54/54
(one case updated: a plain-text number is now kept). New hard set `g3_v2/hard/hard_item8.json` (sha256 `e57dafa3d091`) 11/11;
all sets 118/130, every failure a known one. Shard 0: 694 articles, 132 excluded, 13,820 units, 0 errors, 0 problems,
13,311 units with a parent, 16,529 parents, 47,104 cousins; drops: label 2,255, non-text number 563, model size 286, URL
80, single letter or symbol 555; non-prose units 25 (14 headings, 6 pseudocode, 3 panel captions, 2 reference entries),
all 25 read and correct; glossary parents 9. [LOG]

**RL-115 · 2026-10-10 · G3 · CODE + DATA (§6 item 8: emphatic reflexives) · LIVE**
Host incline32, `tensor_env`. `g3_v2/reflexive_restore.py` (sha256 `92fa72c383de`): every reflexive pronoun P6 replaced
(3,157, from `LCS/coref_v2/coref_resolved_v2.jsonl`) classified emphatic or object by the dependency label of the
pronoun in P6's original sentence (spaCy `en_core_web_trf`): emphatic 2,324, object (kept) 833. For each emphatic
sentence reaching G2 v3 (1,283 of 2,324 distinct sentences), the replacement is located in the G2 unit text (right to
left per sentence, matched by the longest shared suffix before it, since several units can repeat the same
replacement string) and the original pronoun restored, then the unit is re-parsed alone with graphbrain as G2 parses
its pieces. Run (2,560 s = 43 min; background, not detached from the harness): located 1,231, not located 55,
re-parse gave other than one sentence 19, units restored 1,211. Output `g3_reflexive/reflexive_restored.jsonl`
(sha256 `d121a203daec`, mirrored from the RDS path it was built at). Checked: 30 random units read by hand, all correct
(pronoun present, no duplicated phrase left); 1 unit has two restorations. `g3_curation_v2.py` (sha256 `8a153640fd6b`) reads
the table before the exclusion/correction hooks, on the uid; checks its hash and original text against the unit; on a
mismatch records a problem and leaves the unit as G2 gave it. Self-test 54/54; all hard sets unchanged (the sentences
they test are not in the table). [LOG]

**RL-116 · 2026-10-10 · G3 · CODE (test script v2 complete: §6 items 1-8) · LIVE**
Host incline32, `tensor_env`. The 12-adverb decision (option 3, owner 2026-10-09/10) and the M1 verb-group flag added
to `g3_curation_v2.py` (same sha256 `8a153640fd6b` as RL-115, one script): direction words (forward(s), ahead, behind, back,
away) fuse with their verb like the item-5 particles, including through a modal/auxiliary chain ("must move forward"
-> `move_forward`), else stay a modifier in their phrase; before/throughout dropped; around/under kept only before a
number; despite/beside dropped. New hard set `g3_v2/hard/hard_adverbs12.json` (sha256 `665276a1e3bb`) 10/11 (D04: the parser
attaches "back" to "to the user", not to the verb). Regression found and fixed while adding these: the glossary rule
(RL-114) matched a verb by its first part after "_", so "GPT-4 **stands out** among LLMs" lost all its parents (the
rule read "stand" instead of "stand_out"); fixed to match the whole verb; new set `hard_glossary.json` (sha256
`0ef122e3b622`) 4/4, including this sentence. All hard sets 127/139 total pass (the one new "pass" over RL-114's 118/130 is
the 10th adverbs-12 case; the four glossary cases were not counted there), every failure a known one. Full run on
shard 0 (`--limit 700`, 694 articles) and shard 20 (`--limit 0`, the whole shard, 693 articles): both 0 errors, 0
problems. Shard 0: 132 articles excluded, 13,820 units, 13,311 with a parent, 16,525 parents, 47,099 cousins, 24 units
reflexive-restored, 25 non-prose units removed, 9 glossary parents dropped. Shard 20: 121 excluded, 14,483 units,
14,013 with a parent, 17,130 parents, 49,258 cousins, 2 LLM-output units, 34 reflexive-restored, 15 non-prose, 5
glossary. `g3_curation_v2.py` now implements all of §6 items 1-8; nothing written to RDS or the production script.
[LOG]

**RL-117 · 2026-10-10 · G3 · CODE FIX (test script v2: run-to-run nondeterminism) · LIVE**
Host incline32, `tensor_env`. Found while re-checking shard 0 after adding the reflexive table to the input hash checks
(`INPUT_SHA`, sha256 `d121a203daec`; the table was the only input read without a check): 2 of 13,820 records differed
from the RL-116 run, both in the lexical-modal merge. Cause: the decision rule copied from `g3_modal_check/modal_rules.py`
takes "the first verb" of a connector from graphbrain's `atoms()`, which is a set, so the chosen verb followed Python's
per-process hash seed (one unit merged under seeds 2, 3, 5 and was skipped under 1, 4, 6). The tested original has the
same latent flaw. Fix in `g3_v2/modal_merge.py` (sha256 `75c7022ac187`): atoms taken in edge order (`leaves()`), also
for the be-able connector; membership tests left as they were. Both affected units are coordinated complements the
parser shaped oddly ("allows us to use models ... to infer and visualize"; "enables GPT-4 to better comprehend and
generate language"): the first verb in edge order has no clause of its own, so the merge is now always skipped (the
state before the decision, as the rule says for such parses). Checks: decision hard cases 33/40 (unchanged); self-test
54/54; all hard sets 132/145 (RL-116 gave 127/139, a miscount: 145 cases are judged, and the 13 failures are the known
ones listed in RL-112 to RL-116); determinism: shard 0 (`--limit 700`) run under PYTHONHASHSEED 1 and 777, and shard 20
(`--limit 0`) under 3 and 4242, each pair byte-identical. `g3_curation_v2.py` sha256 `2f7e8f356692`. Final counts:
shard 0 — 694 articles, 132 excluded, 13,820 units, 13,311 with a parent, 16,525 parents, 47,100 cousins, 281,852 atoms
kept, 178,048 dropped, 621 modal merges (38 skipped), 24 reflexive-restored units, 25 non-prose units, 9 glossary
parents, 0.0033 s per unit; shard 20 — 693 articles, 121 excluded, 14,483 units, 14,013 with a parent, 17,130 parents,
49,265 cousins, 731 modal merges (54 skipped), 34 reflexive-restored, 2 LLM-output, 15 non-prose, 5 glossary; both 0
errors, 0 problems. `fullscale_pipeline/g3_v2/runs/` (373 MB, corpus-derived) added to `.git/info/exclude`. [LOG]

**RL-118 · 2026-10-10 · G3 · CHECK (§6 item 8: two promised labelled checks) · LIVE**
Host incline32. Labelled by the assistant from reading each case in context; samples, labels and the drawing code in
`diagnostics/g3_checks/` (local; untracked like the rest of `diagnostics/`).
(1) Emphatic vs object reflexives (item 8 promised "about 100" before use; the table had been built and applied first,
RL-115): 60 drawn from the 1,211 restored units (seed 1010) — 60/60 emphatic, correctly restored; 40 drawn from the
reflexives the rule keeps as objects (dobj, dative, other prepositions, small-clause subjects, conj; "by" phrases left
out because the cached parse cannot tell a passive agent from "by itself") — 40/40 correctly kept, 2 borderline and
harmless ("decides for itself", "without themselves relying"). The split stands.
(2) Integers 0-10 written as words (item 8 promised a precision check before use; it had been applied, RL-114): 100
drawn from the 2,206 converted digits in the RL-117 outputs of shards 0 and 20 (seed 2020): 59 are counts or values in
plain text ("2 reviewers", "4 dimensions", "up to 4 times", "a score of 5"); 41 are not: labels the label rule misses 22
("Textbox 3", "Online Resource 5", "Supplementary Note 3", "Surgeon 2", "Topic 7", "Tier 1", "round 1", "group 0 and 3",
"prompt variant 0", "readers 1 and 2", the later items of "Tables 4, 6, 7, and 8", and labels sharing an atom with a
plain occurrence of the same digit in the unit), model versions outside the focal folding 7 ("Claude Sonnet 4", "DALL-E
3", "ChatGPT 4 and 5", "transformer 3 (GPT-3)"), dates 4 ("October 9, 2023", "2024-04-09"), products or ids 3 ("AMD Ryzen
7", "ROS 2"), citation or list debris 3, a formula 1, a statistic 1. So the conversion turns labels, versions and dates
into counts ("Table 3" and "three models" become the same atom). The non-text number rules leak the same cases also
when digits are kept as written. Not changed yet: for the owner. [LOG]

**RL-119 · 2026-10-10 · G3 · CODE (test script v2: 0-10 as words rolled back) · LIVE**
Owner, after RL-118: writing integers 0-10 as words is not important enough to keep, given that 41 of 100 converted digits
were labels, versions, dates or debris. Host incline32, `tensor_env`. `g3_v2/g3_curation_v2.py` (sha256 `b78ee9b98a40`):
`number_word()` removed; every plain-text number is kept as written; spelled-out numbers stay as written (so "2 models"
and "two models" are different atoms again). Hard-case expectations updated, old ones kept with a note: J05
(`hard_item8.json`) and D09 (`hard_adverbs12.json`). Self-test 54/54; hard cases 132/145 (unchanged; the 13 known
failures). Shard 0 (`--limit 700`) and shard 20 (`--limit 0`): 0 errors, 0 problems; parents and cousins unchanged
(16,525 / 47,100; 17,130 / 49,265); 725 and 757 units changed against RL-117, all of them a digit written as a word
before and as the digit now, except 3 units per shard where a digit and the same number spelled out ("5" and "five")
had been merged into one atom and are now two. Still open from RL-118: the non-text number rules miss labels such as
"Textbox 3", "Surgeon 2", "Topic 7", list items after ", and", model versions outside focal folding, dates, products;
these now leak as digits. [LOG]

**RL-120 · 2026-10-10 · G3 · CODE + CHECK (test script v2: non-text numbers, owner's plain-text rule) · LIVE**
Owner: remove what is not plain text, keep what is. Applied to the RL-118 misses (classification by the assistant,
stated to the owner): references to non-text objects are dropped with their number ("Textbox 3", "Online Resource 5",
"Supplementary Note 3", "Box 1", "Algorithm 1"; a preceding supplementary / supplemental / online / additional / extended
goes too); index numbers on things in the prose are dropped and the word kept ("Topic 7", "Surgeon 2", "group 0", "round
1", "readers 1 and 2", "Challenge 1"; 34 index nouns and their plurals); citation and list debris, numbers inside
formulas ("|", "~", "^", "*", "="), snapshot-date ids, numbers after SD / SE / IQR / U / Z, intervals in parentheses right
after a value ("4.5 (4.0–5.0)"), and citation years ("et al. (2020)") are dropped; numbers inside names ("Claude Sonnet
4", "DALL-E 3") and dates in prose ("October 9, 2023") are plain text and kept. Guards: the label must stand directly
before its number (space or period only); a number followed by "%" or a unit is a value; after an index noun only a
whole number is an index; label lists continue over connective tokens (", and", "or"). Host incline32, `tensor_env`.
`g3_v2/g3_curation_v2.py` sha256 `389123552561`. New hard set `g3_v2/hard/hard_numbers_rl120.json` (sha256 `402544dba99d`) 22/22; all sets
154/167 (the 13 known failures); self-test 54/54. Checks (labels in `diagnostics/g3_checks/rl120_labels.json`):
round 1 — 40 newly removed tokens, 31 correct, 9 real counts lost ("topics, 13 (9.5%)", "27 patients (90%)", "model,
90%"), all from the missing directly-before and % guards, which were then added; the 100-number kept sample of round 1
was invalid (it drew digits from focal atoms' sources: 12 of its 15 "version leaks" were inside `gpt_3_5` etc.).
Round 2 (fresh samples, seed 1201): removed 37/40 correct (wrong: "Grade Level 17.4", and two "+" read as a formula);
both causes fixed, after which those 3 are kept and the other 37 still removed; kept 95/100 plain text (leaks: a
command-line argument list, "μ Human 11.79", "Martinson 2023)", a "24—" enumerator, citation digits after names
"LLaMA 22"). Shards 0 and 20: 0 errors, 0 problems; parents 16,523 / 17,130, cousins 47,077 / 49,224. Also found, not
changed (focal matching, §4): the matcher reads a score after a name as a version ("ChatGPT 8.0 [7.0–10.0]" →
`gpt_8`). [LOG]

**RL-121 · 2026-10-10 · G3 · AUDIT + CODE (input checks, adverb table) + MEASUREMENT + DOC · LIVE**
Owner: harmonise G3 code, decisions and documentation; run any test a decision needs first. Host incline32, `tensor_env`.
Audit: every sha256 cited in G3_POSTPROCESSING.md §7.1/§9 checked against the local and RDS files (38 files, all match);
the four RDS input mirrors match git. Found and fixed: (1) `g3_word_lists/adverb_roles.tsv` still gave the 12 rows decided
in §6 item 8 (option 3) the action "open question 5" and the test script overrode them in code; `build_adverb_roles.py`
(sha256 `f05285f9bb65`) now writes the decided actions (direction words: fuse with the verb; before, throughout, despite,
beside: drop; around, under: kept before a number, else drop), the table (sha256 `79466ff78dfe`, exactly the 12 rows
changed) is copied to `PG/g3_word_lists/`, and `g3_v2/g3_curation_v2.py` (sha256 `efbf44b09683`) reads them from the table
with a start-up check instead of the override; (2) the script imported P2's `focal_terms.py` and read the stop list
without a hash check; both are now in `INPUT_SHA` (892f98bb986e, 2b6c7d9fdae9). Verification: self-test 54/54, hard
cases 154/167 (the 13 known failures), shard 0 (`--limit 700`) and shard 20 (`--limit 0`, PYTHONHASHSEED 99) records and
non-prose files byte-identical to RL-120. Measurements for two items left without an owner answer: (a) units that lose
every parent under the hyphen-participle rule, whole v2 script against the same with `XBASED=0`: shard 0 27 of 13,820,
shard 20 14 of 14,483, none gains (RL-111 counted 29 on shard 0 with the earlier copy); about half headings, captions or
bullet fragments; (b) a score after a model name read as a version (RL-120): in the focal-form tables of shards 0 and 20,
3 forms in 2 units ("ChatGPT 8.0/9.0 [..]" in a score table, PMC12821988; "GPT 0.78 to 0.65", PMC13257059); other
name + number forms are real versions (ChatGPT 5.2–5.5, Grok 3/4, Gemma 2/3, Qwen 2.5). The glossary count of shard 0
rose from 9 (RL-117) to 11 at RL-120 because the number rules now remove the stray "4" in "Language Model 4; LLM equals
large language model." (one unit, 2 parents). Documents: dated notes in G3_POSTPROCESSING.md (status, §1, §6 items 1, 3,
4, 5, 8, §7.1 commands, inputs, results and earlier runners, §8 item 4 with the two questions, §9), PIPELINE.md (G2 and
G3 rows, flow diagram, focal_words readers, items 21, 24, 29, command and file tables) and G2_PARSING.md (copula count).
[LOG]

**RL-122 · 2026-10-10 · G3 · CODE (test script v2: units and articles without a parent; scores after model names) · LIVE**
Owner, on the two questions of RL-121: (1) a unit that ends up without a parent is removed; an article none of whose units
has a parent is marked invalid; (2) "can we just remove all values in such brackets [7.0–10.0]?" — those values were
already dropped (every number inside square brackets, RL-114); the false version came from the number before the bracket,
so the item-8 version step of `focal_mentions` now refuses a number followed by a bracketed interval or below 1. A first
guard that also refused a number followed by "to <number>" removed 9 real versions in shard 0 ("from 91.4% for Gemini 3 to
98.1%", "DeepSeek-V3.2 to 89.0%", "from ChatGPT 3.5 to 4o"), so it was narrowed. Host incline32, `tensor_env`.
`g3_v2/g3_curation_v2.py` sha256 `266ddcbb00d2`: units without a parent go to `g3_noparent_NNN.jsonl` instead of
`g3_test_NNN.jsonl`; new `g3_articles_NNN.jsonl` with one status per article (excluded / valid / invalid_no_parent); report
counts `units_removed_no_parent`, `articles_valid`, `articles_invalid_no_parent`; all output files refuse to overwrite.
New hard set `g3_v2/hard/hard_versions_rl122.json` (sha256 `302cf7da0fe4`) 8/8; all sets 162/175 (the 13 known failures);
self-test 54/54. Shard 0 (`--limit 700`) and shard 20 (`--limit 0`, PYTHONHASHSEED 5): 0 errors, 0 problems; the written
units are exactly those that had a parent in RL-121 (13,310 and 14,013), removed 510 and 470 (290 and 252 with a focal
mention); records otherwise identical to RL-121 except 2 units of shard 0 (PMC12821988, "ChatGPT 8.0/9.0 [..]" →
`chatgpt`; PMC13257059, "GPT 0.78 to 0.65" → `gpt`, also Gemini and Claude); articles: shard 0 560 valid, 2 invalid, 132
excluded; shard 20 569 valid, 3 invalid, 121 excluded. The 5 invalid articles, read: an abbreviation list, an AI-use
declaration ("ChatGPT (Version 4.0) [Large language model]."), a "Method: ..." label, and two articles whose only focal
sentence the parser left without a governing clause. [LOG]

**RL-123 · 2026-10-10 · G3 · CODE (CSF test) + REFERENCE RUN · LIVE**
Owner: code, memory and git aligned on G3; make the CSF test. Production will run the test script v2 itself (no fork):
`g3_curation_v2.py` (266ddcbb00d2), `modal_merge.py` (75c7022ac187), `run_hard.py` (80b9ca527b8f) and `hard/` (all sets
and the parse cache, identical to git) copied to `PG/scripts/g3_v2/`. Reference run on incline37 (Xeon Gold 6326) from
the RDS copy, whole shards 0 and 20 (`--limit 0`) into `PG/g3_v1_csftest/reference_incline/`: 0 problems, 44-45 s per
shard, peak memory 57 MB; records identical to RL-122. New `g3_v2/check_csf_g3.sh` (tracked; copy at
`PG/scripts/g3_v2/check_csf_g3.sh`; SLURM `serial`, 1 core, 4 GB, 30 min): checks the three script hashes, self-test
54/54, hard cases TOTAL 162/175 (parses cached, so no parser is loaded), curates shards 0 and 20 into
`PG/g3_v1_csftest/job_<id>/`, compares the test, noparent, articles, nonprose and error files with the reference byte
for byte and the reports for 0 problems and 0 unit errors. Dry run on incline (bash, outside SLURM): ALL G3 CHECKS OK;
its output deleted. To submit on CSF: `sbatch /mnt/hum01-rds/Basov/p91688di/phase5_graphbrain/scripts/g3_v2/check_csf_g3.sh`.
[LOG]

**RL-124 · 2026-10-10 · G3 · CODE (SLURM array, checked merge) + TEST · LIVE**
RL-123's CSF test (job 22539002) passed: "ALL G3 CHECKS OK" (its log was missing its opening lines, a `tee /dev/stderr`
buffering artefact of the check script, not of the test itself; fixed below). Owner: build the production array and
merge. Host incline37/incline32, `tensor_env`.
`g3_v2/check_csf_g3.sh`: the self-test and hard-case sections no longer pipe through `tee /dev/stderr`, so a rerun's log
is complete from the first line; re-verified with a fresh incline reference run and a bash dry run, both clean.
`g3_v2/g3_curation_v2.py` (sha256 `0f3146266f26`): the report also records `host`, `job` (`SLURM_ARRAY_JOB_ID` or
`SLURM_JOB_ID`) and `task` (`SLURM_ARRAY_TASK_ID`), mirroring G2 v3's done file; every record file unchanged (checked
against the RL-122 outputs of shards 0 and 20, byte for byte). `check_csf_g3.sh`'s pinned hash updated to match; the
incline reference run and the dry check were both redone and pass.
New `g3_v2/submit_g3_v1.sh` (sha256 `d0c8dad02783`): 50-task SLURM array, `serial`, 1 core, 4 GB, 30 min (no parser is
loaded in production G3 — confirmed by import: `focal_terms.py` imports only `re`/`sys`, `modal_merge.py` only
`graphbrain.hedge` — so this is ample); task *i* runs `g3_curation_v2.py --shard i --limit 0 --outdir PG/g3_v1/shards/`.
New `g3_v2/merge_g3_v1.py` (sha256 `a6921837ecf3`): for each shard, checks the report's script sha256 and input hashes
(read from the script itself, not hardcoded) agree across all 50, and 0 problems/0 unit errors; re-derives completeness
by reading the shard's own `g3_articles_NNN.jsonl` against the real G2 v3 shard file directly (every pmcid exactly once,
none missing, none extra, status counts sum to the article count); checks no pmcid is shared across shards; then
concatenates the five record files and writes `g3_v1_summary.json`. Refuses to overwrite; on any failure removes the
partial `.tmp` files it had started (checked: a corrupted report and a pre-existing output each stopped the merge
cleanly, no partial file left).
Tested end to end: all 50 G2 v3 shards curated into a scratch folder (`--limit 0` each, 10 at a time, all 0 problems, 0
tracebacks), then merged there. Merge totals: 34,662 articles (28,075 valid, 121 invalid_no_parent, 6,466 excluded — the
excluded count matches item 6's own figure exactly); 687,824 units, 816,075 parents, 2,266,190 cousins; the five output
files' line counts match the summary's own counts exactly (`g3_test_v1.jsonl` 664,725 = units_with_parent;
`g3_noparent_v1.jsonl` 23,099 = units_removed_no_parent; `g3_articles_v1.jsonl` 34,662 = every article;
`g3_nonprose_v1.jsonl` 1,211 = the four nonprose counts summed; `g3_errors_v1.jsonl` empty, matching 0 unit errors
everywhere). Scratch output deleted; `PG/g3_v1/` not yet produced. Both scripts mirrored to `PG/scripts/g3_v2/`.
To run on CSF (owner): `sbatch PG/scripts/g3_v2/submit_g3_v1.sh`; after all 50 tasks,
`python PG/scripts/g3_v2/merge_g3_v1.py --nshards 50`. [LOG]

**RL-125 · 2026-10-10 · G3 · PRODUCTION RUN · LIVE**
Owner: `sbatch PG/scripts/g3_v2/submit_g3_v1.sh` (job 22540333, 50-task array, `serial`). All 50 tasks finished in about
4.5 min (first report 17:54, last 17:58); every `g3_report_NNN.json` shows 0 problems and 0 unit errors; no failure
signature in any log. `python PG/scripts/g3_v2/merge_g3_v1.py --nshards 50`: every check passed; output written to
`PG/g3_v1/` (refused-to-overwrite guard confirms this is the first write). `g3_articles_v1.jsonl` 34,662 (one row per
article: 28,075 valid, 121 invalid_no_parent, 6,466 excluded — matches item 6's own count exactly); `g3_test_v1.jsonl`
664,725 units with a parent; `g3_noparent_v1.jsonl` 23,099; `g3_nonprose_v1.jsonl` 1,211; `g3_errors_v1.jsonl` empty;
816,075 parents, 2,266,190 cousins. Totals identical to the RL-124 scratch dry run. `g3_v1_summary.json` records
script_sha `0f3146266f26`, merge_script_sha `a6921837ecf3`, the 7 input hashes, and job `22540333`. G3 production is
complete. Next: the M1 input contract (G3_POSTPROCESSING.md §8 item 3). [LOG]

**RL-126 · 2026-10-10 · G3 · DOC · LIVE**
Owner: document the exclusion of the false-positive articles and state the new corpus size explicitly (not just the
component counts). Added a dated note at G3_POSTPROCESSING.md §6 item 6 and at PIPELINE.md's item 24 note and its
corpus-size milestone table (new row): **28,196 articles** (34,662 − 6,466 excluded) is the corpus G3 and M1 work
with; of those, 121 further have no usable parent for the separate reason decided in item 8 (RL-122), leaving
**28,075** articles with actual content in `g3_test_v1.jsonl`. Both figures were re-verified against the real
production run (job 22540333) before writing them, not taken from the plan. [LOG]

**RL-127 · 2026-10-10 · G3 · AUDIT (read-only) · LIVE**
Owner's question, following the "pre_traine" finding of the last session: would it be more reliable to rerun G2
and/or G3? Investigated before answering, not guessed at. Host incline37, `tensor_env`.
(1) G2's hyphen-joining (`join_hyphens`, `graphbrain_parse_v3.py`) is not reversible without a worse cost: tested
directly with `create_parser(lang="en", lemmas=True)` — "The model was pre-trained on PubMed abstracts." (hyphen
kept) parses as `(-/Pd ((was pre/Pd) (the model)))`, losing "on PubMed abstracts" and splitting "pre"/"trained"
apart; "...was pre_trained on PubMed abstracts." (joined) parses correctly, `(was pre_trained) ... (on (pubmed
abstracts))`. The join is a deliberate, already-justified fix for a structural parse failure (PIPELINE.md item
30(l)), not something to undo for the lemma's sake.
(2) The lemma defect is not a process-order bug: "GPT-2 was fine_tuned on the dataset." lemmatises correctly to
`fine_tune/P` through the identical mechanism (same call, same joining) that gives "pre_trained" the wrong
`pre_traine/P`. Re-running the same code on the same text is deterministic and would reproduce the same error
exactly; delaying the join relative to lemmatisation was tested too (lemmatising the unjoined hyphenated form) and
does not help — the unjoined parse is the broken one from (1), so there is no usable compound lemma to take from it
either.
(3) Measured the true scope directly (regex scan of every `_lemma` edge in all 34,662 articles' raw G2 v3 output,
not a sample): 35,201 occurrences across 4,934 distinct (root, lemma) pairs where the underscore-joined root's
lemma differs from the root. The large majority follow one identifiable pattern — a spurious trailing "e" added to
a verb stem that does not take one (`pre_trained`→`pre_traine` 2,198; `retrieval_augmented`→`retrieval_augmente`
803; `ai_powered`→`ai_powere` 377; `board_certified`→`board_certifie` 300; `question_answering`→`question_answere`
221; `self_reported`→`self_reporte` 197; `human_authored`→`human_authore` 152; `resource_constrained`→
`resource_constraine` 149; `english_speaking`→`english_speake` 121; `fastest_growing`→`fastest_growe` 88;
`instruction_following`→`instruction_followe` 83; `prompt_engineered`→`prompt_engineere` 75; about 30 more at lower
frequency), while others of the same shape already lemmatise correctly (`fine_tuned`→`fine_tune` 6,871;
`ai_generated`→`ai_generate` 1,622; `ai_based`→`ai_base` 676; `privacy_preserving`→`privacy_preserve` 299;
`self_supervised`→`self_supervise` 122; `time_consuming`→`time_consume` 89) — the transformer lemmatiser is simply
inconsistent on out-of-vocabulary joined compounds, not uniformly wrong. One outlier noted, a different-looking bug:
`second_best`→`second_b` (76), not the trailing-e pattern.
**Conclusion, given to the owner: rerunning G2 and/or G3 as they are would not help** — both are deterministic, and
nothing about an article's processing history changes their output. The surface parse is already correct (only the
lemma string is wrong), so no G2 rerun is needed at all; a fix belongs in G3, as a small, measured correction table
built the way every other G3 rule was (sample, hand-judge, hard cases, before/after counts on real shards) — not yet
built, pending the owner's decision to proceed. [LOG]

**RL-128 · 2026-10-10 · G3 · AUDIT (read-only) + CORRECTION of RL-127 · LIVE**
Owner asked whether the RL-127 diagnosis and proposal hold. Re-checked; host incline37, `tensor_env`. Corrections:
(1) **Mechanism.** The lemmatiser is not "inconsistent": `en_core_web_trf`'s lemmatiser runs in `rule` mode, and for an
out-of-vocabulary word (every underscore-joined word is one) it takes the first suffix rule without a lookup check
(-ed → -e, -ing → -e, -est → ""): `pre_trained`→`pre_traine`, `question_answering`→`question_answere`,
`second_best`→`second_b`, while the plain word "trained" gives `train`. It is right only by luck where the base ends
in "e" (`fine_tune`, `ai_generate`). Systematic and predictable.
(2) **Counts.** RL-127's 35,201 counted every joined word whose lemma differs from it, including correct cases
(`fine_tuned`→`fine_tune` 6,871) and plurals; its 7,426 / "88% wrong" came from grepping raw JSON, which repeats atoms
in the source lists. Recounted from the parent and cousin edges of `PG/g3_v1/g3_test_v1.jsonl`: `pre_traine/P`
2,823 vs `pre_train/P` 305 (about 90% of verb uses wrong, so the headline holds); the modifier uses are kept as written
under §6 item 8 (`pre_trained/M` 12,525) and are not affected. Over all raw G2 lemma edges, spaCy applied a suffix
rule to a joined word 34,830 times: 21,707 right by luck, 13,123 wrong (2,272 distinct words; types M 8,528,
P 3,308, C 1,286).
(3) **Remedy.** RL-127's hand table of the ~30 frequent pairs would leave about 2,240 distinct wrong words. A rule does
better: where spaCy's lemma of a joined word differs from the word, use the part before the last "_" plus the
corpus's own most frequent lemma of the last part as a plain word (lookup built from G2's lemma edges, so G3 still
loads no spaCy). Tested on the raw lemma edges: it corrects all 13,123 suffix-rule errors listed above that have a
plain-word lemma (371 occurrences have none and stay), leaves the 21,707 right ones unchanged, and fixes gerund nouns
too (`deep_learne`→`deep_learning`, `instruction_followe`→`instruction_following`). Errors of its own seen in the top
45: `second_best`→`second_good` (plain "best" lemmatises to "good"; needs an exception for comparatives and
superlatives) and `plug_ins` stays plural. Not built; the usual checks (labelled sample, hard cases, shards 0 and 20)
would come first, then a G3 rerun (about 5 min) and a new merge. G2 is untouched either way. Agreed with RL-127: no G2
rerun (deterministic, and the parse is right); the hyphen join stays. [LOG]

**RL-129 · 2026-10-10 · G3 · CODE (head-word lemma rule) + CHECK · LIVE**
Owner: proceed with the RL-128 plan. Host incline37, `tensor_env`.
New `g3_word_lists/build_head_lemmas.py` (sha256 `0dcfc42943ae` before the Unicode-hyphen extension; see §9 for the
final hash) writes `head_lemmas.tsv` (sha256 `34cee7ee73d0`, 2,106 rows, words only; copied to `PG/g3_word_lists/`):
for every last part of a joined word whose lemma spaCy changed, the most frequent lemma G2's parse gives that part as a
plain word (word, coarse type). Joined = "_" (G2's hyphen join) or a Unicode hyphen G2 left alone (U+2010/2011/2013;
found when one "pre‐trained" escaped the first version). `g3_v2/g3_curation_v2.py` (sha256 `b3eadb6d385c`), in the
per-unit lemma map: where spaCy's lemma of a joined word differs from the word, the lemma becomes the head (with its
joiner) plus the plain-word lemma of the last part; kept as written when that plain lemma is an irregular form not
sharing the word's first letters (best → good: `second_best` stays; led → lead: `investigator_led` stays); spaCy's
lemma kept when there is no plain-word lemma, or when spaCy only stripped a noun's final "s" and the table has nothing
better (`set_ups`→`set_up`, `plug_ins`→`plug_in`). Two guard fixes found by the check: the prefix test compares at most
as many letters as the shorter word (`ups`/`up`), and the plural guard. Counted as `lemma_head_rule`, examples under
`detail`. Input hash pinned in `INPUT_SHA`.
Checks: self-test 54/54; new hard set `g3_v2/hard/hard_lemmas_rl129.json` (13 cases: joined verbs, gerunds,
participles as modifiers, an irregular superlative, plurals with and without a plain-word lemma) 13/13; all sets
175/188 (the 13 known failures). Shards 0 and 20 (whole) against the RL-125 production shards: units, parents (16,523
/ 17,130), cousins (47,077 / 49,224), no-parent units, article statuses and non-prose units identical; 171 units
changed, every change a lemma; all 57 distinct rewrites (216 occurrences) read by hand — the whole population on the two
shards, not a sample: 56 correct (214 occurrences: `pre_traine`→`pre_train` 99, `meta_analyse`→`meta_analysis` 15,
`document_grounde`→`document_ground` 9, `self_hoste`→`self_host` 5, `sub_specialtie`→`sub_specialty`, `de_identifie`→
`de_identify`, `best_performe`→`best_perform`, `third_b`→`third_best`, ...), 1 wrong (`data_base`→`data_basis`, 2:
"bases" is the plural of both base and basis; accepted). No `pre_traine` left. Shard 20 byte-identical under hash seeds
default and 4242. Production: script and hard sets mirrored to `PG/scripts/g3_v2/`; `check_csf_g3.sh` re-pinned (script
`b3eadb6d385c`, TOTAL 175/188); incline reference rebuilt; dry run ALL G3 CHECKS OK. The RL-125 output was moved, not
deleted, to `PG/g3_v1_rl125/`, so the array can write `PG/g3_v1/` again. Owner to submit on CSF. [LOG]

**RL-130 · 2026-10-10 · G3 · PRODUCTION RUN · LIVE**
Owner: `sbatch check_csf_g3.sh` then `sbatch --dependency=afterok:<check id> submit_g3_v1.sh` (check job 22548003, array
22548004). Race, not a failure: the check job actually ran to completion (sacct: `COMPLETED 0:0`) while its log was read
mid-write and looked cut off after shard 0; the owner's `scancel 22548004` on that wrong interpretation lost the race against
SLURM releasing the array the moment the check's `afterok` dependency was satisfied — by the time the cancel reached the
scheduler, the array had already launched and (being fast, no parser loaded) finished most or all of its 50 tasks.
Confirmed clean regardless: all 50 `g3_v1_22548004_*.out` logs end `exit 0`; all 50 shard reports 0 problems, 0 unit
errors; no failure signature anywhere. A second, redundant check job (22548129, same `sbatch` line re-run per the
owner's literal instructions) also passed; its test output not touched, scratch only.
`python merge_g3_v1.py --nshards 50`: every check passed; output written to `PG/g3_v1/` (the RL-125 output first moved
to `PG/g3_v1_rl125/`, RL-129, so the refuse-to-overwrite guard allowed this write). Totals identical to RL-125 except
6,171 `lemma_head_rule` corrections and cousins 2,266,190 → 2,266,188. Both missing cousins traced by hand (not assumed
harmless): PMC11605461 and PMC11686211, each a unit where a `pre_traine`-spelled verb-group clause and a correctly
spelled `pre_train` clause used to be two distinct `dummy_cousin` entities and now collapse into one, since both
clauses hold no other atom — the intended effect of RL-129's fix, observed on real data for the first time. `g3_v1/
g3_v1_summary.json`: script_sha `b3eadb6d385c`, job `22548004`, article_status unchanged (28,075 / 121 / 6,466).
`PG/g3_v1_rl125/` kept as the pre-fix record. G3 production, with the head-word lemma rule, is complete. [LOG]

**RL-131 · 2026-10-10 · CORPUS-STATS · CODE (new) + OUTPUT + DOC · LIVE**
Owner: before moving to author counts, confine all further analysis to the 28,075 articles G3 marks
`valid` (not the 121 `invalid_no_parent` or 6,466 `excluded`), and get their types from
PMC/MEDLINE/Entrez/PubMed only — not OpenAlex, not the publisher's own self-classification — flagging
where that source lacks the information rather than filling in from elsewhere.
New `corpus_statistics/article_types_valid.py`. Scope: the 28,075 `valid` pmcids from
`PG/g3_v1/g3_articles_v1.jsonl` (verified against the real file, not assumed from RUN_LOG). Source: the
PMID printed in the article's own PMC header (`diagnostics/openalex_authors/headers.json`, PMC/Entrez
metadata, R2 stage — not OpenAlex) and MEDLINE's own `PublicationType` tag list for that PMID
(`diagnostics/openalex_authors/pubmed_pubtypes.json`, fetched by NCBI `efetch` on 2026-10-06; already
covers all 34,620 PMIDs of the full G2 corpus, a superset of the 28,075, so no new network fetch was
needed). Never falls back to the publisher's self-declared "Subjects:" line, unlike
CORPUS_STATISTICS.md §2 row (a) and the older `diagnostics/paper_type_table.py`.
Gaps reported, not filled in: 38 of the 28,075 have no PMID in their PMC header at all (no
PMC/MEDLINE/Entrez/PubMed type possible for them); of the remaining 28,037, every one has >=1
MEDLINE `PublicationType` tag — no further gaps. 39 distinct raw tags seen (most articles carry one,
up to six); a fixed priority order over these tags (most specific evidence-synthesis/study-design
type first) gives each article one primary type with no "Unclassified"/"Other" residue: research
article 22,672; review 3,802; systematic review/meta-analysis/scoping review 926; editorial/letter/
comment/news 360; clinical trial/protocol 218; no PMID 38; dataset 29; historical article 18;
conference proceedings 12. 46 articles also carry `Retracted Publication` (a status flag, not a
content type, so not its own row — left for a later decision, not acted on). Output:
`corpus_statistics/article_types_valid.csv` (28,075 rows: pmcid, pmid, raw tags, primary type).
Documented in CORPUS_STATISTICS.md §8 (new; §1-§7 kept, with a dated note at the top flagging the
scope/method difference). [LOG]

**RL-132 · 2026-10-10 · CORPUS-STATS · AUDIT (read-only) + CODE (new) + OUTPUT + DOC · LIVE**
Owner, two questions following RL-131. (1) What does MEDLINE's "Historical Article" tag mean? Looked
up NLM's own MeSH scope note (`D016456`, tree V02.530: an account of past events/circumstances
significant in a field of study, often checked with Biography; auto-assigned to a citation indexed
with a historical MeSH descriptor, the "History" subheading, or a Personal Name as Subject — an
indexing fact, not a judgement that the paper itself reads as history). Checked against the corpus's
own 18 primary-"Historical article" pmcids (titles pulled from `pure_text_corpus` headers): 17 are
substantively historical (ancient-text restoration, 19th-century datasets, century-old folk cures,
medieval literature, multi-decade bibliometric retrospectives); one, PMC11725834 ("Across the
firewall: foreign media's role in... the Russo-Ukrainian war"), is about an ongoing conflict, not
history in the ordinary sense — most likely a historical-period MeSH descriptor fired on the subject
matter, illustrating the tag is an indexing signal, not a content guarantee. (2) Owner: retracted
publications are to be removed from the corpus. New `corpus_statistics/working_corpus.py`: excludes
the 46 `Retracted Publication`-tagged articles from the 28,075 `valid` set — a filter layered on top
of G3's own output (RDS `PG/g3_v1/` untouched, no rerun; retraction is a PubMed-level fact, orthogonal
to G3's own focal-term exclusions). Writes `working_corpus_pmcids.txt` (28,029 pmcids — the new frozen
reference set for every later step, author counts included) and `corpus_exclusions_post_g3.csv` (the
46 exclusions with PMID and MEDLINE tags, for the record; verified `28,075 valid = 28,029 working +
46 excluded` exactly). `article_types_valid.py` gained a `retracted` column (re-run, same totals).
**Known gap, not resolved:** the 38 valid articles with no PMID have no PubMed record to check for
retraction, so they are kept on absence of evidence, not confirmed negative — weaker than the
confirmation the other 27,991 working-corpus articles have. Documented in CORPUS_STATISTICS.md §8. [LOG]

**RL-133 · 2026-10-10 · CORPUS-STATS · AUDIT (read-only) + CODE (new) + OUTPUT + DOC · LIVE**
Owner: run the author coverage analysis with the agreed pipeline (article-anchored; PubMed author list
as byline backbone; OpenAlex as identity layer only); first check that repository and journal versions
of one article do not both remain, journal data preferring the non-repository location. Host incline37.
(1) Duplicate check on the 28,029 working corpus: no "Article version: preprint" left (F1 rule R1
removed 1,475); no repository journal, publisher or header DOI; 0 shared PMIDs, DOIs or OpenAlex works;
2 identical-title pairs, both different papers (kept). OpenAlex: the §4 matching keeps the record whose
DOI is the article's PMC-header DOI; it overrode the PMID hit 69 times (30 repository records, 36 other
versions of the same journal article, 3 other); 0 kept records have a repository DOI. 12 kept records
are another publication than the corpus version, but their author lists agree name by name with PubMed
in all 12. Journal data come from PubMed (NLM ID, ISSN); repository locations in OpenAlex are ignored.
A first repository-DOI pattern flagged Cold Spring Harbor journals (`10.1101/gr.`) and F1000-type
journals as repositories and missed ChemRxiv and institutional repositories; corrected before reporting.
(2) New `corpus_statistics/pubmed_authors_fetch.py` (efetch, 27,991 PMIDs, all found, no incomplete
author list) and `corpus_statistics/author_coverage.py`. Alignment PubMed ↔ OpenAlex inside each
article: order-preserving, surname plus given-name initial; a first version matched the joined surname
as a substring anywhere ("He" inside "Shusheng"), 9 wrong pairs, fixed; after the fix 0 of 163,646
aligned bylines with an OpenAlex ID have a disagreeing initial. Results: 175,502 bylines; 93.2% with an
OpenAlex ID, 33.4% with a publisher ORCID, 95.1% identified by either, 4.9% neither. Articles: 74.2%
every byline with an OpenAlex ID, 80.3% every byline identified, 0.4% none; first or last author
unidentified 6.6%. Distinct identified people 133,128 (at most 141,809 with unidentified bylines). OpenAlex
vs publisher ORCID: 1.1% of ORCIDs split over several OpenAlex IDs, 0.12% of OpenAlex IDs with several
ORCIDs. 2025 bylines lowest (89.2% OpenAlex ID). Unaligned bylines (770) are OpenAlex incompleteness (fewer
authors listed, the 100-authorship cut, no record), not alignment failures. Not done: affiliations
(owner: later), institutions (need a new OpenAlex fetch; no `OPENALEX_API_KEY` in this environment).
Documented in CORPUS_STATISTICS.md §9. [LOG]

**RL-134 · 2026-10-10 · CORPUS-STATS · CODE (new) + OUTPUT + DOC · LIVE**
Owner, before affiliations: (1) what a byline is (one author entry on one article); (2) author coverage for
all remaining papers and for research articles only; (3) what to do with bylines without an OpenAlex ID.
OpenAlex key supplied by the owner for this session only; kept in a mode-600 file in the session
scratchpad, passed by environment variable, never written to the repository (checked: absent from every
output and staged file). New `corpus_statistics/author_coverage_scopes.py`; new
`corpus_statistics/openalex_works_fetch.py` (fresh works with full authorships, institutions and locations
for the working corpus; 27,999 refreshed, 8 gone, 8 of 42 DOI lookups found, 13 works re-read past the
100-authorship cut); `author_coverage.py` gained `--openalex refresh` (cache mode reproduces its earlier
output byte for byte). (2) Coverage barely differs by scope: identified bylines 95.2% (all, 28,029
articles incl. the 38 without PMID via OpenAlex), 95.1% (research articles, 22,631), 95.2% (articles +
reviews). (3) Refresh moved unidentified bylines only 8,681 → 8,361. Of these, 95% are authorships OpenAlex
lists without an author profile; 2025 is over-represented (7.8% of its bylines vs 2.4-5.2% elsewhere),
as are middle positions; 99.6% have PubMed affiliation text and 89% of ID-less OpenAlex authorships carry an
institution. 1,276 match exactly one identified person by surname + first given name, 889 several, 182
names repeat among unidentified bylines; about 2,550 (1.5% of bylines) could be people who appear
elsewhere in the corpus. 86% of identified people appear in only one corpus article. Options put to the
owner (not decided): drop; one placeholder author per byline (with its institution); placeholders plus
corroborated name linking; re-query OpenAlex before the M1 build. Documented in CORPUS_STATISTICS.md
§9.4-§9.5. [LOG]

**RL-135 · 2026-10-12 · CORPUS-STATS · TEST (read-only) + CODE (new) + DOC · LIVE**
Owner asked what "no OpenAlex author ID" means, and how placeholders plus name linking would work, including
when the true counterpart is another unidentified or a missing author. (1) Shown on a live record
(W4404622635): the authorship exists with name and institution, the pointer to an author profile is empty.
(2) `author_coverage.py` now records which OpenAlex authorship each byline is aligned to (`oa_idx`; per-article
outputs byte-identical). New `corpus_statistics/name_linking_test.py`: name-only and corroborated (shared
OpenAlex institution or identified co-author on another article) linking, tested by hiding the identity of
identified bylines. People on 2+ articles: corroborated 84.6% correct, 0.4% wrong (name only 81.4% / 0.2%).
People on 1 article: corroborated links 3.6% of them (name only 6.5%); with OpenAlex identities as truth these
count as false merges, but many are OpenAlex's own profile splits: only 96 of the 4,052 join records with
different publisher ORCIDs, so the true false-merge rate lies between about 0.1% and 3.6%. Applied to the 8,361
unidentified bylines: 893 corroborated links to identified people; 338 of 385 same-name unidentified bylines
have a corroborated partner. A first run of the ORCID check lost its output (its script file had been
truncated by a killed shell command); rerun from a file written afresh, then folded into the tracked script.
Documented in CORPUS_STATISTICS.md §9.6. [LOG]

**RL-136 · 2026-10-12 · CORPUS-STATS · CODE-CHANGE + OUTPUT + DOC · LIVE**
Owner: drop the term "identified" (name identifier and source instead); asked whether bylines come from texts or
metadata; asked to extend the coverage table with PMC/PubMed/MEDLINE/Entrez author identifiers and to add a table
on authors rather than papers. Checked (cached data, seconds): PubMed records carry one author identifier type,
ORCID from the publisher (58,702 author entries); NLM assigns none of its own; PMC article headers carry ORCID
links only; ROR/GRID/ISNI/Ringgold occur only on affiliations. Bylines come from PubMed metadata (OpenAlex
metadata for the 38 papers without a PMID), not from article texts. `author_coverage_scopes.py` now prints
table 1 (bylines and papers, ORCID by source: PubMed 33.4%, PubMed or OpenAlex profile 77.7%, OpenAlex author ID
93.5%, either 95.2% of bylines in all papers) and table 2 (authors = distinct people, bylines grouped by shared
OpenAlex author ID or ORCID, bylines with neither one person each: 141,947 authors in all papers; OpenAlex author
ID known for 92.3%, PubMed ORCID 34.1%, any ORCID 73.6%, either 94.1%). Scopes barely differ. Documented in
CORPUS_STATISTICS.md §9.7 with a terminology note. [LOG]

**RL-137 · 2026-10-12 · CORPUS-STATS · CODE (new) + OUTPUT + DOC · LIVE**
Owner: % of unique authors (not byline instances) with an affiliation stated by PMC/PubMed/MEDLINE/Entrez and
by OpenAlex, for all authors and for authors with an OpenAlex ID or ORCID known, affiliation at publication
only (no profile/current affiliation). New `corpus_statistics/author_affiliation_coverage.py`, read-only on
already-cached data (pubmed_authors.json, openalex_works.json, bylines_refresh.jsonl's oa_idx to the exact
aligned authorship). Author = §9.3's grouping; credited from any one of an author's papers. Result: near-
universal. All authors (141,777): PubMed 99.7%, OpenAlex 99.4%, either 99.9%. Authors with an OpenAlex ID or
ORCID known (133,416): PubMed 99.7%, OpenAlex 99.7%, either 99.9%. Checked at the byline-instance level so
the author-level aggregation is not misleading: only 678 of 175,502 bylines (0.39%) lack PubMed affiliation
text; among the 8,361 authors with no OpenAlex ID/ORCID (one paper each), 99.6% still have a PubMed
affiliation and 94.6% an OpenAlex one. Flagged: text coverage is not institution-normalisation — that is the
next step before author-affiliation ties can be built. Documented in CORPUS_STATISTICS.md §9.8. [LOG]

**RL-138 · 2026-10-12 · CORPUS-STATS · CODE (new) + OUTPUT + DOC · LIVE**
Owner: known share of authors with >1 corpus paper, by year and in total. New
`corpus_statistics/author_repeat_share.py`, read-only on cached data. Computable only for the 133,416
authors with an OpenAlex ID or ORCID known (§9.3). In total: 14.0% (18,694) have >1 paper; 86.0% have
exactly 1, 9.4% 2, 2.4% 3, 0.9% 4, 1.2% 5+. By year (an author counted in every year they have a paper;
% of that year's authors with >1 paper anywhere in the corpus): falls from 38-44% in 2019-2022 to 17.3% in
2026. Flagged as right-censoring, not a real decline: a 2019 author has had seven more years for a second
paper to appear than a 2026 author has. Documented in CORPUS_STATISTICS.md §9.9. [LOG]

**RL-139 · 2026-10-12 · CORPUS-STATS · AUDIT (read-only) · LIVE**
Owner, two clarifications on RL-138. (1) Earliest corpus year: confirmed 2019 is genuine, not a dropped date
range — OpenAlex and PubMed dates agree (17 vs 14 papers in 2019, full 28,029 working corpus) and R1's PMC
query has no date filter; the floor is organic (BERT/GPT-1 are 2018). (2) Why by-year %s (17-44%) exceed the
14.0% total: the two are different quantities, not inconsistent. The total counts each of 133,416 authors
once; each by-year row counts a multi-paper author once per year they published in. 13,401 of 18,694
multi-paper authors (71.7%) span 2+ distinct years (avg 1.91), giving 150,345 (author, year) slots from
133,416 people; multi-paper authors are 23.7% of all slots, matching the observed by-year range. Both
clarifications added as a dated note to CORPUS_STATISTICS.md §9.9, no committed-figure correction needed
(RL-138's numbers were right; only the "shouldn't these be comparable" interpretation needed addressing). [LOG]

**RL-140 · 2026-10-12 · CORPUS-STATS · AUDIT (read-only) + CODE (new) + OUTPUT + DOC · LIVE**
Owner: (1) earliest year in the toy corpus, as a cross-check on RL-139's 2019 floor; (2) a table of articles
by count of authors missing both an OpenAlex ID and an ORCID (0..5, 6+), and a distribution/graph of the
missing SHARE of an article's own authors. (1) Toy corpus (`tensor_data_staging/toy_large/
corpus_article_metadata.csv`, 123 articles, built independently) also starts at 2019 (9 articles), none
earlier — a second confirmation the 2019 floor is real. (2) New `corpus_statistics/author_id_missing_chart.py`
(dataviz skill loaded first; single-series bar chart, blue #2a78d6, no legend needed). Full working corpus,
28,029 articles: 80.7% have every author's OpenAlex ID or ORCID known, 13.7% are missing exactly one author,
tapering to 0.4% missing 6 or more. By missing SHARE of an article's own authors: 80.7% at 0%, long right
tail (2.7% in 1-9%, down to 0.1-0.4% in the 70%+ bins); mean 4.6%, median 0%. A first version of the chart
had a bin-boundary bug (the "1-9%" bin's lower edge included the exact-zero articles already counted in "0%",
inflating it from 744 to 23,367) and a title/subtitle overlap; both caught by looking at the rendered image
before using it, fixed, re-verified against an assert that every article falls in exactly one bin.
Documented in CORPUS_STATISTICS.md §9.9 (toy-corpus note) and §9.10. [LOG]

**RL-141 · 2026-10-12 · CORPUS-STATS · AUDIT (read-only) · LIVE**
Owner: of the authors with no OpenAlex ID and no ORCID known, what share also lack affiliation from both
PMC/PubMed/MEDLINE/Entrez and OpenAlex? Read-only on cached data (bylines_refresh.jsonl, openalex_works.json,
pubmed_authors.json), extended to include the 38 no-PMID articles' OpenAlex-only bylines (full 28,029-article
scope). Of 8,374: 99.4% have a PubMed affiliation, 94.7% an OpenAlex one, 99.9% either. **Lacking both: 11
(0.13%).** Read by hand: 4 are PubMed parsing a study-group name as a personal author (no forename, no
CollectiveName tag); the other 7 are real named individuals whose affiliation this script's two sources
both miss for this paper. Added as a follow-up note to CORPUS_STATISTICS.md §9.8. [LOG]

**RL-142 · 2026-10-12 · CORPUS-STATS · AUDIT (read-only) + CORRECTION of RL-139 · LIVE**
A stale background `find` (started during RL-139, abandoned when PIPELINE.md's summary seemed to answer the
question) completed and surfaced the real `query_pmc_entrez.py` (`/mnt/hum01-rds/Basov/p91688di/`), not
previously read directly. RL-139's "R1's PMC query has no date filter at all" was imprecise: the script
slices its esearch by month from January 2015 (pagination against Entrez's result cap), and
`pmc_metadata_log.txt` shows this genuinely found 183 PMCIDs from 2015-2018. Traced all 183 through
`target_metadata.json` -> `article_whitelist.txt` (148) -> `focal_sentences_v2.jsonl` (26) ->
`g3_scope_exclusions/scope_exclusions.csv`: all 26 that reached the 34,662-article G2 corpus were excluded
there as homonyms/off-topic (confirmed by title: "Logic Learning Machine", "Power Transformer Tank
Deformation", "biobridge", "lipid-lowering medication" — the documented §6 item 6 homonym list). Zero of the
183 reached the 28,029 working corpus. Conclusion unchanged and better evidenced (every pre-2019 candidate,
not just "none found"); the mechanism stated in RL-139 was wrong and is corrected here per standing
convention, not silently edited. CORPUS_STATISTICS.md §9.9's note updated in place. [LOG]

**RL-143 · 2026-10-16 · CORPUS-STATS · AUDIT (read-only) · LIVE**
Owner: measure entity persistence between time slices (overall and per facet; with and without the author facet;
consecutive years and the slices 2019–22 / 2023–24 / 2025–26; both year definitions) to choose the temporal design
(ticket 107). New `corpus_statistics/entity_persistence.py` and, on the owner's follow-up request, the distinctiveness
check `entity_persistence_weighted.py` (idf on T2 alone; multi-word only). Read-only on G3 v1 output and the cached
PubMed/OpenAlex/byline data; 663,779 G3 units of the 28,029 working-corpus articles; ~2 min each, 3 GB peak. Outputs in
`diagnostics/author_coverage/entity_persistence*.json` (diagnostics are not tracked). Results and definitions:
CORPUS_STATISTICS.md §9.11. Two quick read-only checks done alongside, reported there: what the top persisting
hyperedges are, and the share of single-word child hyperedges by kind. [LOG]

**RL-144 · 2026-10-16 · DOC · DESIGN (ticket 107) · LIVE**
Temporal design comparison recorded in `plans/ticket107-m1-chunk12v3-design.md` §7.3 (independent per-slice fits with
step-by-step tracking vs a second factorisation over all slices; assumptions, choice of the number of communities,
trade-offs, mechanisms that would no longer fit). Owner (2026-10-16): option 2 (tracking) fits the article's
assumptions and goals better. [LOG]

**RL-145 · 2026-10-17 · CORPUS-STATS · AUDIT (read-only) · LIVE**
Owner: coverage of publication-process dates by year, and which year definition each analysis used. New
`corpus_statistics/publication_dates.py` (read-only, PMC headers + PubMed + OpenAlex). Coverage: received 87%, accepted
95%, electronic publication 99%, print 87-100%; no year poorly covered. OpenAlex year = e-publication year for 98.5%;
received date falls in the previous year for 41%. Analyses used OpenAlex year except §9.3's by-year byline table
(PubMed electronic-else-print; 97.9% agreement). CORPUS_STATISTICS.md §9.12. [LOG]

**RL-146 · 2026-10-17 · DOC · DESIGN (ticket 107) · LIVE**
Design doc §7.4: owner decides to test option 2 and option 2 with temporal smoothing of the previous slice (γ);
OpenAlex year proposed as the year definition; production/visibility-date reasoning recorded but not used now;
slice-boundary sensitivity noted. [LOG]

**RL-147 · 2026-10-19 · CORPUS-STATS · AUDIT + DATA PREP (trial, ticket 107 P1) · LIVE**
Owner-approved P1 checks on the trial slices (2020: 91 articles; 2021: 372, incl. 5 no-PMID articles checked by
OpenAlex type and text). `trial_p1_checks.py` (scope, coverage, journals, G3 invariants: 0 violations; 9 repeated
hyperedges in a sentence, genuine, counted twice per owner). `name_linking_checks.py` (linking among unlinked bylines:
precision 0.85-0.94, recall 0.88-0.92; name-key variants: current key kept). `pmc_vs_pubmed_authors.py` (97.3% of PubMed
authors in the PMC header; PubMed list cleaner). `trial_institution_lineage.py` (OpenAlex institutions fetch, 817,
cached; lineage is a sorted set of ancestors with multiple parents and registry errors) and
`institution_review_trial.py` → `institution_review_trial.csv` (option 4: nearest university parent + hand review,
108 cases, 35 merged). `g3_trial_sample.py` → `g3_trial_sample/sample_30.md`, `reading_notes.md` (7 points).
Details: ticket 107 design doc §8.3. [LOG]

**RL-148 · 2026-10-19 · CORPUS-STATS · AUDIT + DATA PREP (trial, ticket 107 P1 follow-ups) · LIVE**
Author linking applied to the 74 trial bylines without an ID (`author_links_trial.py` → `author_links_trial.csv`:
23 linked, 2 ambiguous, 49 unlinked). Read-only investigations on the trial G3 output: focal-term occurrences typed
`/en` (1.7%; hyphenated model names, other spellings, partly listed lists); numbers and special characters (plain-text
values kept; leaks: ligatures, bracket-glued words, formula fragments, footnote markers, one caption);
`REFnnnnnn` tokens confirmed as global cited-work IDs; one parser error; lone-modifier cousins explained by the
focal-atom rule. Ticket 107 design doc §8.3. [LOG]

**RL-149 · 2026-10-19 · G3 · CODE + CHECK (D4.1 formatting remnants) + AUDIT (D2 focal-term gaps, D5 parse) · LIVE**
Host incline33, `tensor_env` with `PYTHONPATH=$HOME/np1_for_spacy`. Owner (ticket 107 P1): D4.1 approved as proposed,
figure-panel caption dropped. `g3_v2/g3_curation_v2.py` (sha256 `43ae81d2c33a`, was `b3eadb6d385c`): `tidy_word` in
`clean_root` (ligatures, quotes, glued brackets, formula/table debris), `Ctx.citation_numbers` (flattened superscript
citations), `PANEL_LEGEND` (lower-case panel legends as non-prose), clitic main verbs → be/have/will/would (also
straight clitics, previously dropped by the stop list against decision g1). Rules and their measurement:
G3_POSTPROCESSING.md §6 item 9; scripts `g3_v2/d41/`. New hard set `g3_v2/hard/hard_d41.json` (sha256 `c666b54db5dd`)
12/12; all sets 187/200 (13 known failures); self-test 54/54; shards 0 and 20 in full vs the G3 v1 production output: 0
problems, parents 16,523 → 16,522 / 17,130 → 17,134, cousins 47,077 → 47,079 / 49,224 → 49,221, every change of a known
kind. Not run on the corpus: the production rerun waits for the D2 decision, so that G3 runs once.
D2 audit (read-only, `corpus_statistics/focal_gap_scan.py`, `focal_gap_classify.py`, over the cleaned region files of
the whitelist, P2's input): tokens with a model-family name not accepted by `focal_terms.py`: spellings of listed terms
(hyphen prefix 11,916 occurrences, version glued 2,758, plurals 1,194, other case 5,803 incl. noise, checkpoint names
3,073, "language-model" 480); a pattern bug: GENERIC "Llama" `L[Ll]a[Mm]a` misses "LLaMA" (2,403); model names not on the
list (DistilBERT, ClinicalBERT, scGPT, MedGemma, ...) 46,991 in 5,180 articles. New articles: a few dozen at most; new
focal lines in corpus articles: about 9,000 (listed terms) and 21,000 more (unlisted names). G2's hyphen rule already
kept listed names apart (no re-parse for them). ID safety: sentence ids are positional; P7's REF numbering (sorted over
all works) and P6's focal-antecedent preference would change existing texts and hashes in a full rerun, so an
incremental route is proposed (existing ids/hashes frozen). Owner decisions pending. D5: the misattached focal term
(PMC9166894.r1.L288.S6.U1) comes from spaCy's dependency parse (`en_core_web_trf`: "models" read as the verb of
"method", "produce" a subject-less second clause), carried over by graphbrain; spacing the dashes does not change it;
brackets in place of the dashes give the correct parse (not applied). D6: the rule "focal atoms are left out of the
cousins" comes unchanged from the toy 7.5 script; no reason is recorded anywhere. [LOG]

**RL-150 · 2026-10-19 · G3 · CODE (D4.1 follow-up) + MEASUREMENT (D6) · LIVE**
Owner asked whether legitimate citations with apostrophes were removed. Checked on every atom of the G3 v1 output with an
apostrophe (`g3_v2/d41/d41_collect.py`, then the patched `clean_root`): `REFnnnnnn` tokens untouched; names in
narrative citations kept and normalised (O’Connor → o'connor, D’Souza, Dell’Acqua, O'Brien); a possessive "'s" goes (20
occurrences: Alzheimer’s → alzheimer, Cohen's → cohen), as spaCy already does with straight "'s". Gap found and fixed: a
citation number glued after a possessive ("Hsu’s22", "PubMed’s43", "Sachdeva’s39") is now removed with it → hsu,
pubmed, sachdeva. `g3_v2/g3_curation_v2.py` sha256 `87b71a939244`; self-test 54/54, hard 187/200.
D6 measurement on the G3 v1 output: 816,075 parents in 664,725 units are 776,657 distinct clauses — 39,418 parents
(4.8%, in 37,572 units) repeat a clause that already has a parent, with the focal role moved to another argument ("GPT-4
outperformed BERT" gives two parents); 99,507 units (15%) hold 2+ different focal clauses; focal atoms removed from
cousins 138,036 times (a focal clause appears again as a cousin of the other parent, stripped: "fine_tuning the
pretrained language model BERT" → cousins `fine tune`, `pretrained`). Owner: a clause containing a focal term is by
definition not a cousin; a parent can hold several focal hyperedges; the rule should change types, not remove words.
Proposal (sentence-centric) to the owner, not implemented. [LOG]

**RL-151 · 2026-10-19 · G3 · CODE + CHECK (failed hard cases B06/A12) + AUDIT (curly apostrophe parses; D2 group 4) · LIVE**
Host incline33. Owner: B06 and A12 should not fail (the verb "did" and the compound predicate "was evaluated" are visible);
find the stage, fix if feasible, otherwise estimate the frequency. Both sentences were run through G2's own
`process_sentence` and then G3 (`g3_v2/d41/g2g3.py`).
- **A12** ("GPT-4 as well as BERT was evaluated on the exam"): a test-harness artefact. graphbrain's default splitter cuts
  the sentence after "BERT"; `run_hard.py` took that first piece, while G2 rejects the cut (not a sentence end) and
  re-parses, after which G3 gives `(parent (dummy_sibling be evaluate) (focal_he bert gpt_4) (sibling_he exam))`. Fixed in
  the harness: `run_hard.py` (sha256 `8b28758d27cd`) parses with G2's `parse_piece`; new cache `hard/parsed_cache_g2.json`
  (`parsed_cache.json` kept as the record of the earlier runs).
- **B06** ("Not only did GPT-4 pass the exam, but it also outperformed the residents"): a G3 error. The G2 parse puts the
  inverted auxiliary with the subject, `(did/Mv gpt-4)`, inside the clause of "pass"; G3 took that pair as the governing
  clause (innermost clause with a predicate-like head), dropped "did" as an auxiliary, found an empty verb group and gave
  the unit no parent. Fixed: `aux_only_head` — a head made only of auxiliaries (be/have/do typed Mv) is not a governing
  clause; the search moves to the next clause out. `g3_v2/g3_curation_v2.py` sha256 `c8b46c840f74`. B06's expectation
  updated to the decided option 2 (owner 2026-10-09: paired not-only/but-also dropped), as B01/B02 were
  (`hard/hard_but_v2.json` sha256 `46e3f15572ee`). Self-test 54/54; hard cases 189/200 (11 failures, explained to the owner:
  2 parser limits, 1 coordinated verbs, 8 cosmetic or by decision). Shards 0 and 20: 0 problems; corpus counter
  `focal_path_empty_verb_group` 1,419 occurrences in the G3 v1 reports; in shard 0 the fix resolves 5 of 40.
- **Remaining empty verb groups, found while checking the 35 left in shard 0:** chiefly a G2 (spaCy) error — after a
  plural, a curly apostrophe ("LLMs’ responses", "physicians’ attitudes", "models’ clinical potential") is often tagged as
  the clause's verb (`’/P`), which wrecks the parse; with a straight apostrophe the same sentences parse correctly
  (possessive builder) and G3 gives the right parents (tested on 3 sentences). In G2 v3: 880 units (in 692 articles) have
  a quote mark parsed as a verb, 855 of them with a plural possessive "s’"; 13,326 units contain "s’"; 59,566 of 702,948
  focal sentences contain a curly apostrophe after a letter. Not fixable in G3; proposed for the incremental G2 step:
  write curly apostrophes as straight before parsing and re-parse the sentences that contain one (`g3_v2/d41/apos.py`).
D2 group 4 draft (owner: only research articles, historical articles and reviews count): rule `focal_group4_rule.py`
(case-sensitive family spelling glued to other letters, e.g. DistilBERT, scGPT, MedGemma; lower-case checkpoint names of
accepted models; exclusions: tools — BERTopic, BERTScore, KeyBERT, GPTZero, ZeroGPT, DetectGPT, SelfCheckGPT, Ollama,
LlamaIndex, llama.cpp, GPTQ, AutoGPT, MetaGPT, HuggingGPT, ShareGPT, BertViz; code identifiers; URLs and Hugging Face
organisations; look-alikes — ANGPT* and SGPT genes or enzymes, BARD1, Luria-Bertani, GeminiSEM, CIBERSORTx misspelt, Palm2K
polymers, an X-ray device, a survey variable). In allowed-type articles: 4,932 + 98 forms accepted (47,000 occurrences),
78 tool forms, 38 excluded, 136 citation-glued forms (BERT21 = BERT + citation 21, group 1), 1,717 noise forms (Hilbert,
Robert, puberty, palmitate ...). Precision on 150 random accepted occurrences read in context: 4 clear false positives
(a code class, a device, a variable, a polymer; all now excluded) and 1 borderline (GPTZip), about 97%. Candidate new
articles (whitelist, no focal sentence today, a missed model of groups 1–4): 50 (scripts `focal_group4_forms.py`,
`focal_group4_new_articles.py`); types not cached, to be fetched and each article reviewed after the matcher is final.
Type note: "Clinical trial / protocol" (218 G3-valid articles, including trial reports) is left out by the owner's list;
raised with the owner. [LOG]

**RL-152 · 2026-10-19 · G2 · TEST (curly apostrophe normalisation, not applied) · LIVE**
Owner: test before committing to any re-parse — does the fix do its job, does it introduce problems. `g3_v2/d41/apos_test.py`
(host incline33): each sentence parsed twice with the current G2 code (`process_sentence`), as written and with every
U+2019 after a letter or digit written as "'", both through the current G3 (`c8b46c840f74`); parents compared.
- Broken group (all 876 sentences whose G2 v3 parse has a quote mark typed as a verb): quote-as-verb gone in 871; sentences
  without a parent 214 → 10; 304 gain parents, 322 same number with changed content, 246 identical, 4 fewer (mostly
  role-rotated duplicates collapsing; one loses part of a sibling).
- Control (400 random of the 58,306 other sentences with a curly apostrophe): 330 identical; 62 same number of parents with
  changed content — read 14: mostly better (the owner of a possessive joins its noun phrase: "students’ use of ChatGPT" →
  `student` in the focal hyperedge), some worse (a clause swallowed: "Cochran’s Q was not significant"; a quoted sibling
  lost); 5 gain a parent; 3 lose one ("ChatGPT 5.4’s 98% accuracy", "Reddit users’ … BioBERT", "the model’s … scores
  point to ChatGPT's suitability"), i.e. about 0.75%.
- 15 constructed hard cases (possessives, contractions, names, decades, single-quoted terms, quotations): 11 identical, 4
  changed, all for the better (a missing parent restored; possessive phrase joined; negation into the verb group; a quoted
  term parsed more fully, its closing quote still typed as a verb).
Conclusion offered to the owner: normalise and re-parse only the sentences whose G2 parse has a quote mark typed as a verb
(876), not all 59,566 with a curly apostrophe; atom identity is already unified in G3 (D4.1). Not applied. [LOG]

**RL-153 · 2026-10-19 · R1 · AUDIT (retrieval gap; read-only Entrez esearch) · LIVE**
Owner: retrieve the papers that name missed models and check whether they are already in the list. Found on the way: R1
(`query_pmc_entrez.py`, run 2026-09-23) never searched the bare names added to `focal_terms.py` on 2026-09-26 (BERT,
RoBERTa, GPT, Gemini, Bard, Llama, Mistral, PaLM, Gemma, "language model(s)"). `corpus_statistics/retrieval_gap_query.py`
(host incline33, NCBI API key from the environment): R1's filters ("open access"[filter], publication dates 2015-01 to
2026-09), [Title/Abstract]; three term sets — GEN (those 11 names), ALIAS (1,584 spellings of listed terms from the D2
scan), G4 (3,290 model names accepted by the draft group-4 rule); forms whose lower case is a name or word seen as noise
are left out, because PMC search ignores case. Articles found / not in R1's 46,241 targets: GEN 23,276 / 9,496; ALIAS
25,612 / 9,608; G4 8,515 / 1,462; union not in R1: 10,588 (1,092 of them only through ALIAS or G4). These are candidates
only: homonyms (Gemini, llamas, the enzyme GPT, n-gram language models) are expected among them, and the keep rule
(owner: at least one focal term of the new matcher in the plain text, as P2, plus the allowed types and the blacklist)
is applied after download. Output `LCS/retrieval_gap_20261019.json` (term lists and PMCIDs per set). Nothing downloaded;
owner to confirm. [LOG]

**RL-154 · 2026-10-19 · R1/R3 · CORPUS DATA (download started) + AUDIT (search fields) · LIVE**
Owner: fetch approved; OpenAlex key supplied in the dialogue (used from the environment only, never written to a file or
to git); document on git every change that affects the corpus; why title/abstract only? Search fields, checked by counts
(open access, 2015-01..2026-09): PMC translates R1's `[Text Word]` to `[Body - All Words]` (the body text, without the
abstract). So R1 selected by **body text for three phrases** ("large language model(s)", "Bidirectional encoder
representations from transformers", "Transformer model(s)") and by **title/abstract for every name** (ChatGPT, GPT-4,
BioBERT, ...). RL-153 mirrored the name rule (title/abstract); the owner had asked for the whole text. Counts by field:
ChatGPT title/abstract 5,652 vs body 65,145; BERT 1,871 vs 17,621; DistilBERT 100 vs 703; "large language model"
3,151 vs 15,035. A full-text gap search is running (`retrieval_gap_query.py`, now with a field argument and the set OLD
= R1's own names searched in the same field, for comparison).
Download (R3b): the 10,588 title/abstract candidates of RL-153 (`LCS/gap_pmcids_20261019_tiab.txt`) are needed under any
field choice, so their download has started on incline (the node reaches the public bucket; R2 also ran outside SLURM;
`sbatch` is not available on incline, a CSF wrapper is kept): `fullscale_pipeline/retrieval/fetch_gap_pmc.py` — R3's
method (`aws s3 cp --no-sign-request`, first version found) with bucket versions 1-9 instead of 1-4 (deviation D4), into
the separate folder `LCS/pure_text_corpus_gap/`; status `LCS/fetch_gap_status.tsv`, log `LCS/fetch_gap_20261019.log`. Nothing
joins the corpus before the keep rule (at least one focal term of the new matcher in the plain text, allowed types,
blacklist) is applied and recorded. [LOG]

**RL-155 · 2026-10-20 · R1/R3 · AUDIT + CORPUS DATA (full-text candidate search; download of the title/abstract set complete) · LIVE**
Owner: search the whole body text for candidate articles (systematic, miss no true positive); first the list of texts to
extract, filtered by article type, then the full texts and metadata of the rest. Host incline33.
- First full-text run (`corpus_statistics/retrieval_gap_query.py`, field `Body - All Words`, sets OLD/GEN/ALIAS/G4): 297,181
  articles not in R1 — inflated. Per-term body counts (`retrieval/gap_term_counts.py`, 5,066 count-only queries) showed
  why: (i) errors in the assistant's term lists — PMC search ignores case, so spellings such as "chatGPT", "PaLM", "Bert",
  "LLaMA" fold into bare names and "HuBERT+" / "ROBERT-a" into the names hubert / robert (8,039 / 6,022 hits); the group-4
  rule had accepted "Gemmatimonadetes" (a bacterial phylum) through "Gemma"; (ii) GUARDED R1 names are homonyms in body text
  (Claude 25,716, RITA 19,793, GROVER 7,868, KeAP 3,032); (iii) genuine high-volume terms (ChatGPT 65,145, "language
  model(s)" 27,316 / 35,371, LLM(s) ~19,000, BERT 17,621, GPT-4 10,408).
- Corrected run (`retrieval/gap_body_query.py`): body text and title/abstract, R1's filters; kept 4,978 terms (R1's PLAIN
  names and three body phrases, BERT / RoBERTa / "language model(s)", the cleaned ALIAS and G4 forms); left out 37:
  the GUARDED names and the GENERIC names that need article evidence (the matcher counts them only in an article that also
  has a PLAIN term, which these searches find anyway), and the case-folding collisions listed in the output. Found: body
  161,912, title/abstract 20,860; **not in R1: 116,783** (`LCS/gap_body_20261020.json`, list
  `LCS/gap_pmcids_20261020_body.txt`); 3,479 of them already downloaded, 113,304 to fetch. Known loss: real names such as
  GeminiPro, GeminiMol fall under the glued-Gemini exclusion (evidence names, found through PLAIN terms when they qualify).
- The download of the 10,588 title/abstract candidates (RL-154) is complete: 10,583 files, 5 not in the bucket (versions
  1-9). The status file shows a second, concurrent run of the download (rows "present" after "downloaded" for 7,914
  articles); it was not started from this session; files are unaffected (the script skips present files).
  `retrieval_gap_query.py` was also edited outside this session (NOEVID/EVID split, years); not committed by the assistant.
- Probe (`retrieval/gap_p0_probe.py`, read-only): P0's own region rule on the 10,583 downloaded articles with the
  **current** matcher: a focal term anywhere in the text in 2,299, inside the analysed regions in 2,112, only outside
  them in 187 (e.g. back-matter declarations). Most of the title/abstract candidates came through homonyms or through
  names the current matcher does not know; the new matcher (D2 groups 1-4) decides the real survival.
- Type eligibility of the 116,783 candidates running (`retrieval/gap_eligibility.py`: PMC esummary metadata, PubMed
  publication types; allowed: research article, historical article, reviews; no PMID → decided after download). [LOG]

**RL-156 · 2026-10-20 · R1/R3 · CORPUS DATA (type eligibility; download of the eligible candidates started) · LIVE**
`retrieval/gap_eligibility.py` on the 116,783 full-text candidates (RL-155): PMC esummary metadata (PMID, DOI, title,
journal, dates; cache `LCS/gap_esummary_cache.json`) and PubMed publication types (cache `LCS/gap_pubtypes_cache.json`),
classified with the categories of `article_types_valid.py`. Eligible (owner: research article, historical article, any
review): research article 90,027, narrative review 16,673, systematic / scoping review / meta-analysis 3,265, historical
article 132, type unknown — no PMID — 1,455 (kept, decided from the PMC header after download); total **111,552**. Not
eligible: editorial / letter / comment / news 2,694, clinical trial / protocol 1,997, other named type 202, dataset 152,
guideline 102, proceedings 84 (`LCS/gap_eligibility_20261020_body.tsv`, `LCS/gap_pmcids_20261020_body_eligible.txt`).
Download of the 108,168 eligible articles not yet present started on incline (`retrieval/fetch_gap_pmc.py`, now with a
workers argument, 16; method unchanged), into `LCS/pure_text_corpus_gap/`; log `LCS/fetch_gap_20261020.log`. RDS volume
7.7 TB free. [LOG]
*[RL-156, addendum: with the `aws` CLI started once per file the rate was about 104 files/min (about 17 h for the list);
the fetcher now reads the same bucket objects over their public HTTPS address (`https://pmc-oa-opendata.s3.amazonaws.com/
<PMCID>.<v>/<PMCID>.<v>.txt`, versions 1-9, first found; written via a `.part` file and renamed), about 2,100 files/min;
`FETCH_VIA=aws` restores the CLI. The interrupted run left no empty or partial files; present files are skipped.]* [LOG]

**RL-155 · 2026-10-20 · R1 · AUDIT + RULE CHANGE (corpus-extension candidates; read-only Entrez) · LIVE**
Owner (2026-10-19/20): the candidate search uses the full body text (plus title/abstract); types are checked before the
download; false positives and scale to be dealt with; every proposal must be elaborated. State at the start: the jobs of
RL-154 stopped when the session ended (download at 7,500/10,588, resumed and finished: 10,578 downloaded, 10 not in the
bucket; the body-text search lost with the session's scratch folder, rerun with its work files in `LCS/gap_audit/`).
1. Search fields, measured by counts (open access, 2015-01..2026-09): body-text hits of the bare names are dominated by
   homonyms, because PMC search ignores case: PaLM 67,699 (palm), GPT 39,671 (the enzyme), Gemini 37,088, Bard 12,239
   (C. R. Bard), BERT/RoBERTa ~300-380 per year in 2015-2017 (people named Bert, Roberta) before the models existed.
   Full body-text search over all sets: 297,324 articles not in R1, mostly through such homonyms.
2. Per-term counts (`retrieval_term_counts.py` → `term_counts.tsv`, 4,874 spellings and model names, body and
   title/abstract) located them: names containing an evidence-requiring family (GPT, Gemini, Bard, Llama, Mistral, PaLM,
   Gemma; e.g. "Med-PaLM" is searched as "palm") and spellings PMC reduces to words or names ("HuBERT+" → "hubert").
3. **Group-4 rule corrected** (`focal_group4_rule.py`): a title-case family name (Llama, Mistral, Gemma, Gemini) followed
   by more lower-case letters is a different word (Gemmatimonadetes, Geminiviridae, Geminin, Llamafile), except a plural
   "s" or a version "v" + digit (SynLlamas, Mistralv0.1); exclusions added: GPTMS (a silane), CSS-Palm (a tool); plural
   tool names excluded like the singular (BERTopics). On the corpus scan: 23 forms no longer accepted (the biology and
   tool words above; 2 glued typos "MedGemmathe", "Llamalast" lost), 4,911 accepted.
4. Search terms dropped (evidence rule and PMC's interpretation): 2,101 containing an evidence-requiring name; 40 that PMC turns
   into a search already run; 98 that PMC reads as a word or name; 23 no longer accepted; 144 duplicates; 2,468 kept.
   R1's guarded names that need article evidence (Claude, Grok, Galactica, GROVER, AGBT, KPGT, X-MOL, GO-PRO, Transmol,
   MOLGEN, MoMu, GIMLET, PMLM, KeAP, RITA, GPN, ENBED; 17) are likewise not searched on their own in the body text.
5. Release-date check (`retrieval_release_check.py` → `release_check.tsv`): a BERT-family name cannot appear before late
   2018, so hits in 2015-2018 are collisions. 54 of 2,468 kept terms have such hits (DR-BERT 199 before / 308 from 2019,
   GEBERT 157/773, BERTino 124/404, CyBERT 36/23, ...); flagged together with BERT, RoBERTa, "language model(s)".
6. Context condition for flagged terms (a context word in the body: transformer, language model, NLP, pretrained,
   fine-tuned, deep learning, neural network, machine learning, embedding, attention mechanism, tokeniser), recall on the
   current corpus (`retrieval_context_recall.py`; articles whose P2 terms include the term): BERT 6,732/6,733, RoBERTa
   1,383/1,383, "language model" 9,286/9,839 (94.4%, without the language-model words themselves as context). Caveat:
   the current corpus is LLM-centred by construction; recall among body-only candidates may be lower.
7. Candidate search running (`retrieval_candidates.py` → `candidates.json`): body text and title/abstract; version A =
   flagged terms plain, version B = flagged terms with the context condition; to be reported with type eligibility before
   any further download. [LOG]


**RL-157 · 2026-10-20 · P0–P2 (staging) + Stage B · CODE (focal_terms_v3) + CORPUS DATA (counts, then owner-approved drops) · LIVE**
Stage A: the original preprocessing applied to the downloaded gap corpus (`LCS/pure_text_corpus_gap/`, 118,590 files) in
a staging tree `LCS/gap_stage/` (`retrieval/gap_stage_a.py`: the stage scripts unchanged, their roots P/LCS redirected;
chained by `run_rest.sh`, `run_p2.sh`, `run_p2b.sh`, copies in `retrieval/`). Cohort 118,590 → P0 include 110,600 → whitelist
(allowed type, not preprint) 108,467 → P1/P1b/P1c 108,467 → P2 with **`focal_terms_v3.py`** (D2 groups 1–4; master copy
`PP/focal_terms_v3.py`, copy in `retrieval/`; v2 unchanged and still used by the existing pipeline).
- v3 bugs found from the outputs and fixed (P2 run three times; earlier outputs kept in `p2_run1_bug/`, `p2_run2/`):
  (1) v3 re-examined tokens v2 had *rejected* (it skipped only accepted spans), so "glutamyl pyruvic transaminase (GPT)"
  became a group-4 model name and then served as article evidence for v2's own GPT hits (1,843 of 28,378 articles); now
  every token v2 accepted or rejected is v2's, and bare listed names (GPT, Gemini, …, plurals) never enter as group 4.
  (2) after the Stage B hand check: all-capital GPT compounds (CGPT, GPTMS-t-SiO2, R-GPTS, HAE-ANGPT) and runs of 15+
  capitals (peptides) refused as group 4. Self-test 42/42.
- Final P2: 26,309 of 108,467 articles with a focal sentence (220,708 sentences, 0 errors).
Stage B (`retrieval/gap_stage_b.py`, outputs `gap_stage/stage_b/`; run1/run2 kept): article-level flags, also measured on
the current corpus. Focal sentences labelled AI-use statement (disclosure formula, negated use, or a use word with a
manuscript/figure/code task said of the authors, without research words) or focal; terms ambiguous (generic and guarded
names, LLM(s), ProGen, language/transformer model(s), GPT2, palm 2, glued GPT1-type) or strong. **F1** = every focal
sentence a statement; **F2** = only ambiguous terms and (no context word, or a confound marker and < 5 context words).
Gap: kept 15,632, F1 6,992, F2 3,685; current corpus (34,662): F1 758, F2 216. Hand checks (two rounds, new seeds after each
fix; samples in `stage_b/handcheck/`): flagged gap 59/60 correct, flagged current 36/40, kept gap 85/100 before the last
statement fix (380 gap + 34 current moved to F1 by it; spot check 26/30). By year: F1 is 2024–2026 (3,928 in 2026), F2
dominates before 2022 (1,049 of 1,459 in 2015–2019). [LOG]

**RL-158 · 2026-10-20 · Stage A/B · CORPUS DATA (drops, owner decision) · LIVE**
Owner: AI-use statements are not analysed; an article whose only focal words are in such statements is removed; articles
with no focal sentence in the body text are removed. F2: no action yet (owner asked for options first). Lists only, no
file deleted: `gap_stage/gap_removals_stage_ab.csv` (99,273 rows with reason: no_focal_sentence 82,158, structure 7,990,
ai_use_statement_only 6,992, preprint 1,994, type 139) and `gap_stage/gap_article_list_after_ab.txt` (19,317 = 15,632
kept + 3,685 F2 pending). Current corpus: `LCS/article_exclusions_stage_b.csv` (758 F1, format of `article_exclusions.csv`),
**not yet applied** to `article_whitelist.txt` (applying it reruns F4 and downstream; to be done with the incremental run).
Check: no F1 article has a focal term in its title (183 have AI in the title, e.g. AI in radiotherapy; AI is not a focal
term). Known residual: 1 F1 error in 20 current-corpus checks (a survey on AI in academic writing). [LOG]

**RL-159 · 2026-10-20 · Stage B · CODE (release-date rule, statement rule) + CORPUS DATA (drops) + MEASUREMENT (statement position) · LIVE**
- Venue: no remaining article (gap 18,478; current whitelist 39,299) has a repository or preprint server as its journal
  (esummary / R1 metadata); preprints were already removed by the header rule (gap 1,994).
- Release-date rule (owner), per term hit, applied before the flags: a named model's hit in an article published before
  the model's release year is removed (`RELEASE` in `gap_stage_b.py`; general terms such as "language model", LLM,
  "transformer model" exempt); a sentence left without a term is no longer focal; new flag **F0 prerelease_only**.
  Removed hits listed per sentence in `stage_b/stage_b_prerelease_hits.tsv` (gap 2,230 hits, current 25), also for
  articles that keep other terms. Sampled removals are all homonyms (ESM-2 = supplementary material, Llamas = a surname,
  Zeiss Gemini450 SEM, M-Palm/SwissPalm, Progen antibodies before 2020).
- Statement rule: "this study/research" no longer counts as a manuscript word for positive statements (it turned
  "the antibodies used in this study" into a statement); negated statements now need an object about the paper
  (submitted work, production, preparation, writing, this study, any aspect, images, study data); the looser negation
  ("not used to generate content or analyse data") counts only next to another statement in the same article.
  Runs 3–8 kept in `stage_b/run*/`.
- Final flags: gap kept 15,534, F2 2,944, F1 6,960, F0 871; current kept 33,666, F2 212, F1 781, F0 3.
- Drops (owner: no focal sentence, AI-use statement only, pre-release only): `gap_stage/gap_removals_stage_ab.csv`
  (no_focal_sentence 82,158, structure 7,990, ai_use_statement_only 6,960, preprint 1,994, prerelease_only 871, type 139)
  and `gap_stage/gap_article_list_after_ab.txt` (**18,478** = kept 15,534 + F2 2,944 pending); the RL-158 lists are kept in
  `gap_stage/lists_rl158/`. Current corpus: `LCS/article_exclusions_stage_b.csv` (781 F1 + 3 F0 = 784).
- **To do (owner, 2026-10-20): remove the current corpus's statement-only articles** (RL-158 counted 758; 781 + 3 F0
  with the final rules). They passed every stage so far: all are in P7 (`focal_sentences_v2.jsonl`, 826 sentences for
  the 758) and G3 (`g3_v1`: 737 valid, 17 excluded, 4 without a parent), and would enter M1. Apply by adding
  `article_exclusions_stage_b.csv` to F4 (whitelist) or to G3/M1 scope exclusions in the incremental run.
- Statement position (owner's idea; `retrieval/gap_statement_position.py`, `stage_b/position/statement_position.tsv`):
  for each statement sentence, the nearest heading, whether it is back matter / names AI use, whether an Introduction is
  above and a Results/Discussion/Conclusion heading below. Of the gap F1 statement sentences, 2,827 of 7,371 sit between
  an Introduction and a later body heading; their headings are mostly "Use of generative AI…", "Declaration of generative
  AI…" or Methods / Statistical analysis / Data analysis subsections. A sample of 30 under Methods-type headings: all 30
  genuine declarations (journals place the disclosure at the end of Methods). Position is therefore not a usable veto;
  an AI-use heading can serve as positive evidence. [LOG]

**RL-160 · 2026-10-20 · Stage B · CODE (hit-level homonym rules) + CORPUS DATA (drops) · LIVE**
Owner chose option B for F2 (rules first, then Haiku agents for clear cases, hard ones to Sonnet or the assistant; no
agents spawned yet). Deterministic hit-level rules added to `gap_stage_b.py`, applied with the release-date rule; a hit is
removed with a named reason (`stage_b/stage_b_rejected_hits.tsv`), and F0 is renamed **hits_rejected** (all hits removed):
- abbreviation definitions: "long form (LLM/GPT/BERT)" counts only if the initials of its last words spell the
  abbreviation; an expansion with "language … model" / "generative pre-train" is the LM sense; LLM/GPT hits are rejected
  in an article that defines the abbreviation only otherwise (lipid-lowering medications, Logic Learning Machine,
  Grooved Pegboard Test, glutamic pyruvic transaminase) and never mentions "large language model";
- sentence patterns: ProGen written otherwise than "ProGen" without a protein-generation or language-model cue (the
  supplier), Gemini + instrument (Zeiss Gemini SEM, Gemini 180 monochromator), Geant4 physics lists (QGSP_BERT_HP),
  transformer with electrical words and no machine-learning cue, linguistic "language model", GPT enzyme words,
  ESM-2 in climate-model or electronic-supplementary contexts, palm domains, explicit LLM other senses (LLM-1xx
  explosives, lean mass, lipid-lowering, Rulex);
- no sentence rule applies when the sentence itself has a language-model cue (prompt, token, embedding, fine-tuned,
  ChatGPT, GPT-n, …).
Verification (runs 9–13 kept in `stage_b/run*/`): each round sampled rejected hits inside *kept* articles (where a wrong
rejection costs good material) and F0 articles; errors found and fixed in turn: loose definitions ("an advanced …
model (LLM)"), self-cueing patterns, "LLM-70B" and case ids "LLM-009", the protein model ESM-2 near "Supplementary
Table", ProGen written "Progen" in model sentences, "serum" in a clinical LLM paper. Final round: 40 of 40 rejections in
kept articles and 20 of 20 F0 articles judged correct after the last fixes (5 errors of that round fixed and re-tested).
Final flags: gap kept 15,378, F2 1,325, F0 2,639, F1 6,967; current kept 33,648, F2 127, F0 104, F1 783. Rejected hits
inside kept articles (false focal sentences in otherwise genuine articles): gap 463 in 85 articles, current 255 in 40
(to be removed from the sentence sets in the incremental run).
Lists rebuilt (F0 and F1 dropped): `gap_stage/gap_removals_stage_ab.csv`, `gap_stage/gap_article_list_after_ab.txt`
(**16,703** = 15,378 kept + 1,325 F2 pending the manual check), `LCS/article_exclusions_stage_b.csv` (current: 783 F1 +
104 F0 = 887, not yet applied). Note on reader excerpts: P2 blocks already merge touching windows (± 1 sentence). [LOG]

**RL-161 · 2026-10-21 · Stage B · CODE (reader excerpts, scoring) + GOLD LABELS (calibration batch) · LIVE**
Manual check of F2, option B (owner): readers judge excerpts, not full articles (median raw article ~60 KB ≈ 15k tokens;
excerpt ≈ 600 tokens). `retrieval/gap_f2_excerpts.py` writes a batch as plain text plus a JSON index
(`gap_stage/stage_b/manual/`): title, journal, year; abstract (the text after the PMC header block up to the
Introduction, first 150 words; separator lines may carry a stray control byte) and keywords; every P2 block (touching
±1-sentence windows already merged by P2) whose non-statement focal sentences hold a surviving ambiguous hit, the hit
marked ⟦…⟧, with its section heading; the whole-text context-word count and the article's own LLM/GPT/BERT expansions;
one question per (article, term), plural forms merged, term-specific wording (transformer = the machine-learning
architecture). Rubric `manual/RUBRIC.md` (verdicts yes / no / statement / unsure with reason codes; neural language
models incl. protein/chemical LMs count, linguistic/cognitive, programming-language and n-gram "language models" do
not, as in the v2 matcher's homonym rule). `retrieval/gap_f2_score.py` scores a reader's JSONL against gold labels.
Articles judged so far by the assistant: 400 in the two formal hand-check rounds (labels of the 200 flagged ones in
`handcheck/judgements_r1_r2_flagged.csv`; only 32 of the 400 are still F2 after RL-160). Calibration batch `calib_v1`:
115 articles, 129 questions (the 32 + 53 new F2 + 15 current F2 + 15 positive controls: kept articles whose terms are
all ambiguous); gold labels by the assistant (`calib_v1_gold.json`): no 91, yes 34, statement 2, unsure 2. Not yet
given to any reader agent (owner approval pending). [LOG]

**RL-162 · 2026-10-21 · Stage B · MANUAL CHECK (Haiku readers + assistant) · LIVE**
Calibration (`calib_v1`, one Haiku agent, pinned model, read-only except its output file; 162k tokens, 2 min):
decisive agreement with the assistant's gold labels 123/123; 2 gold-yes passing mentions answered unsure; both AI-use
statements and both gold-unsure cases matched. Excerpt fixes after it (no rule change): passages chosen so every asked
term is shown; long passages cut to ±250-character windows around every mark (4 of 129 questions had no visible mark).
Full run: 12 batches of ~113 articles (1,352 F2 articles not in the calibration set, 1,443 questions; 8 questions still
without a visible mark). 10 Haiku agents ran (≈155–163k tokens each, ≈1.6M in total); **batches 10 and 11 (226
articles, 240 questions) were blocked at launch by the auto-mode classifier and are not done** (files ready in
`manual/`). Outputs `manual/f2_bNN_haiku.jsonl`: 1,203/1,203 answered, no format errors; no 956, yes 167, statement 27,
unsure 53. Assistant spot check of 60 random Haiku decisions (30 yes, 30 no): 60/60 correct. The 53 unsure decided by
the assistant (`manual/assistant_unsure_review.json`): 16 yes, 5 no, 32 **computational language model of unspecified
type** (BCI spellers, speech decoding, typing, psycholinguistic surprisal; neural vs n-gram not stated) — owner to
decide whether this class counts as focal. Per-term verdicts so far: `manual/f2_decisions_partial.tsv` (calibration
articles from the gold labels). Article outcome (keep if any term is focal; drop if all terms are other-sense or AI-use
statements), 1,226 of 1,452 F2 articles decided: gap keep 185 / drop 927 (22 of them statement-only), current keep 32 /
drop 82 (5 statement-only); if the unspecified class does not count, gap keep 153. Not yet applied to any list. [LOG]

**RL-163 · 2026-10-21 · Stage B · MANUAL CHECK complete + CORPUS DATA (F2 drops) · LIVE**
Batches 10 and 11 relaunched (owner) and done (Haiku; 151k and 162k tokens); batch 11 skipped 2 questions, decided by the
assistant. Owner rule (2026-10-21): the focal concept is the **neural** language model; a computational language model
whose neural nature the text does not show is not focal. The assistant's second look at the 34 "computational, type
unspecified" cases (full marked passages, title, context-word count): 1 shows a neural model (Markov vs RNN language
models), 33 not (BCI spellers, speech decoders, HMM/Dasher typing, bigram or unspecified surprisal, distributional
models, UDPipe, an OpenAlex topic label); batches 10/11 unsure: 6 decided (MacWhisper = Whisper, a neural model, kept;
ASR, P300, GloVe, word-based and surprisal models not). Decisions in `manual/assistant_unsure_review.json`.
Final per-term verdicts `manual/f2_decisions_final.tsv` (1,382 Haiku, 61 assistant, 109 calibration gold) and article
outcomes `manual/f2_article_outcomes.tsv` (keep if any term is focal): gap keep 185, drop 1,111 other sense + 29
statement-only; current keep 34, drop 87 + 6. Spot checks of Haiku decisions: 60/60 (batches 1–9, 12) and 16/16
(batches 10–11). Total Haiku cost ≈ 2.1M tokens (calibration 162k + 12 batches ≈ 1.9M).
Lists (RL-160 versions kept in `gap_stage/lists_rl160/`): `gap_article_list_after_ab.txt` **15,563** articles (reasons
of all 103,027 removals in `gap_removals_stage_ab.csv`: no focal sentence 82,158, structure 7,990, AI-use statement
only 6,996, hits rejected 2,639, preprint 1,994, F2 other sense 1,111, type 139); current-corpus exclusions
`LCS/article_exclusions_stage_b.csv` **980** (AI-use statement only 789, hits rejected 104, F2 other sense 87), still to be
applied in the incremental run together with the 255 rejected hits inside kept current articles. [LOG]

**RL-164 · 2026-10-21 · Stage A/B · DOCUMENTATION · LIVE**
Method written up in `fullscale_pipeline/retrieval/STAGE_AB_METHOD.md` (rules, owner decisions, manual-check protocol, the exact reader prompts, agent type and model as recorded — `claude-haiku-5-5`, no effort level set — and per-run token use). Lists on git in `retrieval/stage_b_lists/`: `dropped_no_focal_terms_left.csv` (F0 all hits rejected: new 2,639, current 104; F2 other sense: new 1,111, current 87; each with the rejected hits or term verdicts), `dropped_ai_use_statement_only.csv` (new 6,996, current 789), `dropped_no_focal_sentence_p2_gap.txt` (82,158), `kept_new_corpus_after_stage_ab.txt` (15,563). Owner: 2026 articles are kept for now. [LOG]

**RL-165 · 2026-10-21 · incremental run, steps 1–3 prepared · CORPUS DATA + CODE · LIVE**
Plan: `fullscale_pipeline/INCREMENTAL_RUN.md`. Corpus by year (new 15,563 + current remaining 33,682 = 49,245; new share
96–100% before 2019, 49% in 2022, 25% in 2025, 33% in 2026) reported to the owner.
Step 1: P2 with `focal_terms_v3.py` on the current corpus → `LCS/p2_v3_current/` (existing P2 untouched): 34,777 articles
with a focal sentence (v2: 34,662), 1,358,202 sentences, 0 errors, 652 s.
Step 2: `retrieval/inc_prepare.py` → `LCS/inc_run/`: every P2 v3 record cleaned with the Stage B hit rules, the F2
per-term verdicts and the AI-use statement labels (a statement sentence or one left without a term is un-flagged; ids
and hashes unchanged). Un-flagged: statements 5,131 current / 1,117 new; no term left 250 / 383; hits removed by the
homonym rules 677, by release date 49. Current articles: unchanged 26,034, removals only 2,178 (drop list
`drop_sids_current.tsv`), additions 5,470, new under v3 102 (101 kept after Stage B's article screen; PMC4750035, GPN the
reagent, excluded), no focal sentence left 13. Additions come mostly from group-4 names (3,797 articles; sample of 20
added names 19 genuine — scGPT, UKBioBERT, BioMistral-7b, polyBERT …; 1 homonym, "BERTH", an evapotranspiration product,
to add to the exclusions) and hyphen-prefix names (1,274 articles).
Step 3 prepared: `retrieval/inc_p6.py` (wrapper: P6 v2 unchanged, paths pointed at the unit, v3 matcher) and
`pmc_preprocessing/submit_inc_p6.sh` (copy in `retrieval/`). Inputs: `inc_run/p6_new_in/` 15,563 articles,
`inc_run/p6_cur_in/` 5,571. Local trial (2 articles per unit): all status ok, 20–110 s per article. Waiting for the owner
to submit the CSF arrays. [LOG]

**RL-166 · 2026-10-21 · incremental run, step 4 prepared and tested · CODE · LIVE**
`retrieval/inc_p7.py`: P7 (`focal_citations_v2.py`, unchanged) run once on the combined corpus in a staging folder, then its works mapped back to the existing REF ids (a work with tokens of one existing work keeps its id; with several, the smallest, the others recorded as aliases; a split existing work keeps its id in its largest part; new works get the next free ids), `text_final`/`hash_final` rewritten. Test on the current corpus alone (`--test-current-only`, v2 matcher, `inc_run/p7_test/`): 10,555 works, all kept their id; 702,948 of 702,948 existing sentences unchanged (sid and hash_final); 10 extra sentences, all made focal by coreference through the hyphenated "large-language model(s)" spelling added to `focal_terms.py` on 2026-10-08, after P7 ran. P6 arrays 23477301 (new, 100 tasks) and 23477302 (current, 40 tasks) submitted by the owner. [LOG]

**RL-167 · 2026-10-21 · incremental run, step 5 wrapper · CODE · LIVE**
`retrieval/inc_g2.py` (copy in `PG/scripts/`): G2 v3 unchanged, with two approved additions through the wrapper — (1) hyphenated v3 model names stay whole (3,479 surfaces collected from the v3 P2 records, `inc_run/focal_surfaces_v3_hyphenated.txt`, added to the hyphen rule's focal list: BioMistral-7b, ProtBERT-BFD, XLM-RoBERTa …), (2) the curly-apostrophe rule of RL-152 applied as a re-parse: a sentence whose parse types a quote mark as a predicate is parsed again with U+2019 after a letter or digit written as an apostrophe; applied to the 876 existing sentences and, for consistency, to new sentences. Caption bodies read from both v3 P2 outputs. Tests: hyphen rule (BioMistral-7b, ProtBERT-BFD, CT-BERT kept; pre-trained joined); parser test on RL-152 hard cases: "The LLMs’ responses …" re-parsed, quote-as-verb gone; the other cases parsed once, unchanged. [LOG]

**RL-168 · 2026-10-21 · incremental run, steps 3–5a done, 5b prepared · CORPUS DATA + CODE · LIVE**
Step 3 (P6, CSF arrays 23477301 new / 23477302 current, owner): merged — 15,563 and 5,571 articles, all present once,
no errors (`inc_run/p6_new/`, `inc_run/p6_cur/`).
Step 4 (`inc_p7.py`, `inc_run/p7/out/`): P7 on 49,346 articles (28,212 current carried with 3,935 sentences
un-flagged, 5,571 current rerun, 15,563 new): 812,155 sentences kept (21,308 through coreference), 12,649 works
(1,204 in 2+ articles). REF remap: 10,472 existing ids kept (the other 83 existing works occur only in excluded articles
or dropped sentences), 2,177 new ids from REF010556, 5 new links between existing works (smaller id kept; aliases in
`ref_remap.json`), 2 splits (an existing work lost its bridging token with an excluded article; the smaller part got a
new id). Existing sentences: 693,144 unchanged (sid and hash_final); 9,324 no longer kept (4,548 in excluded articles,
4,741 in the drop list, 35 in rerun articles); 480 changed — 19 only in a REF id (the 5 links and 2 splits), 461 in
text, all in articles rerun through P6 (other pronoun replacements with the new blocks and the v3 matcher: 137 more,
175 fewer, 149 another antecedent); 118,531 new sentences.
Step 5a (`inc_g2_prepare.py`, `inc_run/g2_in/`): 120,582 sentences to parse in 21,709 articles — 119,011 new or
changed, 869 apostrophe (of RL-152's 876; the rest are in excluded articles or dropped sentences), 702 existing
sentences where G2 had joined a hyphenated v3 name; 691,573 keep their existing parse. Local trial (5 articles, 6
apostrophe sentences): all ok, all re-parsed normalised, database built.
Step 5b prepared: `PG/scripts/submit_inc_g2.sh` (20 tasks, output `PG/g2_v3_inc/`; copy in `retrieval/`). [LOG]

**RL-169 · 2026-10-21 · incremental run: statement-rule error found and corrected, G2 done, merged output checked · LIVE**
G2 (CSF array 23488211, 20 tasks, exit 0): 120,582 sentences parsed into `PG/g2_v3_inc/`. The first merge check failed on
415 dropped sentences that P7 had kept again through coreference; reading them showed **an error of the assistant**: the
broad statement rule (`gap_stage_b.is_statement`), validated only at article level (F1: whole statement-only articles,
98/100 correct), had also been applied to single sentences inside kept articles in `inc_prepare.py`, where it was about
10% precise (4 of 40 real statements; the rest survey results, methods, recommendations). F1 article decisions stay.
Correction (owner: check every such sentence; Haiku readers, calibrate first):
- `retrieval/stmt_check.py`: 6,205 candidates (5,088 current, 1,117 new) with title, section heading and neighbouring
  sentences; rubric `retrieval/STMT_READER_RUBRIC.md` (statement = about how *this* paper's text, figures or code were
  produced with AI tools, or a declaration that they were/were not; research = everything else).
- Calibration (one Haiku agent, 70 assistant-judged sentences): 69/69 decisive answers agreed, 1 unsure. Full run: 26
  Haiku agents of ~250 sentences (≈120k tokens each by their reports; 20 at a time, the concurrency limit): 1,184
  statement, 4,899 research, 52 unsure. Assistant: 52 unsure decided (11 statement), spot check 30 statement verdicts
  (27 correct) and 30 research verdicts (29 correct), 4 corrections applied. Final (`stmt_check/final_verdicts.json`):
  **1,222 statements dropped, 4,983 research sentences restored**. A rule-based alternative was measured first and
  rejected: a strict rule reached ~83% precision at ~65% recall.
- `retrieval/inc_reflag.py`: drop list without the restored sentences (`drop_sids_current_v2.tsv`: 4,193 restored; 719
  statements and 244 sentences without a term still dropped); 1,899 sentences restored in the new P6 records (terms through
  the same hit filters). P7 rerun (`inc_p7.py --tag p7b …`): existing sentences unchanged 696,948, no longer kept 5,518,
  changed 482 (same causes as RL-168), new 119,281; 10,499 existing REF ids kept, 5 links, 2 splits.
- Second G2 round (`inc_g2_prepare.py --p7 p7b --out g2_in2 --parsed g2_v3_inc`): 2,606 sentences (2,595 restored, 11
  apostrophe/hyphen re-parses), parsed locally into `PG/g2_v3_inc2/` (0 errors, 0.073 s per sentence).
Merged output `PG/g2_v3_1/` (`inc_g2_merge_check.py --p7 p7b --newdirs g2_v3_inc2,g2_v3_inc …`): 49,346 articles, one
record each; genuine statements removed whatever their P7 source (28 had come back through coreference); **all checks
passed** (ids unique, ownership, hashes recompute, every REF token has its work, no excluded article or dropped sentence,
URL tokens unambiguous; every existing sentence unchanged or listed with its reason: 695,366 unchanged, 704 hyphen and
878 apostrophe re-parses, 482 changed text, 5,518 not carried). Of 9 dropped sentences kept through coreference, the
assistant kept 4 genuine ones (an over-eager homonym rule: "LLm", a "generative pertained transformer (GPT)" typo) and
removed 5 where coreference re-entered the same homonym (Logic Learning Machine, legal logit model, low lean mass).
**Final: 816,678 sentences, 825,693 units** (current corpus 33,783 articles, 734,857 sentences; new 15,563 articles, 81,821 sentences), 12,690 citation works,
2,413 URL tokens. Ready for the G3 production rerun. [LOG]

**RL-170 · 2026-10-22 · G3: D6 sentence-centric parents and §6 item 11 cousin scope and typed links implemented · CODE · LIVE**
`g3_v2/g3_curation_v2.py` (sha256 25b27d784157; the repo copy, which holds D4.1 and B06; the RDS mirror is still the
RL-130 production version and is replaced when the rerun is prepared). D6: one parent per clause governing a focal term,
every argument holding a focal word a `focal_he` (ids `.F<j>`), cousins swept once per unit outside every parent clause.
Item 11: cousins linked to every parent of their sentence, identical content across a sentence's units folded
(`also_in`), units without a parent kept for their cousins when the sentence has a parent, `embedded_in` on parents,
typed links in a new `g3_occurrences_NNN.jsonl`; `check_record` extended. Tests: self-test 54/54; hard cases 199/210 (the
189/200 of before with the same 11 failures, plus the new set `hard/hard_d6_item11.json` 10/10: rotated parents, embedded
clause, two-unit sentence, cousin with two parents, clause as child in one sentence and cousin in another, folding); the 24
particle cases identical to the old script except P18 (two rotated parents → one parent with two `focal_he`) and P01 (no
focal term, unchanged output). Shards 0 and 20 on G2 v3, old vs new script, 0 problems each: parents 16,524 → 15,694 and
17,136 → 16,370; cousins 47,082 → 37,015 and 49,221 → 38,876; focal atoms dropped from cousins 2,870 → 435 and 2,900 →
387; 203 and 207 units kept only for cousins; no sentence loses an atom; 12 sampled changed sentences read, all as
designed. Found while preparing the rerun on `PG/g2_v3_1/` (not yet acted on, for the owner): G3's item-6 scope
exclusions, item-7 LLM-output list and item-8 reflexive table cover only the old corpus (3 reflexive units changed hash
in the re-parse and would stop the run); among the 15,563 new articles, 153 rest on "transformer model(s)" alone and 417
on "LLM(s)" alone, 314 of them with no "language model" anywhere in the text (sample: Master of Laws, E-LLM, LLM-class
oxidoreductases, Landau–Lifshitz–Matheron ansatz, passing mentions). [LOG]

**RL-171 · 2026-10-22 · G3 inputs harmonised for the merged corpus; G3 on the v3 matcher; CSF check prepared · CODE + LISTS · LIVE**
Owner: harmonise the new material with G3 §6 items 6–8. New tracked folder `g3_inputs_v3_1/` (README; data in
`PG/g3_inputs_v3_1/`). Found on the way: G3 still matched focal terms with the v2 matcher, so the ~76,000 v3-only term
occurrences of `g2_v3_1` (group-4 names 54,271) would have had no parent, and it would have re-accepted hits Stage B
rejected. (1) **Item 6** (`screen_item6.py`, the old scans' tests on the new articles and on the 7,749 current articles whose
focal terms changed): rule 2 (undefined "LLM", no evidence) 362 new + 8 current excluded; rule 1 (defined otherwise) 4
excluded, 1 kept with a misnomer correction; rule 3 name-only articles read by the assistant: BioBridge 47/47 homonyms
(collagen scaffold, rib implant, stem-cell "biobridge", suppliers), ESM-2 21 of 51 new (climate models, Electronic
Supplementary Material), ProGen 4/5; rule 4 transformer-only: 143 new without an LLM-related model in the analysed text
excluded, 20 with one read (2 kept: BERTopic, XLNet; 18 excluded, 14 of them AI-use statements); 13 old automatic
exclusions whose sentences now hold a v3 name re-read: 5 restored (ProtBert, BERT-base/large, CheXbert, MotionBert, VetBert),
8 stay. Result 7,067 exclusions (old 6,466 − 5 + 606). Interpretation of rule 2: an accepted model name counts as evidence (20
kept). (2) **Item 7**: rebuilt with the v3 matcher, 169 units (old 162 all reproduced; 7 added; one rule false positive, a
"BERT: 'cl_tohoku/…'" model list, left by rule). (3) **Item 8**: reflexive table rebuilt from the P6 records of P7b (208 s):
1,393 units, 1,202 identical to the old table, 3 re-done on their new parse, 188 new. (4) **Stage B rejections**
(`build_stage_b_rejections.py`, the calls of `inc_prepare.clean`): 677 sentence and 29 article rows, 0 from F2 (consistent
with inc_prepare). (5) **G3** (`g3_curation_v2.py` 2b2056484019): v3 matcher (v2 loaded first; hashes of
`focal_terms_v3.py` and the group-4 rule pinned), the new lists and `g2_v3_1` as input, mentions in `term_rejections.tsv`
skipped (`mention_rejected_stage_b`), identical focal_he of one parent merged (a name the parser split over two
arguments; the glossary rule counts merged sides). Tests: self-test 54/54; hard cases 206/217 (new `hard_v3_terms.json`
7/7; same 11 known failures). Shards 0 and 20 of `g2_v3_1`: 0 problems; 19,130 and 17,697 parents, 3,559 v3
mentions in the two shards (2,602 group-4 names); shard 2: 9 rejected mentions skipped, 0 leaked. (6) CSF: `submit_g3_v2.sh` (50
tasks → `PG/g3_v2/shards/`), `merge_g3_v2.py` (adds the occurrences file and its checks; tested on shard 0),
`check_csf_g3_v2.sh` (incline reference `PG/g3_v2_csftest/reference_incline/`; run end to end on incline: ALL G3 CHECKS
OK); all mirrored to `PG/scripts/g3_v2/`. Flagged, not acted on: group-4 false hits (BERTHELOT3, DeepPalm, Print-on-Palm,
berttery18, ChatGPT57 with a glued citation) beside the pending "BERTH"; checkpoint names keep their configuration
(`bert_base_uncased`, not folded to `bert`); AI-use statements still present as focal sentences in some kept articles
(seen in the screen; the statement check covered only the broad rule's candidates); item 6 acts on whole articles, so
ESM-2/BioBridge homonyms in articles kept for other terms remain. [LOG]

**RL-172 · 2026-10-22 · G3: checkpoint names, group-4 false hits, second statement check · CODE + LISTS + DECISIONS · LIVE**
CSF check of RL-171 (job 23636511, node625) passed; production held for these owner decisions (2026-10-22): (1) checkpoint
names written like their prose form, family + version (`canonical`: bert-base-uncased → `bert`, gemma-3-12b-it → `gemma_3`,
gemini-2.5-pro → `gemini_2_5`, BERT-based → `bert`, GPT-35 → `gpt_3_5`; 292 spellings, 1,561 occurrences; 19 self-test
cases); (2) group-4 false hits must not become focal atoms: sample of 100 occurrences (rare spellings ~7% false), rule
hits (118) and the 431 spellings of the 700 G4-only articles read by the assistant, residual sample of 60 (2–3 false),
`g3_inputs_v3_1/decisions/g4_decisions.csv`: 234 spellings rejected (1,334 occurrences), ROBERT per article, 11 read maps,
1,200 glued-citation maps (README there: method and residual estimate ~3–5% of ~29,000 unreviewed occurrences); BERTH is a
genuine model (BERT for hydrology), so the pending "BERTH" exclusion is dropped; (3) leftover AI-use statements: 822
pattern candidates read by 4 Haiku runs (RL-169 rubric and prompt; 140 statement, 680 research, 2 unsure), every
statement and unsure verdict and 30 research verdicts read by the assistant, 5 changed: 138 statements, 91 articles
statement-only (excluded, F1) and 44 with statements skipped (STAGE_AB_METHOD.md §7; 418k tokens by the agents'
reports). G3 (`g3_curation_v2.py` 2ac5a0d873f8) reads `g4_decisions.csv` and `statement_sentences.csv`; scope exclusions
7,158. Tests: self-test 73/73; hard cases 206/217 (V3-05 expectation now `bert`). Shards 0/2/20: 0 problems; G4 mentions
rejected 16/10/136, mapped 47/40/34; no rejected spelling left as a focal atom. CSF check reference renewed (RL-171's kept),
`check_csf_g3_v2.sh` pins renewed and passed on incline; scripts mirrored. Ready for the owner: CSF check, then the
production array. [LOG]

**RL-173 · 2026-10-22 · G3: Haiku review of the remaining 4,173 group-4 spellings · DECISIONS + CODE INPUT · LIVE**
Owner: for rigour, every group-4 spelling not covered by RL-172's rules or reading is judged by a Haiku reader. Rubric
`g3_inputs_v3_1/G4_READER_RUBRIC.md`; builder `g4_haiku.py` (spelling, counts, up to three contexts with titles; 17
batches); calibration on 72 assistant-decided spellings: 71/71 decisive agree, the 72nd (AMBERT, "mixed") a correct catch
of a gold error. Full run 4,173/4,173 answered: model 3,683, not_model 364, unsure 119, mixed 7. Assistant: all 490
non-model verdicts read, 50 model verdicts read (50 correct); corrections by three stated lines (`g4_haiku_decisions.py`:
model code classes mapped, "<model>-extracted/-assisted…" mapped, LLM apps/agents kept vs methods/libraries/metrics
rejected); citation rule widened to kept spellings (138 more maps). `decisions/g4_decisions.csv` (05a32cbad7ce): 5,619
rows, 644 spellings rejected (2,623 occurrences), 1,404 mapped. G3 `g3_curation_v2.py` 70984a47ac5a (only the input hash
changed). Self-test 73/73, hard cases 206/217; shards 0/20 0 problems, mentions rejected 46/145; CSF check reference
renewed (RL-172's kept), passed on incline; mirrored. Method, prompt, calibration and costs (1,995,419 tokens by the
agents' reports): `g3_inputs_v3_1/README.md`; all verdicts `g4_haiku_verdicts.csv`. [LOG]

**RL-174 · 2026-10-22 · G3: one model/method line applied to the group-4 boundary; residual homonyms · DECISIONS · LIVE**
Owner (questions on RL-173, then "proceed as proposed"): one explicit line for the boundary, pipelines mapped to their
model, residual homonyms of listed names checked. Line (`g3_inputs_v3_1/g4_boundary_decisions.py`): keep when the name's
outputs are produced by a language model; map a use or configuration of a specific model (labels, "-based", compounds,
adapters, modules, glossary letters, misspellings); reject procedures on models, detectors, metrics, non-generative
tools, data and notation, non-language networks. 479 boundary spellings read: 151 mapped, 24 kept (OntoGPT, TopicGPT,
GPTCelltype …, formerly rejected), 14 rejected; variants by separators/citation follow, case-sensitive (12 case
variants decided explicitly). `g4_decisions.csv` 7e3732cb0cdb: 613 rejected (2,387 occurrences). Homonym search of ESM-2,
PaLM 2, ProGen, BioBridge over all kept mentions: one false article (PMC11320226: BioBridge rib plate and C. R. Bard mesh)
excluded; Bard-company sentences in 2 more articles rejected (`decisions/manual_homonyms_rl174.csv`). Exclusions 7,159,
term rejections 703. G3 96b03a3c6cce (input hashes only); self-test 73/73, hard 206/217; shards 0/20 0 problems; CSF
reference renewed (RL-173's kept), check passed on incline; mirrored. Details: `g3_inputs_v3_1/README.md`. [LOG]

**RL-175 · 2026-10-22 · G3 v2 · PRODUCTION RUN · LIVE**
Owner: `sbatch check_csf_g3_v2.sh` (job 23664260, node931: self-test 73/73, hard 206/217, ALL G3 CHECKS OK), then
`sbatch submit_g3_v2.sh` (array 23664753). All 50 tasks `exit 0`, 0 problems, 0 unit errors, script 96b03a3c6cce in every
report; 73–128 s per task on CSF (19:30–19:32). `merge_g3_v2.py --nshards 50` (merge sha 2962977e4449, run on incline
in `tensor_env`): every shard checked OK; output `PG/g3_v2/` (`g3_{test,occurrences,articles,noparent,nonprose,
errors}_v2.jsonl`, `g3_v2_summary.json` with all input hashes). Articles 49,346: valid 41,778, excluded 6,953,
invalid (no parent) 615. The other 206 PMCIDs on the 7,159-row exclusion list are not in `g2_v3_1` (the list also covers
the older corpus); no article was excluded that is not on the list. Units 804,702 (775,091 with a parent); parents
905,585 (74,588 embedded; 46,450 with 2+ focal_he); cousins 2,082,569 (2,755 folded within a sentence); occurrence rows
5,998,998. G4 mentions: rejected 2,685, mapped 2,933; Stage B rejections 42; AI-use statement sentences skipped 45. The
RL-130 output `PG/g3_v1/` is not touched. [LOG]

**RL-176 · 2026-10-22 · G3 v2 · AUDIT before M1 (owner: "check that everything is ready") · LIVE**
`g3_v2/audit_g3_v2.py` (one pass, 2.5 min) and `audit_g3_v2_pass2.py` on `PG/g3_v2/`; reports with samples (corpus text,
RDS only): `PG/g3_v2/audit_g3_v2.json`, `pass2.json`. Independent of check_record, which the merge ran on every unit.
**Passed:** uid unique, id prefixes, no unit of an excluded/invalid article, valid ⇔ ≥1 parent, per-article counts;
every sentence has a parent, cousins list only parents of their own sentence; 5,998,998 occurrence rows = structures,
every link target exists (contains 3,010,844, co_occurs 2,389,519, embedded 76,857); no statement sentence, no
g4-rejected spelling, no focal atom in a cousin, no empty structure. D6: words shared between structures of a unit,
counted on unambiguous token positions (shard 13): 1,531 units through an embedded parent (decision 2, as designed),
8 of 17,184 otherwise (coordinated predicates sharing an argument); the larger raw count (293,884 units) is the known
multi-position attribution of repeated words (§5). Lemmas: 79/80 correct in a random sample (error: `cased` → case,
a checkpoint residue); be/percent/comparatives as designed; head-word rule working (Unicode-hyphen forms are
normalised to `_` in kept atoms; only the report keys show the raw form). Stop words left: `only` 19,066 and `will`
10,518 (kept by §6 items 3/4), particles over/up/about (phrasal), 39 others. Non-prose: flagged texts read (figure/table
references in prose, number-heavy results, semicolon list items) are prose; 2 units hold an SVG fragment inside a quoted
prompt. Numbers (decimals included) and REF tokens (15,459) kept by the 2026-10-09 / item-8 decisions.
**Found, not yet fixed:**
1. Bug: Stage B term rejections are compared case-sensitively (`BERT` vs `bert`): 63 mentions kept that should be
   rejected (e.g. Geant4 `FTFP_BERT_HP`); 42 were rejected.
2. Checkpoint fold (RL-172) covers 15 family names and needs a separator: 2,279 mentions, 372 spellings, 605 articles
   keep settings (`bertbase` 353, `bertlarge` 124, `meta_llama_3_8b_instruct` 81, `xlm_roberta_base` 52, `deberta_large`,
   `albert_base`, `distilbert_base_uncased` …); a few are not settings (`esm_msa_1b`, `e5_mistral_7b_ablation`).
3. Version or setting left as its own atom next to the focal name: ~11,200 mentions — `turbo` after GPT-3.5/GPT-4 (~4,200),
   versions after two-word names ("Claude Sonnet 4.5" → `claude_sonnet` + `4.5`, ~2,400), DeepSeek-R1/V3 when G2 made
   the hyphen its own token (`deepseek` + `r1`/`v3`, ~2,000), snapshot codes (`1106`, `0613`, `0125`, ~300).
Fixes need a G3 code change and a rerun (owner decision). [LOG]

**RL-177 · 2026-10-22 · G3 v2 · CODE (model names; Stage B rejection case) + CHECK, rerun prepared · LIVE**
Owner, on RL-176: implement fixes 1 and 2; for model + tier + version keep `claude_sonnet_4_5` ("different models of
different power can be treated differently"); then, asked which words stay: product tiers stay, the rest is dropped.
`g3_curation_v2.py` 5c23d9b1b915:
1. Stage B term rejections compared without case (`load_rejections`, the mention filter).
2. `fold_checkpoint` replaces the RL-172 regex: every model name, settings glued to a BERT-family name, leading `meta`
   dropped; tiers kept (sonnet opus haiku pro flash lite mini nano turbo ultra max), Claude family + tier + version.
3. Next-token join (`focal_mentions`): tiers, versions after a tier (Claude Sonnet 4.5) and month-day snapshot codes
   join the name, also across a hyphen token; `max` only after Qwen; kept only when the covering sub-edge holds nothing
   but the mention's atoms and connectors (`tight_cover`), and retried in the old form when it cannot be placed —
   first version without this moved a focal atom over two clauses (a spurious parent) and lost 2 mentions in long lists.
Tests: self-test 93/93 (6 tier expectations changed, 20 cases added); hard cases 215/226 (new
`hard/hard_rl177_names.json` 9/9; the old script passes 2 of them); shards 0 and 20 against the RL-175 output: 1,007 of
32,010 units change, only focal atoms: 1,178 tier/version/code atoms joined to their names (sonnet 239, pro 237, flash
156, mini 147, turbo 118, opus 80, r1 47 …), 138 joins refused as not in the name's phrase, 3 retried in the old form; no
word added, no parent count changed, cousins −1 per shard (a cousin made only of a joined token); mentions not placed
19/13 → 18/13. Rejections on shards 1, 22, 28: 0 → 3, 2, 3 mentions; 2 articles become invalid (their only hits were
homonyms, e.g. Geant4 `FTFP_BERT_HP`). Matcher gap noted, upstream: the lower-case hub spelling `xlm-roberta-base` is not
matched by the v3 matcher at all (`XLM-RoBERTa-base` is). CSF check renewed (pins, 93/93, 215/226, reference from the
new script; RL-174's kept as `reference_incline_rl174/`), passed on incline. RL-175 output moved to `PG/g3_v2_rl175/`.
Owner: `sbatch PG/scripts/g3_v2/check_csf_g3_v2.sh`, then `sbatch PG/scripts/g3_v2/submit_g3_v2.sh`, then the merge. [LOG]

**RL-178 · 2026-10-22 · G3 v2 · PRODUCTION RERUN (RL-177 script) + RE-AUDIT · LIVE**
Owner: CSF check 23678012 (node916: 93/93, 215/226, outputs byte-identical to the incline reference, ALL G3 CHECKS OK),
then array 23678744: 50/50 exit 0. `merge_g3_v2.py --nshards 50` on incline: every shard checked OK; `PG/g3_v2/`
(summary copied to `g3_v2/g3_v2_summary.json`). Articles 49,346: valid 41,753, excluded 6,953, invalid (no parent) 640.
Against RL-175 (kept in `PG/g3_v2_rl175/`): 25 articles valid → invalid, every one read: 24 Geant4 physics papers whose
only hit was "BERT" in a physics list (QGSP_BERT_HP, FTFP_BERT_EMZ: the Bertini cascade) and 1 on PfGPT (a Plasmodium
enzyme) — their Stage B rejections now apply (case-free compare); Stage B rejected mentions 42 → 123. Units 786,246 (−50),
parents 905,530 (−55), cousins 2,082,395 (−174), occurrence rows 5,998,581. Re-audit (`audit_g3_v2.py`): **0 problems**
(no rejected term kept). Checkpoint settings left in focal names: 2,279 mentions → 145 (esm_msa_1b 82, protected on
purpose; gpt_4b 23; about 40 one-offs such as `mistral_7b`, `bertbase_plus…`). Most frequent focal atoms now include the
tiers: gpt_4o_mini 2,499, deepseek_r1 6,983 (was 5,922), deepseek_v3 2,950 (was 2,329). G3 is ready for M1. [LOG]

**RL-181 · 2026-10-23 · Second reading (Sonnet) of the manual checks + G3 notation rule (trial) · CHECK + CODE · LIVE**
Owner: a separate model reader for the manual decisions and gold sets; and formula-notation sentences. (1) Sonnet re-read
300 items blind (STAGE_AB_METHOD.md §8): κ 0.959 / 0.980 / 0.959 for F2 senses / statements / group-4 names; 5
disagreements + 6 unsure read. Assistant's interpretation: F2 R061 (EFL narrative, "wide access to resources and language
models") likely wrong as yes; R005 (connectionist language models) yes by the neural rule, borderline; R080
(neuro-computational language models) no, borderline; R036 (speech-recognition LM) no; R082 (molecular LMs) yes;
statement R073 (Gemini translation as the study's method) research; group-4 R054 RegulatoryGPT (proposed GPT-based tool)
borderline, R040 UTR+BERT-derived should map to BERT, R069 CamemBertForSequenceClassification mapped by the RL-173 rule,
R001 WatchOverGPT and R028 QuantGPT not models. Decisions to the owner. (2) G3 `notation_definition` / `defined_symbols`:
units that only define formula symbols ("where μLLM is the estimated grand mean …", "Let Ri denote …", "Here, denotes …")
are non-prose (`notation`); inside other prose, the symbols a definition clause names are dropped in that unit only.
First version dropped prose ("This represents a significant gap …", "Here we present …"): "This"/"we" counted as symbols;
fixed (stop words and openers are never symbols; after "here" only 1–2-letter or Greek symbols). Corpus: 343 units
(0.044%), random 60 read: 58–60 notation (borderline: abbreviation legends, a survey construct); 783 symbol occurrences
defined inside prose. Hard set `hard/hard_rl181_notation.json` 4/4; self-test 113/113, hard cases 244/255. [LOG]
*[2026-10-23, owner on RL-181: F2 R061 ("access to resources and language models") is a true positive — the final yes stands;
R080 (neuro-computational language models) stays no. R040 (UTR+BERT-derived) is a stand-alone table/list cell that G3
already removes as non-prose (heading), so it does not reach the corpus. Reader-agent rule added to SESSION_PROTOCOL.md §K
(tools limited to Read/Write; prompts forbid code; transcripts checked).]*
*[2026-10-23, owner: RegulatoryGPT kept as a model (a family of LLM tools): `g4_boundary_decisions.py` KEEP, source "owner
(RL-181)"; `g4_decisions.csv` 08b623b537a7 (one row changed). Reader-agent specification documented in SESSION_PROTOCOL.md
§K, not created. Tables (owner: see first whether G3 removes them): in the four trial shards 202 table/row-like units (no
end punctuation and ≤15 words or no verb): 59 removed as headings, 46 removed for having no parent, 1 as pseudocode, 4
skipped, 92 kept; all 92 read: questionnaire items with a verb, sentences ending in a citation number or a colon before a
removed formula, about 7 table residues ("Number of parameter(s) of the LLM involved", "Tool description: …", one
abbreviation legend) — about 100 corpus-wide (0.01%). No table, bullet or end-punctuation rule added (owner).]*

**RL-182 · 2026-10-23 · G3 v2 · PRODUCTION RERUN on incline (RL-177 to RL-181 rules) + RE-AUDIT · LIVE**
Owner: check that the self-test covers every agreed fix, then the trial, then (if clean) 50 shards, merge and audit on
incline (CSF not needed: the CSF check has shown byte-identical outputs). Self-test extended to 161 cases (case-free Stage B
rejections via `stage_b_rejected`, every word clean-up rule, the compound exceptions, notation units); hard cases 244/255
(the 11 known failures; names 25/25, clean-up 9/9, notation 4/4). Trial (shards 0, 13, 20, 37): 0 problems, 0 unit errors,
no stop word / clitic / and-or / w-o atom left, 25 notation units. Script 87490dc64983, inputs: g4_decisions.csv
08b623b537a7 (RegulatoryGPT kept), compound_forms.tsv 1d1bc8c84b8a. RL-178 output kept as `PG/g3_v2_rl178/`; 50 shards
on incline (10 in parallel, 02:00–02:05), all exit 0, 0 problems; `merge_g3_v2.py --nshards 50`: every shard OK.
Articles 49,346: valid 41,752, excluded 6,953, invalid 641 (one more than RL-178: PMC12815919, whose only focal unit was a
symbol-definition line, now non-prose); units 785,883 with records (774,712 with a parent), parents 905,160, cousins
2,080,626, occurrence rows 5,995,252. Audit 0 problems. Against RL-178 (whole corpus, word atoms): hanging hyphens 2,911
-> 0, Greek letters 432 -> 1, accents 2,149 -> 6, unusual characters 28,384 -> 1,919; names with a tier/version left as a
word 6,273 -> 2,607 (about 380 numbered labels LLM 1/2/3 kept apart on purpose, scores and citations, and words kept
because they occur twice in the unit); checkpoint settings left about 60 mentions (base-BERT, Tiny-BERT, Mistral7B …;
esm_1b is a name); no vendor prefix left; o-series one form per model (gpt_o1 1,691, gpt_o3 659, gpt_o3_mini 511 …).
CSF check renewed (pins, 161/161, 244/255, reference from this run; RL-177's kept as `reference_incline_rl177/`),
check_csf_g3_v2.sh 1274ac6d0822, passed on incline. [LOG]

**RL-183 · 2026-10-23 · G3 v2 · CHECK (D5 dash-enclosed asides, approved count) + open points measured · LIVE**
D5: 2,832 units hold a dash-enclosed aside (spaced or em dashes, 2+ words) containing a focal term (3,687 with looser
dashes, which include ranges and compounds). 50 drawn at random (seed 23) and read for the parent of every focal term:
44–46 right (asides that list or name models attach to the right verb), 4 clearly wrong (an aside's participle clause or
an apposition list attached to the main or the copular verb: "consent form—re_written with an LLM…—mirrors", lists under
"aim"/"be" instead of "evaluate"/"compare", two of three models under "held" instead of "showing"), 2 doubtful: about
8–12% of aside units, about 230–340 units corpus-wide (0.03–0.04%). Found in the same reading: words glued across a dash
become one atom: 1,129 atom occurrences (885 types), 358 of them number ranges (6th_8th, 2019–2023) and many genuine
compounds written with an en dash (ai_based, hipaa_compliant), but with an em dash also junk joins of two words
(ai_the, nlp_the, sam_is, principles_nurse, ours_outperforme). Other open points measured: strict formula signals in
prose 340 units (about half rankings "A > B > C" and special tokens <e1>, <CLS>); lower-case model spellings missed by
the v3 matcher: 472 occurrences inside kept sentences (prefix before the family: xlm-, flan-, stsb-; names the matcher
knows only capitalised: mistral-7b-instruct, deberta-v3-base, t5-xxl), sentences lost upstream not counted; GPT4b is
the "biased" grader configuration of GPT-4 (maps to gpt_4 by the RL-174 rule). Numbers (owner): kept in hyperedges, left
out of the modelling in M1 (design doc addendum 2026-10-23). [LOG]

**RL-184 · 2026-10-23 · G3 name rules (A1, code, not yet run) + upstream spelling scan (A3) + dash re-parse test (B2) · LIVE**
A1 (owner): a setting word before a model family is dropped (base-BERT, large-BERT, uncased-BERT -> bert; only before a
family stem, so "large language models" is untouched; not tiny/instruct/multilingual: TinyBERT, InstructGPT and
Multilingual BERT are models); a size glued to a family is dropped (Mistral7B, Gemma27B -> mistral, gemma); read
individually: GPT4b -> gpt_4 (the "biased" GPT-4 grader), GPT2M -> gpt_2 (GPT-2 Medium). Self-test 174/174.
A3 (`retrieval/hub_spelling_scan.py`, read-only, 3 min, 187,617 cleaned full texts; families = 451 parts of the canonical
focal names with a model stem; a hit needs a hub signal and must not be covered by a v3 matcher hit): in valid corpus
articles 1,150 lower-case model spellings inside sentences that have another focal term (the name is an ordinary word)
and 833 in sentences with no focal term (sentences lost); outside the corpus 139 sentences in 66 articles, mostly false
(flank/flan, gemma cups, alpaca/llama, an ESM climate run) or AI-use statements; top missed: gpt-oss-20b 81,
gpt-oss-120b 68, gemini-2.5-pro 64, gemini-2.5-flash 52, claude-3.5-sonnet 51, distilbert-base-uncased 36,
xlm-roberta-base 31. Report `PG/hub_spelling_scan.json`.
B2 (test, scratch): the 50 aside units of RL-183 and 40 units with words glued across an em dash re-parsed by G2's own
parse function with the aside in brackets and glued em dashes spaced, then G3: 3 of the 4 clear aside errors fixed
(consent form "re-written with an LLM", the model lists under "evaluate" and "compare"), one unchanged, one doubtful
improved; every glued junk atom split correctly (ai_particularly, principles_nurse, lower_34, xgboost_and, 2024_marks,
anthropic_were …); other changes small parse variations; two bugs of the test transformation (an unspaced en-dash range
"5C–H" read as an aside; an aside containing brackets) to fix: only em dashes and spaced en dashes, and no brackets around
an aside that holds brackets. [LOG]

**RL-185 · 2026-10-23 · G2 dash re-parse (B2) + G3 rules A1–A3 · PRODUCTION RERUN on incline + RE-AUDIT · LIVE**
Owner (2026-10-23): A1 two narrow name rules and the individual mappings; A2 the formula-token rule (rankings need no rule);
A3 match lower-case hub spellings in G3 (gpt-oss-20b and -120b merge to gpt_oss, sizes are dropped); B2 "if it works then
proceed". B2: `retrieval/inc_dash_prepare.py` selects every G2 v3.1 sentence with an em dash or a spaced en dash (13,275;
172 in excluded articles and 53 with a unit on a hash-keyed G3 list skipped) -> 13,050 sentences in 6,089 articles;
`retrieval/inc_g2_dash.py` (inc_g2.py plus the dash rewrite: an aside of 2+ words, no brackets, not a number range, is put
in brackets; a glued em dash is spaced; self-test 6/6; sid, hash_final and text_final unchanged) re-parsed them on incline
(11,745 texts rewritten); `retrieval/inc_g2_dash_merge.py` -> `PG/g2_v3_2/` (13,050 replaced, 0 problems:
`check_report.json`). G3 SHARDS and `merge_g3_v2.py` now read `g2_v3_2`. G3 (script 803b36806823): A1 setting word before a
family and size glued to a family dropped; GPT4b -> gpt_4, GPT2M -> gpt_2; A2 a token with a maths character, or a
symbol-like token inside a formula span, is dropped (`drop_formula_token` 546; o1 exempt; acronyms kept: an earlier
no-vowel test dropped ndcg@10, crrs, sdg and was removed); A3 lower-case hub spellings (`hub_hits`: whole-segment family
from `g3_inputs_v3_1/hub_families.txt`, 440 families, plus a hub signal) and GPT continuations oss/j/neo/neox joined; org
prefix dropped only when it holds no family stem or digit ("GPT-4o/4o-mini" misread before); trailing dot stripped; a
2+-digit number after a tier read as a cut snapshot code. Inputs: hub_families c1cb350b89b0, g4_decisions 08b623b537a7,
compound_forms 1d1bc8c84b8a. Self-test 179/179, hard cases 252/263 (the 11 known failures; new `hard_rl185.json` 8/8).
First full run (kept as `PG/g3_v2_rl185_try/`) showed two hub false positives: "g4em-standard_opt4" (Geant4 physics list,
read as OPT) made PMC8749202 and PMC12296266 valid, and "1-2-3-gpt-6-7-8" (a plasmid); fixed (glued opt excluded; a token
whose first and last segments are not words is skipped) and rerun: 50 shards on incline (10 parallel, 16:50–16:56), all
exit 0; merge OK; audit 0 problems. Articles: valid 41,754, invalid 639, excluded 6,953; against RL-182 two articles
became valid (PMC12937751, PMC12938441: their only model names were hub spellings), the two Geant4 papers are invalid
again. Units with a parent 770,219 (RL-182 770,109), parents 905,341, cousins 2,080,433, occurrence rows 5,995,171.
Mentions: hub spellings 730, gpt_oss/j/neo 917 (RL-182: 1; gpt_oss 395), stray tokens deleted 3,065; non-prose notation
units 350. Measured on the first RL-185 run (the fix touches only hub tokens): atoms glued across an em dash 423 -> 0,
maths-character atoms 3 -> 0, oss left as a word 517 -> 137. Left as they are: glued citation digits on hub spellings
(gpt_oss_120b29, esm_1b21, albert-base-v25, a few), "GPT-4o/4o-mini" -> gpt_4o_4o_mini. RL-182 output kept as
`PG/g3_v2_rl182/`. CSF check renewed (pins 803b36806823 / f169f86a244f, 179/179, 252/263, reference from this run, RL-182's
kept as `reference_incline_rl182/`), check_csf_g3_v2.sh ed5a87938d0d; not yet run on CSF. A3 part 2 (the 688 sentences
lost upstream, 307 valid articles) not started. [LOG]

**RL-186 · 2026-10-23/24 · G2 positions pass + G3 provenance fix and contrast words · PRODUCTION RERUN on incline + RE-AUDIT · LIVE**
Owner (2026-10-23): fix the provenance of repeated words (a child listed every position of its word in the unit, also
those in another clause: PMC13159497.r1.L191.S1, "current" 5 and 26 in both children); keep opposition / comparison
words (without, versus, than, unlike, "in contrast"; between, of, with, in, for stay dropped); check first whether any
of it needs G2 or earlier stages. It does: G2 stored atom2word as (atom string, word, position), so a repeated word
cannot be tied to its place in the edge (35% of units, 779,392 hyperedges affected). **G2 positions pass**
(`retrieval/g2_positions.py`, 699e5367449d): every parsed piece of `PG/g2_v3_2/` re-parsed with G2's own parse_piece
(the incremental add-ons act on the text, and the stored piece text is the parsed text); per unit the re-parsed edge
must equal the stored one and every (atom, position) pair must be a stored atom2word entry; output `PG/g2_v3_2_pos/`
(one position per atom of hedge(main_edge).all_atoms(), null for builder atoms). Trial 1,000 sentences: 1,008/1,008
exact. Run on incline, 16 in parallel (20:50–23:00; shards 48–49 stopped at the session break and were rerun
23:29–00:03): 825,698 units, **825,554 exact**, 139 with an atom–position pair not stored, 5 whose re-parse differs
(those keep positions by atom string, counted). G2's output unchanged. **G3** (script 42eb9575c2ce): reads the
positions file (hash-checked per unit; reflexive-restored units, whose edge is rebuilt, keep positions by string);
each atom object carries its own position through the edge rewrites (phrasal fusion, focal replacement, stray-token
deletion), and `atoms[].src` lists only the occurrences inside that hyperedge. Contrast words kept as `/M` atoms
(versus = versus/vs/vs./against; "against" typed as a noun, a stance label, stays as it is), placed with their object
("better than clinicians" -> {clinician, than}); "in contrast" one atom, with the verb group when it opens a clause
("In contrast, X failed" -> fail in_contrast) and with its object otherwise; a group of contrast words alone is no
hyperedge and does not stop a verb group. **Found through the exact positions and fixed (pre-existing):** (1) a mention
replaced every atom with its word string, so the first of two names sharing a word took the other's token ("Meta Llama
3.1 … Meta Llama" -> both llama_3; "ChatGPT-4o mini, …, ChatGPT-4o" -> gpt_4o missing): replacement now only at the
mention's own positions; (2) a scoped mention was placed in the first sub-edge holding its word strings ("…natural
language processing, …, ability of language model" -> language_model in the wrong clause): placed by its own positions.
Tests: self-test 179/179; hard cases 269/280 (new `hard_rl186.json` 17/17; the 11 known failures unchanged, compared
by id). Trial (shards 0, 13, 20, 37; 66,911 units): 0 problems; 59,429 units unchanged, about 5,300 changed only by
contrast words or "in contrast", 521 with corrected focal names (read: all corrections); three trial findings fixed
before the full run (lone contrast hyperedges, noun "against", shared-word replacement). First full run kept as
`PG/g3_v2_rl186_first/` (two articles lost their parent; one, PMC8882909, was the wrong-clause placement, fixed);
**final run** 50 shards (00:16–00:22), all exit 0, merge OK, **audit 0 problems**. Articles: valid 41,753, invalid 640,
excluded 6,953; against RL-185 one change: PMC12648190 valid -> invalid (its only term, "language model", is a keyword
inside a search-query string with no governing clause; RL-185 had placed it in another clause). Parents 905,308
(RL-185 905,341), cousins 2,079,358 (2,080,433), occurrence rows 5,989,987 (5,995,171); units with exact positions
802,837 (by string 1,519); mentions not placed in the edge 672 -> 2; "in contrast" to the verb group 3,326. RL-185
output kept as `PG/g3_v2_rl185/`. CSF check renewed (pins 42eb9575c2ce / 7eab6d3c4a6a, 179/179, 269/280, reference
from this run, RL-185's kept as `reference_incline_rl185/`), check_csf_g3_v2.sh 7cd199727496, passed on incline
(ALL G3 CHECKS OK, 00:31). First trial folder deleted with the owner's permission (superseded; its script is commit
df12ddc). [LOG]

**RL-187 · 2026-10-24 · Housekeeping (B5) + PubMed metadata for the new articles · CODE + CORPUS DATA (read-only Entrez) · LIVE**
Owner (2026-10-24): before choosing the M1 trial subset, clean up and fetch journal and byline / affiliation metadata
for the new articles, then discuss merging and deduplication. **B5:** (1) RUN_LOG has two entries numbered RL-155; the
log is append-only, so neither is renumbered in place: from now on the second one (2026-10-20, "R1 · AUDIT + RULE
CHANGE (corpus-extension candidates; read-only Entrez)") is cited as **RL-155b**; every existing reference to RL-155
(ROLLING_NOTES, STAGE_AB_METHOD.md, RL-156) means the first (the full-text candidate search). (2) `LCS/article_whitelist.txt`
(39,299, still holding the 980 Stage B exclusions) is left as it was and superseded by **`LCS/article_whitelist_v3_1.txt`**
(44b73cc87493): 53,882 articles = the old whitelist minus the 980 (`article_exclusions_stage_b.csv`) plus the 15,563 new
articles (`gap_stage/gap_article_list_after_ab.txt`); the list for any later P0–P2 run (A3 part 2). **New articles:**
the 14,482 valid articles of the RL-186 G3 output without a PMC-header record (`corpus_statistics/new_articles_rl186.txt`;
14,386 new from the gap corpus, 96 current-corpus articles focal only since the v3 matcher). Scripts extended, defaults
unchanged (the original runs reproduce): `headers.py` (--pmcids/--out, reads pure_text_corpus_gap too), 
`pubmed_authors_fetch.py` and `pubmed_pubtype_fetch.py` (--headers; same PMID-keyed caches, new keys added).
Headers (`diagnostics/openalex_authors/headers_new.json`): 14,482 found, 14,372 with PMID, 14,460 with DOI; 105,745
header author lines, 26,746 with ORCID. PubMed efetch: 14,372 of 14,372 found; 85,385 personal bylines, 85,215
(99.8%) with affiliation text, 27,460 with ORCID; 14,311 articles with an affiliation on every byline; every article has
an NLM journal ID; no author list marked incomplete; publication types for all 14,372, **67 tagged Retracted
Publication** (to be removed at the working-corpus layer, as the 46 of `working_corpus.py`). Years (PubMed electronic or
print): 2015–2019 281, 2020 202, 2021 524, 2022 933, 2023 1,321, 2024 2,120, 2025 3,763, 2026 5,228. OpenAlex matching
and works (author and institution IDs) not run: the OpenAlex key is not in this session's environment. [LOG]

**RL-188 · 2026-10-24 · Retracted papers removed (working corpus v2) + OpenAlex for the new articles + coverage and duplicate checks · CODE + CORPUS DATA (read-only OpenAlex, Entrez) · LIVE**
Owner (2026-10-24): retracted papers are removed; OpenAlex key given in the dialog (used only through the environment
of the commands, written to no file, git or memory). **Working corpus v2** (`corpus_statistics/working_corpus_v2.py`,
same rule as `working_corpus.py`): the 41,753 RL-186 G3-valid articles minus the 113 MEDLINE tags as "Retracted
Publication" (the 46 of the RL-130 corpus, all still valid, plus 67 new) = **41,640** (`working_corpus_v2_pmcids.txt`;
exclusions with reasons in `corpus_exclusions_post_g3_v2.csv`); 146 without a PMID kept, retraction status unknown; no
retraction notice among valid articles. G3's output is not changed. **OpenAlex** (scripts extended with optional
arguments, defaults unchanged): `verify.py --headers headers_new.json` -> `openalex_verified_new.json`: 14,144 PMID with
agreeing DOI, 279 by DOI, 20 DOI record kept over a differing PMID record, 21 PMID only (no header DOI), 3 PMID record of
another publication, 15 unmatched; no PMID returned two works. `openalex_works_fetch.py` (same version rule; also the 13
current-corpus articles first valid in RL-186): works cache 42,479 refreshed, 8 gone. New `openalex_topics_fetch.py`:
primary topic (topic, subfield, field, domain) and topic list for every cached work, 42,456 with a primary topic
(`diagnostics/author_coverage/openalex_topics.json`). The 13 RL-186-only current articles also got their PubMed byline
records. **Coverage of the 41,640** (`author_coverage.py --openalex refresh --corpus v2`; per-article counts in
`author_coverage_by_article_v2_refresh.csv`): PubMed record 41,494 (146 no PMID); OpenAlex record of the same version
41,443, another version 15, none 36; 254,986 personal bylines, 254,400 aligned to an OpenAlex authorship, 238,675
(93.6%) with an OpenAlex author ID, 198,099 with an ORCID (PubMed or OpenAlex), **242,880 (95.3%) identified by ID or
ORCID**, 12,106 by neither; articles with every byline identified 33,428, none identified 158, first or last author
unidentified 2,756. Distinct people: 188,729 OpenAlex IDs, 149,135 ORCIDs, 190,294 after merging IDs and ORCIDs, upper
bound 202,400. Disambiguation signals: 734 ORCIDs split over several OpenAlex IDs, 102 OpenAlex IDs with several ORCIDs,
892 bylines whose PubMed and OpenAlex ORCIDs differ. Affiliations: PubMed affiliation text on 99.6% (current) / 99.8%
(new) of bylines, an OpenAlex institution ID on 94.1% / 94.5%, either on 99.9%; 35,303 articles with an institution ID on
every byline, 629 with none; 16,659 distinct OpenAlex institutions (6,960 on one article only; education 7,018,
healthcare 4,048, facility 2,712, company 946). Journals: every article with a PMID has an NLM journal ID, 3,280
journals (1,295 with one article); no ISSN or journal title on two NLM IDs; OpenAlex's primary location is a repository
for 109 articles (journal identity is taken from NLM, not OpenAlex). **Duplicates:** no PMID, DOI or OpenAlex work shared
by two articles; header version 1 (41,617) or 2 (23, journal revisions), no preprint; two identical normalised OpenAlex
titles, both different papers (PMC12507154 / PMC12947111, known; PMC12698311 / PMC13662672: different journals, PMIDs,
DOIs and PMC titles). [LOG]

**RL-189 · 2026-10-24 · Author identity on the working corpus v2: ORCID and OpenAlex conflicts, linking rule verified · AUDIT (read-only, no network) · LIVE**
Scripts `corpus_statistics/author_linking_v2/` (README there). Owner decisions this day: (1a) a person split over
several OpenAlex IDs is merged through a shared ORCID; (1d) where PubMed's and OpenAlex's ORCID differ (892 bylines),
PubMed's is used; (1b) OpenAlex IDs carrying 2+ PubMed ORCIDs are **dropped, with articles left with no author, unless
it is very certainly one person**; (1c) bylines without ID or ORCID are linked by **strict option B** only; (2)
institutions climbed to the nearest university parent (the rest after the subset choice). **1b:** 102 such IDs (522
bylines). Sample of 20 read: mostly OpenAlex merging different people (often co-authors of the same paper: Na Liu /
Hao Yan; Yi-Ying / Yen-Pin Chen) or same-name people (two Xiao Luos), a few one person with two ORCIDs (George Church).
"Very certainly one person" = every byline's name compatible (transliteration, compound surnames, joined given names;
initials only when one side is initials) and the bylines of each ORCID share an institution or an identified co-author:
41 IDs kept (all read: one person with two ORCIDs, or a co-author's ORCID copied onto them, e.g. Cocco / Monasson; a
first version also kept Lee Miji / Lee Minjae, the initials rule was too loose and was fixed), **61 dropped: 323 bylines
in 291 articles; 2 articles left with no author (PMC13447246, PMC13216025)**. **ORCIDs with 2+ names:** 1,611 ORCIDs
with 2+ name forms; after the compatibility test 457 carry incompatible names (618 bylines in the minority name; 126 on
the same article); sample of 16 read: 12 different people (the ORCID copied onto a co-author or onto someone else), 4 one
person (name change Kühnel / Langnickel; misspellings). Treatment open (owner). **1c, strict B:** same name key (surname
+ first given name, written out); exactly one corroborated identified candidate; evidence at least 2 shared identified
co-authors, or 1 co-author and a shared OpenAlex institution; for name keys held by 5+ identified people, 2+ co-authors
and an institution; a co-author whose ID is one of the 1b suspects does not count. On the 12,106 unidentified bylines:
**961 linked** (key held by 1 person 730, by 2–4 166, by 5+ 65), 115 ambiguous, 182 initials only, 10,848 stay their own
person (the trial rule would have linked 1,424 + 548). Verification: (a) hide-and-recover, 20,000 identified bylines of
people on 2+ articles: 13,361 recovered, 128 linked to another ID (precision 0.9905; 1.0 where one person holds the key,
by construction; 0.922 / 0.920 for keys held by 2–4 / 5+ people, where most "wrong" links read as one person split by
OpenAlex into two IDs: same name and affiliation); (b) false merges, 20,000 single-article identified people hidden and
removed as candidates: 412 linked to another ID (2.06%, an upper bound: the cases shown are mostly OpenAlex splits of one
person, e.g. Harri Lähdesmäki, Aalto); (c) 30 strict-B links on unidentified bylines read, stratified by name
commonness: 30 plausible, 27 clear (same department, 2–3 shared co-authors), 3 probable (a company acquisition; a
county hospital co-affiliation with the same group). Earlier in the day 21 links of the 2+-co-author or
co-author+institution kind read: all right; 10 weak links (institution only / one co-author): about half doubtful
(CSIRO Data61 vs CSIRO Herston; Penn genomics vs Penn medicine) — the reason for the strict rule. Nothing applied to any
data yet: the author table for M1 is built after the subset choice. [LOG]

**RL-190 · 2026-10-26 · Author identity: name test corrected, methods written (AUTHOR_IDENTITY.md) · AUDIT + DOCS · LIVE**
Owner (2026-10-26): the previous report was too vague; explain the procedures as a methods section, with examples. While
writing it, three faults of the name-compatibility test of RL-189 (`author_linking_v2/orcid_names2.py`) were found and
fixed: (1) a surname found anywhere inside the other's full name counted as agreeing, so "Li, Chen" matched "Liu,
Chen" — now only for surnames of 4+ letters that are at least 60% of the longer one; (2) a fallback accepted any shared
given-name part ("Zhang, Wei" = "Zhang, Wen Wei") — removed; (3) initials were accepted only when one side was all
initials ("C Raina" ≠ "Chandini Raina") — now given names are compared part by part, each pair identical or one the
initial of the other; and names made of the same parts divided differently between the fields ("Varas Pardo, Pablo" /
"Pardo, Pablo Varas") count as one person. Effect: R2 (1b) unchanged (41 IDs kept, 61 dropped, 323 bylines, 291 articles,
2 articles without author); ORCIDs on incompatible names 609 (RL-189's 457 and the earlier 202 superseded). Proposed R3
for them (`author_linking_v2/orcid_conflicts.py`): one person when every name group shares an OpenAlex ID (435 ORCIDs);
else the ORCID stays with the largest name group (68) or, on a tie, with nobody (106); 311 bylines lose the ORCID, 232
keep their own OpenAlex ID, 32 fall under R2, 47 are left without ID (R4 or own person); none dropped by R3 itself.
Methods with all rules (R1–R5), terms, the name test and examples: `fullscale_pipeline/AUTHOR_IDENTITY.md`. [LOG]

**RL-191 · 2026-10-26 · Author identity: R3 decided; the 31 remaining joins read; problem C found; name test extended · AUDIT + DOCS · LIVE**
Owner (2026-10-26): problem A (R2) stays a deletion; problem B (R3) accepted, applied before R2, with OpenAlex's rule (an
ORCID on 2+ bylines of one article is not trusted on that article). The 31 persons left joined across OpenAlex IDs with
different names (pipeline simulation, AUTHOR_IDENTITY.md §6) read: about 15 one person (Duraisamy / "Hemanth, D Jude";
"E, Klang"; Jeff / Jeffrey Hancock; Yuri / Yuriy Vasilev; Duevel / Düvel), about 14 two people, 2 unclear; the two-person
cases come from a case not covered by R2: an OpenAlex ID holding different names with at most one ORCID (**problem C**).
Name test extended: umlauts compared in two forms (dropped and written out; an existing "ue" never shortened, so Xue ≠ Xu,
Jae ≠ Ja — a first version collapsed every "ae/oe/ue" and wrongly joined Wang Mae / Wang Ma, caught by the test pairs
before any count was reported); compound surname in full or in part with identical given names. Recounts: ORCIDs on
different names 554 (722 minority bylines); R2 unchanged (102 / 41 kept / 61 dropped / 323 bylines / 2 articles);
pipeline B then A: 482 ORCID labels removed, 57 IDs / 306 bylines deleted, 190,409 persons, 30 cross-ID joins with
different names. Problem C: 470 OpenAlex IDs, 656 minority bylines; proposed R6 (minority name keeps the ID only if tied
to the main name by institution or co-author; else loses the ID, nothing deleted): 386 keep, 590 lose, of the losers
71.7% at Chinese institutions. Methods updated (§2 additions, §7). [LOG]

**RL-192 · 2026-10-26 · Author identity: problem C decided (deletion D1); full sequence simulated · AUDIT + DOCS · LIVE**
Owner (2026-10-26): R6 as proposed (keep minority names tied by institution or co-author) is vulnerable to false
positives (Aaron Y / Cecilia S Lee: same department and co-authors) and the post-hoc analysis uses author metadata, so
**D1**: per OpenAlex ID with 2+ names that are different people, bylines of every name other than the most frequent are
removed (on a tie, all), the main-name bylines stay. D2 (delete every byline under such IDs, 1,608) rejected: it would
remove researchers with many consistent bylines because of one attached byline (Eyal Klang 44, because of one "E, Klang").
D1 standalone: 976 bylines, 827 articles, 6 left without author; 49% at Chinese institutions. Full sequence
(`author_linking_v2/pipeline_sim.py B_then_A pubmed --C`): R3 482 ORCID labels removed; R2 306 bylines removed (2
articles without author); R6 844 bylines removed (5 articles without author); 241,686 identified bylines, 190,129
persons, 1 cross-ID join with different names left (158 without R3 and R6); 12,150 bylines to R4. In total 1,150
bylines (0.45%) removed, 7 articles leave the working corpus. AUTHOR_IDENTITY.md §7–§8. Nothing applied to data: the
author table is built after the trial subset is chosen. [LOG]

**RL-193 · 2026-10-26 · M1 trial subset: candidate disciplinary subsets tabulated · CODE + METADATA (read-only Entrez) · LIVE**
Owner (2026-10-26): the trial subset is discipline-based (it may show both model-based and subdiscipline-based
communities); explore disciplines, fields, subfields. New `corpus_statistics/nlm_journals_fetch.py`: NLM Catalog data
for all 3,330 NLM journal IDs of the PubMed records (esummary Broad Subject Terms, efetch catalog MeSH; cache
`diagnostics/author_coverage/nlm_journals.json`, untracked): all resolved; 1,686 journals with a Broad Subject Term,
2,994 with MeSH. Two faults of the first version found by the counts and fixed before use: MeSH not parsed (record tag
has attributes) and 605 IDs not resolved (IDs with a leading 0 and the 16-digit 9918…6676 form are not catalog UIDs;
now resolved by esearch [nlmid], like the "R" IDs). New `corpus_statistics/subset_candidates.py`: per article of the
41,640 (`subset_candidates_by_article.csv`, no names) the OpenAlex primary topic (topic/subfield/field/domain), the
fields of its other topics, NLM journal and Broad Subject Terms, year, model families named in its G3 units, byline
coverage (ID or ORCID, OpenAlex institution ID); per candidate (OpenAlex field, subfield with 300+ articles, NLM Broad
Subject Term) `subset_candidates.json`. Model families: `family_map` covers the v2 names only; the v3 matcher's 7,299
term forms and the hub spellings are folded for this table only (vendor lines to their family, BERT/RoBERTa spellings
and checkpoints to bare BERT/RoBERTa, other named models their own family, case and a hyphenated version ignored: ESM-1b,
ESM-2 -> esm); a first count split names on ":" and was corrected before reporting. **Findings.** (1) NLM Broad Subject
Terms are not a usable discipline source: 54% of articles have one, and the largest terms are "Science" (6,132,
megajournals) and "Medicine" (3,050); they serve as a cross-check only. (2) OpenAlex primary-topic fields (all but 65
articles): Medicine 13,120, Computer Science 9,661, Biochemistry/Genetics/Molecular Biology 5,797, Social Sciences
2,495, Psychology 2,255, Health Professions 1,657, Engineering 1,180, Decision Sciences 1,079, Neuroscience 921, others
<500. Boundaries are soft: only 21–58% of an article's other topics fall in its primary field. Medicine is dominated by
one catch-all topic ("Artificial Intelligence in Healthcare", 7,765 articles = subfield Health Informatics, GPT the main
family in 70%). (3) Byline coverage does not separate fields: ID or ORCID 0.95–0.97, OpenAlex institution ID 0.93–0.97
for every field with 300+ articles; so "cleaner data" does not discriminate between disciplines. (4) Model diversity
(effective number of main families, generic-only articles excluded) and subdiscipline structure (effective number of
subfields) pull in opposite directions: Biochemistry/Genetics/MolBio 33.9 families but 1.9 subfields (Molecular Biology
85%; 25 topics with 30+ articles); Computer Science 17.9 / 4.1 (9,661 articles); Psychology 6.9 / 4.5 (2,255; five
subfields of 221–861); Social Sciences 5.5 / 7.8 (2,495); Psychology + Neuroscience 7.5 / 6.4 (3,176); Medicine without
Health Informatics 9.0 / 21.2 (5,355, 7.0 units per article). NLM agreement for Psychology is weak (of articles with a
Broad Subject Term, 19% "Psychology", 26% "Science"); for Biochemistry/Genetics/MolBio stronger (72% have a term,
mostly Computational Biology, Biochemistry, Genetics, Molecular Biology). No subset chosen; options put to the owner. [LOG]

**RL-194 · 2026-10-26 · Trial subset: Psychology chosen; "language model" exposure read; 50-title check · AUDIT (read-only) · LIVE**
Owner (2026-10-26): the trial runs on **Psychology, primary OpenAlex topic only (2,255 articles)**; Biochemistry's
coupling of narrow models to subdisciplines is an expected finding, not a defect, but too large for the trial. Owner's
concern: "language model" in psychology may mean a model of language, not an LLM. Mechanism: in the v2 matcher
"language model(s)" is GENERIC (exact capitalisation, rejected near n-gram / statistical LM / speech recognition /
KenLM-type patterns) but, unlike GPT or Gemini, needs no article evidence, so an article whose only focal hit is this
term enters the corpus. **Exposure:** 190 of the 2,255 Psychology articles (8.4%) have bare "language model(s)" (with
or without "Transformer model") as their only focal evidence, incl. 19 of the 20 Psychology articles before 2020;
corpus-wide 3,573 of 41,640 (CS 1,090, Biochemistry 983, Medicine 435). All 190 read (assistant; context of up to two
units per article; `corpus_statistics/psychology_lm_only_reading.csv`): **A, LLM or pretrained neural LM sense: 96;
B, a computational language model in an older sense (n-gram, ASR language model, word2vec, spaCy/Flair pipelines,
LSTM, open-vocabulary regression on social-media language): 66; C, not a computational model at all: 28** (a parent,
peer or book as a "language model" for a child; a theory such as the EIF "integrative language model"; a regression
"receptive language model" or "single-factor language model"; LIWC called a language model). C are false positives
of the matcher; B are true language models outside the LLM sense (a scope question for the owner). Exposure inside
articles that also name an LLM (single non-LLM units) was not measured. **Field check:** 50 Psychology titles, at least
one per year 2015–2026, rest in proportion (`corpus_statistics/psychology_title_sample.csv`, assistant's interpretation):
39 psychology or adjacent (clinical, cognitive neuroscience, psycholinguistics, mental-health research), 11 not
(robotics 4, NLP / affective computing / computer vision 5, pharmacovigilance 1, science education 1); 7 of the 13
sampled before 2022 are not psychology, 4 of the 37 from 2022 on; weighted by year about 13% of the field is outside
psychology (small sample, wide uncertainty). Definition recorded on request: a G3 unit is one G2 parse unit (a
sentence, or one clause-piece of it; 2% of sentences have 2+ units) of an article, mentioning a focal model term (98%
of units in shard 7; why the other 2% carry no recorded mention is not checked), with its curated parent and cousin hyperedges. [LOG]

**RL-195 · 2026-10-26 · Psychology: "language model" false positives at sentence level; units without a focal mention explained · AUDIT (read-only) · LIVE**
(0) Units without a recorded focal mention: 11,006 of 785,999 G3 units (1.4%); every one has no parent of its own, sits in
a sentence (sid) whose other unit carries the focal term, and holds only cousins attached to that unit's parents: the
owner's 2026-10-21 decision "cousins scoped by sentence" (G3_POSTPROCESSING item 11), not a fault. (1) Owner: false
positives are **demoted** (the mention stops being focal), not removed; an article is removed only if no focal unit
remains. Measured at unit level: in Psychology 2,077 units in 777 articles hold bare "language model(s)", 1,503 with no
other focal mention. Units sorted by context cues (computational: trained, neural, transformer, embedding, ASR, chatbot,
AI, ...; human/statistical: child, caregiver, peer, provide, predicted, covariate, ...); read by the assistant: all 556
units without a computational cue, all 192 with both cues, a random 100 of the 1,329 with computational cues only (0
false positives among the 100). **54 false-positive units in 32 articles** (`corpus_statistics/psychology_lm_false_
positive_units.csv`): people as language models for children; theories ("integrative language model", "cascading
level of language model", a "conceptual language model" of well-being); regression or classification models named by
language ("the Chinese language model", "each individual language model"); "language models the physical world"
(verb); LIWC called a language model; a discrete-event "HMI DES language model". All 54 are units whose only focal
mention is "language model". After demotion **28 articles keep no focal unit** (leave the corpus) and 4 keep other
focal units. Not applied: the targeted G3 rerun waits for the owner's decision on older (non-transformer) language
models, so that demotion is run once. (3) Owner: emotion recognition is psychology and computer science, not a
misassignment; the 50-title tally becomes 41 / 9 (about 10% outside psychology, weighted by year). (4) Field
misassignment: OpenAlex topic `score` does not separate the misassigned sample titles (6 of 9 have ≥ 0.97); the error
sits in the topic -> field mapping (e.g. "Social Robot Interaction and HRI" -> Social Psychology), not in the
work -> topic assignment. Options studied, none implemented (owner). [LOG]

**RL-196 · 2026-10-26 · Psychology: "language model" mentions demoted (targeted G3 rerun) · CODE + CORPUS DATA · LIVE**
Owner (2026-10-26): demote, don't remove; an article leaves only if no focal unit remains; a language model counts when it
is a pretrained neural language model, transformer or comparable ("proceed as you planned"). **Rule**
(`g3_inputs_v3_1/build_lm_demotions.py`, 7abbc386b766), per Psychology G3 unit holding bare "language model(s)" or the v3
hyphenated form (`v3:A6:language-model`, missed by `family_of_term` in RL-195 and found here by an article that kept a
parent): hand-read false positive -> demote; another focal mention in the unit -> keep; strong transformer-era signal ->
keep; specific older-type signal (n-gram, smoothing, HMM, word2vec, LSTM, ELMo, Flair, spaCy, Stanza, GloVe, LSA,
open-vocabulary...) -> demote; weak signal (pretrained, fine-tuned, contextual) -> keep; the article names a model or
LLM -> keep; otherwise the RL-194 article reading (A keep, B/C demote); two hand exceptions recorded in the script. A
first version demoted every unresolved mention without article evidence and would have lost 49 articles read as
LLM-sense; it also let "parameters", "state of the art" and "pretrained word embeddings" count as transformer signals,
and let generic words ("word embeddings", "acoustic") demote pretrained-LM sentences; all corrected before the run (0
LLM-sense articles lost, 1 older-type article kept: a masked LM, transformer under the rule). One more false positive
found through the article label ("the trained receptive language model" = a teaching framework): 55 false-positive
units in total. Units: 2,096 in Psychology; demote 307 units in 307 sentences (55 false positives, 252 older type), keep 1,789; no
sentence mixes decisions. List `PG/g3_inputs_v3_1/lm_demotions_psychology.tsv` (7ff49e888f70; tracked copy). **G3:**
`g3_curation_v2.py` gains `--extra-rejections FILE` (rows added to term_rejections.tsv's, sha recorded in the report;
without it unchanged: self-test 179/179; script 87dd1a3a4143, mirrored to PG/scripts/g3_v2/). **Targeted rerun**
(`g3_v2/lm_demotion_run.py`, b618da64655e): the 120 affected articles from their 44 G2 shards, curated twice into
`PG/g3_v2_lm_demotion/{control,demoted}/` with each shard's positions file; **control = production** for every unit,
article and occurrence row of these articles in all 44 shards; demoted differs only in the 307 sentences (313 units no
longer written: the demoted units and 6 focal-free siblings that were cousins of them; none left as a focal-free unit),
**93 articles valid -> invalid_no_parent** (64 older-type, 28 false-positive, 1 hand), as predicted
(`g3_v2/lm_demotion_check.json`). Production `PG/g3_v2/` unchanged; the M1 trial builder takes the 120 articles from
`PG/g3_v2_lm_demotion/demoted/`. Psychology after demotion: 2,162 articles. Owner also (2026-10-26): mental-health
detection is psychology; field review of the 2,162 to be done in two steps (assistant judges on title, keywords, journal,
abstract when unsure; owner reviews the assistant's false positives). Rest of the corpus not treated (the same matcher
gap exists there, RL-194). [LOG]

**RL-197 · 2026-10-26 · Psychology field review, step 1 (assistant) · AUDIT (read-only) · LIVE**
Owner (2026-10-26): two-step review of articles misassigned to Psychology; step 1 the assistant judges each article on
title, keywords and journal, reading the abstract (first 150 words, `retrieval/gap_f2_excerpts.header_parts`) when
unsure; step 2 the owner reviews the assistant's flags. Owner rulings applied: HRI / social robotics, emotion recognition
and mental-health detection are psychology. Criterion fixed before reading (inclusive): psychology when the subject
involves human or animal mind, behaviour, cognition, emotion, mental health, development, learning, perception, social
interaction or health behaviour, whatever the methods. All 2,162 Psychology articles left after RL-196 read in 8 batches;
99 unsure read with abstracts. **2,095 keep; 67 flagged** (`corpus_statistics/psychology_field_review.csv`): tier A, 20 with
no psychological subject visible (e.g. ergonomics motion capture, cockpit taxonomy, actigraphy and sleep-scoring
methods, flight-data deviations, refugee infectious-disease care); tier B, 47 borderline (sleep/pain medicine 8,
medical/veterinary education tools 12, driving technology 6, LGBTQ+ sexual-health services 7, health informatics
outside mental health 6, Kansei design 3, other 5). 191 articles had no abstract and 160 no keywords. Supersedes the
RL-194 50-title estimate (≈13%, judged before the owner's rulings): now 0.9% clear, 2.2% borderline. Nothing removed;
awaiting the owner's review. [LOG]

**RL-198 · 2026-10-26 · Psychology trial list; demotion documented · CODE + DOCS · LIVE**
Owner (2026-10-26): (1) document the demotion and its rules in the pipeline; (2) keeping, as cousins, clauses of a
sentence that has focal hyperedges although they lie in no parent is fine (recorded at G3_POSTPROCESSING.md §8 item 11);
(3) field review step 2: owner's decisions pushed to GitHub (commit d8fcbae, `psychology_field_review.csv`): of the 67
flags, **20 drop** (tier A 12: ergonomics motion capture, automated sleep scoring, unsupervised ML in sleep research,
actigraphy algorithms, sleep pattern identification, computer vision syndrome, children's ocular health, posture
evaluation, genomic blockchain, voice-AI competencies, refugee infectious-disease care, microbial art; tier B 8: pain
classification from physiological signals, chronic-pain Twitter cohort, psychedelics for chronic pain, STI-intervention
ethics, transgender cancer care, STEM AI mentors, driver drowsiness classification, urban park camping), 45 keep
(two spelled "kep", read as keep), **2 still "flag"** (PMC13523860 sleep in arthritis, PMC13601330 manikin robots:
kept for now, `psychology_trial_pending.csv`). New `corpus_statistics/psychology_trial_subset.py` → **trial list
`psychology_trial_pmcids.txt`: 2,255 − 93 (demotion) − 20 (field review) = 2,142**; `psychology_trial_exclusions.csv`
(113 rows, stage and reason). Documentation: `g3_inputs_v3_1/README.md` (RL-196 addition: file, why, owner rules, rule
order, corrections), G3_POSTPROCESSING.md §8 item 12 (mechanism, targeted rerun, checks, how M1 reads it), PIPELINE.md
G3 row, design doc addendum 2026-10-26 (trial subset). [LOG]

**RL-199 · 2026-10-26 · Field review: the 2 pending articles dropped · CORPUS LIST · LIVE**
Owner (2026-10-26): PMC13523860 (sleep measurement in arthritis) and PMC13601330 (retired medical manikins as a
platform for assistive robots) drop; set in `psychology_field_review.csv`, `psychology_trial_subset.py` rerun: 22 field-
review drops, **trial list 2,140** (`psychology_trial_pmcids.txt`), 115 exclusions, none pending. [LOG]

**RL-200 · 2026-10-26 · Data preparation for the Psychology trial: institutions to organisations, the author table · CODE + METADATA (read-only OpenAlex, ROR) · LIVE**
Owner (2026-10-26): proceed with data preparation in the order judged expedient; affiliations are merged at the
university / institution level, units of one university becoming that university, likewise research institutes and
departments of a corporation. OpenAlex key given in the dialog, used only in the environment of the commands, written
to no file, git or memory. **Institutions:** new `corpus_statistics/institutions_fetch.py`: OpenAlex records of all
16,708 institutions on working-corpus authorships plus ancestors and named parents (17,328 records, 2 gone; cache
`diagnostics/author_coverage/institutions_openalex.json`, untracked). In Psychology 2,716 institutions, 589 with an
OpenAlex parent; OpenAlex parents mix the organisation with umbrellas (UCLA → University of California System, UCL →
University of London, Max Planck Institutes → Max Planck Society, NIH → HHS, hospitals → regional governments). New
`corpus_statistics/institution_organisations.py`: each parent entity (449 in Psychology) put in a category (organisation
/ healthcare / system / research society / government / umbrella) by type and name rules plus read hand lists; only
organisations absorb all units, hospitals absorb their research institutes, foundations and same-name sites; joint units
(2+ organisations) and teaching hospitals (university + health-system parents) stay themselves; two read false parents
(AP-HM, CHRU Brest). Two faults of the first version found by reading every merge and fixed: a health system absorbing a
medical school (Baylor → Harris Health) and affiliated teaching hospitals read as owned (Brigham and Women's → Tufts,
JPS, Policlinico Milano, GHU Paris Nord). **Result: 2,716 institutions → 2,570 organisations** (165 merged, 31 joint units,
7 teaching hospitals, 2 hand); mapping `institution_organisations_psychology_trial.csv`, parent categories
`institution_parent_categories.csv`; alternatives for the owner `--merge-societies` (2,532) and `--merge-health-systems`
(2,520). **Bylines without an institution ID** (Psychology: 632 of 11,181, 627 with text): `affiliation_text_match_test.py`
(read-only): ROR affiliation matching 44 of 413 strings, about 70% precise (13 wrong, read); in-corpus full-name match 27
strings, 32 bylines (0.3%), about 25 correct; proposed: no affiliation tie for them (owner). **Author table:** new
`corpus_statistics/author_linking_v2/author_table.py` applies 1d, R3, R2, R6/D1, R1, R4 to the whole working corpus v2
(pipeline_sim.py step code unchanged; R4 strict rule with persons of the cleaned bylines); reproduces the simulation
exactly (R3 482; R2 89/57 IDs, 306 bylines; R6 438 IDs, 844 bylines; 241,686 identified, 190,129 persons; 12,150 to R4;
7 articles without author); R4 970 linked (961 when all 102 R2 IDs were treated as untrusted), 111 ambiguous, 182 initials,
10,887 own persons; 201,309 persons. Table `diagnostics/author_coverage/author_table_v2.jsonl` (untracked, identifiers),
summary `author_table_v2_summary.json`. Psychology: 11,136 kept bylines, 10,051 persons (799 on 2+ articles), 2,564
organisations (1,037 on 2+ articles). `psychology_trial_subset.py` stage 3: PMC12548980 lost its only author (R6) and
leaves → **trial list 2,139**; 4 articles without a PMID (no byline backbone) pending. **A3 part 2 deferred (proposed):**
`retrieval/hub_spelling_scan.py --dump` rerun (same counts as RL-184): 689 lost sentences in 307 valid articles, of which
14 in the Psychology trial. Methods: AUTHOR_IDENTITY.md §9 (R5 operational, open questions 1–4) and §10 (the table). [LOG]

**RL-201 · 2026-10-26 · Owner decisions on the organisation merge; the 4 no-PMID articles checked · CODE (no network) · LIVE**
Owner: (1) national research organisations are not merged (an institute can signal a sub-disciplinary identity);
(2) health systems are merged (one body with branches); (3) the French experimental universities (PSL, Paris-Saclay, UGA)
stay groupings; (4) the 4 Psychology articles without a PMID take their authors from OpenAlex (option a).
`corpus_statistics/institution_organisations.py`: a health-system parent now absorbs its hospitals (child type
healthcare) besides its institutes and foundations, never a university, school, company or government body; a teaching
hospital goes to its health system and is never absorbed by its university (none: stays itself); the earlier rule kept
as `--separate-hospitals` (reproduces the earlier `institution_organisations_psychology_trial.csv` byte for byte, checked).
The crude earlier alternative `--merge-health-systems` (health care as an ordinary organisation) is removed: read, it
merged Icahn School of Medicine into Mount Sinai Health System, Baylor College of Medicine into Harris Health, NIHR
Oxford BRC (government) into its trust, and Policlinico Milano into the University of Milan. **Result: 2,716
institutions → 2,519 organisations** (239 merged, 32 joint units, 2 hand); 77 institutions, 267 bylines changed. Largest:
AP-HP (7 hospitals), Yonsei (3 Severance sites, via its health system), VA New England, Copenhagen University Hospital
(3 each); teaching hospitals: Brigham and Women's → Mass General Brigham, JPS → JPS Health Network, GHU Paris Nord →
AP-HP, SingHealth Duke-NUS AMC → SingHealth, NCT → University Hospital Heidelberg, Ottawa Hospital Research Institute →
Ottawa Hospital; two VA centres with parents in two bodies stay themselves (5 bylines). **No-PMID articles, checked
against the PMC header (author count and ORCIDs, cached in headers.json; no names cached):** PMC10062685 4 / 4 OpenAlex
authorships, PMC11815263 2 / 2, PMC13355595 13 in PMC / 11 in OpenAlex, PMC13443809 5 / 4 (and no institutions on any
OpenAlex authorship); the cached OpenAlex authorships carry no ORCIDs to compare. Two of four disagree in number with the
publisher's record: question back to the owner before they enter the author table. Methods: AUTHOR_IDENTITY.md §9. [LOG]

**RL-202 · 2026-10-26 · Bylines of the 4 no-PMID trial articles from the PMC header · CODE + METADATA (Entrez efetch db=pmc, 4 requests) · LIVE**
Owner: option (a), authors from OpenAlex, checked against the publisher's record. New `corpus_statistics/pmc_header_bylines.py`:
the PMC header's personal authors (JATS contrib-type="author") take PubMed's place as bylines, aligned in order with the
OpenAlex authorships by author_coverage.py's own align(); the header's ORCIDs are the publisher's (pm_orcid, rule 1d);
affiliation text without labels and grid IDs. Result: **21 of 21 authors aligned, all with an OpenAlex ID; 12 publisher
ORCIDs, all equal to OpenAlex's, none differing; 17 with an OpenAlex institution** (PMC13443809's 4 have none: no
affiliation tie, as decided). RL-201's count gap (13 vs 11, 5 vs 4) was an artefact of headers.json's n_author_lines,
not missing authors: the full headers list 11 and 4 authors. Wired in (when the file exists): `author_linking_v2/links_v2.py`
(so author_table.py) and `institution_organisations.py`. Rebuilt: author table 255,007 bylines (+21; the first 254,986 rows
byte-identical), every rule count unchanged, R1 241,707 identified, 201,325 persons (+16: 5 of the 21 are persons already on
other articles); organisations 2,717 institutions → 2,520; trial list 2,139, nothing pending. Files untracked (names):
`diagnostics/author_coverage/bylines_v2_pmc_header.jsonl`, `pmc_header_xml/`. [LOG]

**RL-203 · 2026-10-26/27 · A3 part 2: sentences lost upstream by the v3 matcher recovered (P2 → P6 → P7 → G2 → G3) · CODE + CORPUS DATA + PRODUCTION RERUN on incline + RE-AUDIT · LIVE**
Owner (2026-10-26): "I confirm A3 part 2. I think we can include the relevant sentences/articles into the trial."
**Re-measured first:** RL-184's scan ran the matcher without article evidence (anchored=False), so names that need it
(GPT, Gemini, Llama …) counted as missed; checked against the merged corpus (`PG/g2_v3_2/focal_sentences_v2.jsonl`),
223 of the 689 sentences were already in it; 466 were really missing (Psychology trial: 33 in 11 articles).
**Matcher** `retrieval/focal_terms_v3_1.py` (c3141bb211ba; mirror in `pmc_preprocessing/`): v3 plus G3's own `hub_hits`
and `hub_families.txt` (RL-185), loaded from g3_curation_v2.py, so P2 and G3 cannot diverge; hub spellings count as
article evidence; self-test 30/30 (v3's 23 unchanged). G3's rule catches 383 of the 466; the other 83 are spellings G3
does not read as model names either (hfl/chinese-roberta-wwm-ext, roberta_chinese_large, finbert-tone, but also
www.google.com/gemini, an npm command, ESM feature names): left out, a possible later rule extension.
**P2** with v3.1 on both corpora (`LCS/a3p2/run_p2.sh`, same launch as RL-165; 637 s + 16 min), compared by sentence id
with the P2 v3 records (`retrieval/a3p2_prepare.py`, 5d35da4cf01f): **424 additions, 0 sentences lost**; 637 focal
sentences only gained a hub term (no new sentence; G3 already reads those). **Read by the assistant, all 424:** 45
rejected (`LCS/a3p2/rejected.tsv`): 43 false hits — 2-opt/3-opt route operators 20, "-optimized" compounds 12 (an error
in `hub_families.txt`: "optimized" is listed; in the production G3 output it produced no mention, so no change there),
chat-optimized 3, opt-in/opt-out 2, llama-index/llama-parse 2, bert-as-service, a stray "Bert" line, Grover (a person),
GPN (graph pointer network) — and 2 AI-use statements (owner: statements are not analysed). **379 sentences, 180
articles.** **P6** locally on incline (`retrieval/a3p2_p6.py`, 34ca4f2164f2, copy of inc_p6.py with the v3.1 matcher;
`LCS/a3p2/run_p6.sh`, 10 shards, 25 min): 180 articles, no errors. **P7** (`retrieval/a3p2_p7.py`, edb1b4a5bd38):
inc_p7.py reused unchanged (p7b assembly, P7, remap, comparison), ids frozen against `PG/g2_v3_1/`'s works; the new
sentences are added to the existing P6 records, existing sentences untouched. Reproduction check first (no addition):
12,690 of 12,690 REF ids kept, 816,678 existing sentences unchanged, 0 changed. Real run: 12,690 ids kept, 1 new work,
816,678 unchanged. **Error found and fixed:** the first P7 run also re-added 9 sentences the earlier cleaning had
un-flagged (7 AI-use statements, 2 Stage B), because the P6 rerun starts from uncleaned P2 flags; only the accepted P2
additions are now added (first run kept as `LCS/a3p2/p7_first_run_9_cleaned_sentences_readded/`). One addition was
already in the corpus through coreference with the same hash_final: existing parse kept. **G2** (`retrieval/a3p2_g2.py`,
00db62c4bcb4; inc_g2_dash.py, the wrapper of every existing parse): 378 sentences; first parse: G2's hyphen rule joined
7 hub spellings (deproberta-large-depression -> deproberta_large_depression) so G3 could not read them; fixed as RL-167
did for v3 names: the keep-whole list is RL-167's plus the 162 hyphenated hub spellings of the additions
(`LCS/a3p2/focal_surfaces_v3_1_hyphenated.txt`, through a new optional `INC_G2_SURF` override in inc_g2.py, 820eba61627d;
default unchanged); reparse: 377 ok, 1 non-prose (a figure caption), 377 of 377 prose sentences keep their name.
Positions (g2_positions.py unchanged): 383 of 383 units exact. **Merge `PG/g2_v3_3/` + `g2_v3_3_pos/`:** 49,346
articles, 817,056 sentences (+378), 826,081 units (+383); checks 0 problems (`check_report.json`). **G3** (g3_curation_v2.py
aed7ea878aaa: SHARDS and POSITIONS now g2_v3_3; merge_g3_v2.py and lm_demotion_run.py likewise; self-test 179/179):
50 shards on incline (`PG/g3_v2_run_rl203.sh`, 10 parallel), all exit 0, merge OK, **audit 0 problems**; RL-186 output
kept as `PG/g3_v2_rl186/`. Articles: valid 41,753, invalid 640, excluded 6,953 — **no status change**; units 785,999 ->
786,363; only articles of the 180 changed (176; no other article differs in any G3 file). **Psychology:** the
language-model demotion list rebuilt on the new output is byte-identical (307 sentences, 120 articles; unit decisions
identical); the targeted demotion rerun (old kept as `PG/g3_v2_lm_demotion_rl196/`) reproduces its report (313 units,
93 articles out); trial list unchanged, 2,139. **The trial gains 33 sentences in 11 articles** (units 486 -> 518):
claude_sonnet_4_5 19, grok_4_fast 17, claude_opus_4_5 7, grok_4 7, all_distilroberta_v1 4, gpt_oss 3, mental_bert 3,
claude_sonnet_3_7 3 … The CSF check (check_csf_g3_v2.sh) pins the RL-186 script and reference; not renewed. [LOG]

### RL-204 — 2026-11-01 — two Psychology trial articles removed: "GPT" = Grooved Pegboard Test

PMC10395525 and PMC11742816: every focal atom is "GPT" (gpt, gpt_1 … gpt_5), and the text shows it is the Grooved
Pegboard Test ("five consecutive trials of the GPT (i.e., GPT1, GPT2, …)"); no language-model content. Owner decision
(2026-11-01): drop them. Removed from `corpus_statistics/psychology_trial_pmcids.txt` (2,139 -> **2,137**), added to
`psychology_trial_exclusions.csv` (stage "3 focal false positive"). G3 output unchanged. **Found for the full corpus, not
acted on:** a text search of `PG/g3_v2/g3_test_v2.jsonl` for "GPT1, GPT2" / "pegboard" also finds GPT as a gene
(glutamic-pyruvic transaminase; PMC11300913, PMC8824882, PMC11070440, PMC13460857, PMC8675480) and the pegboard test
(PMC13369993); a systematic homonym screen for "GPT" is needed before the full-scale M1. [LOG]

### RL-205 — 2026-11-01 — third pegboard article removed; Grover false positives removed by hand

- **PMC12999586** removed from the Psychology trial (2,137 -> **2,136**; `psychology_trial_exclusions.csv`): "Grooved
  Pegboard Test (GPT)"; its other focal atoms, Acoustics-GPT and Luminescence-GPT, are regression variables. Owner rule
  of 2026-11-01 (RL-204: drop articles where "GPT" means something else). A screen of all trial texts for
  pegboard / transaminase / gene markers found no other case (PMC13284561 names transaminase but its focal atom is
  "language models").
- **Grover** (owner, 2026-11-01: remove false positives by hand, keep the model; remove sentence units / articles left
  with no focal atom). All 362 corpus sentence units with a "grover" focal mention in `PG/g3_v2/g3_test_v2.jsonl` were
  read (none in the demotion overlay). Upper-case GROVER is always a model (fake-news generator, molecular graph model,
  DNA model). The false positives are 15 units in 11 articles: authors (Grover et al., Grover and Kar, Grover and
  Leskovec, Grover Roos et al.), acknowledged persons, and Grover's quantum search algorithm / bound. Listed in
  `corpus_statistics/focal_false_positive_units.csv`. Applied by the builder through `m1/model_name_map.py`
  `NOT_MODEL`: 14 units lose their only focal atom and are removed; 1 unit (PMC11810639) keeps its other focal atoms;
  no article is left without a unit. Trial: PMC12961534 and PMC13318610 lose one unit each. G3 output unchanged. [LOG]

### RL-206 — 2026-11-01 — chunk12v3 full build, Psychology trial (owner's permission)

`fullscale_pipeline/m1/chunk12v3.py --w both`, incline37, output `/mnt/hum01-rds/Basov/p91688di/m1_chunk12v3/psych_trial_v2/`
(manifest with input hashes inside). 254 s. Run 1 (`psych_trial_v1/`) found brute force and prefix filter with the same
156,291 W ties but 16 values differing by ≤2.2e-16 (summation order made sim(i,j) ≠ sim(j,i) in the last bit); fixed
(pair taken in index order, `math.fsum`; symmetry test added, 44 checks pass) and rerun: W identical. Every other matrix
of v1 and v2 is identical; v1 kept for the record (may be deleted).
Counts: 2,136 articles; 97,850 child hyperedges; 35,983 parent hyperedges; 2 units dropped (the trial's Grover units);
595 units without a parent of their own kept for their cousins (4,916 child×parent pairs); child×article 175,086 ties;
child×parent 231,223; W 156,291 ties, 68,755 child hyperedges (70.3%) with at least one; persons 10,052, bylines 11,131;
organisations 2,511; journals 384; article×article 1,107 pairs; missing rows: author×affiliation 582 persons,
article×affiliation 33 articles, article×journal 4. Earlier layer-1 scripts looked up cousin parents within the unit,
so their child×parent figures (225,108 ties) left out the 4,916 pairs above. [LOG]
*[CORRECTION 2026-11-01: the omission is larger. Recount with the earlier method on the 2,136 articles: 225,036 cells
(−72 from the 3 removed articles); the same with co-occurrence ties looked up in the whole sentence: 231,292 (+6,256).
The 4,916 are only the units without a parent of their own; the other 1,340 are cousin hyperedges whose sentence has
parent hyperedges in another unit as well as in their own. The builder's 231,223 is 69 below 231,292 because of its
identity rules (model-name map, parent keys rebuilt, the 2 Grover units).]*

### RL-207 — 2026-11-09 — chunk12v3 rebuild with raw counts (psych_trial_v3) and the hold-out draw

`fullscale_pipeline/m1/chunk12v3.py --w prefix`, incline35, output `/mnt/hum01-rds/Basov/p91688di/m1_chunk12v3/psych_trial_v3/`,
56 s. Builder extended to also save the raw ingredients the fit needs to recompute the weights per hold-out group from
visible cells (decided 2026-11-03): `raw_child_article_tf`, `raw_parent_child_nested`, `raw_parent_child_cousin`,
`raw_P2_author_affiliation`, `raw_P3_article_affiliation` (before idf, log and row normalisation). Every weighted matrix,
W, idf vector, index and missing-row record is identical to v2 (max abs difference 0); builder tests: 44 pass.
Hold-out drawn once by `fit/data.py draw_holdout` (seed 107), saved to `psych_trial_v3/holdout/` with a manifest, 49 s:
eligible ties all placed (child×article 86,463, 8,392–8,855 per group; child×parent 148,763, 14,705–15,033;
author×affiliation 4,741, 442–496; article×affiliation 4,071, 384–445); hidden empty cells per group 1,000,000
(child×article, child×parent, author×affiliation) and 527,458 (article×affiliation, ⌊10%⌋ of 5,274,582, so the 10 groups
cover all but 2 of its empty cells); drawn uniformly without replacement (exact rank mapping; a first rejection-sampling
version stalled on the affiliation matrix and was stopped before finishing, its partial output deleted). [LOG]
*[2026-11-09, owner's permission: `psych_trial_v1/` and `psych_trial_v2/` deleted; v3 holds every v2 file unchanged plus the raw counts and the hold-out. v2's manifest (the only record of the brute-force W check, W identical) kept as `psych_trial_v3/manifest_v2_build.json`. Earlier references to `psych_trial_v2` paths in the design doc and `holdout_measure.txt` now point to deleted files; the same matrices are in v3.]*

### RL-208 — 2026-11-09 — code-check world, first run (26 fits) and step-size / identifiability probes (incline35)

`fit/run_code_check.py`, 4 parallel processes, ~20 min; results `fullscale_pipeline/m1/fit/results/code_check_2026-11-09/`
(synthetic data only). Every pass criterion failed for both starts. Diagnosis by 14 probe fits (`probes/`):
(1) the code is correct: started at the planted truth (noiseless, squared error) the fit stays there (relative error 1e-4,
every matched cosine ≥ 0.99999); (2) the toy's single Adam learning rate (0.01 for every parameter) is too large for
parameters of scale ~1e-3 (core matrices on Frobenius-normalised data): from the truth, the Poisson/KL fit drifts away
(child×article within share 0.84 → 0.05); step sizes scaled to each block's RMS keep it there (0.83, cosine 0.98);
(3) the planted child-only community was unidentifiable by construction (tied only to community 0's rows, so it equals
an extension of community 0; NNDSVD merged it, cosine 0.009) — a flaw of the world, not of the code; (4) random starts
reach low loss (relative error 0.008) with communities mixed across facets (cosines 0.4–0.8; child×article within
share 0.31 vs 0.84 planted); NNDSVD starts recover the aligned communities (without the flawed community: cosines
0.85–1.0, within share 0.99 vs 0.98) but had not converged by 2,000 epochs. The verdict step itself failed on a numpy
boolean (fixed); the first run's cosine measure normalised each facet's columns, which made absent communities read as
uniform columns (fixed: columns weighted by their column weights). [LOG]

### RL-209 — 2026-11-09/10 — code-check world, round 2 (56 fits, owner's approval; incline35, 37 min)

`fit/run_code_check2.py`, 14 workers, nohup; results `fullscale_pipeline/m1/fit/results/code_check_round2_2026-11-09/fits.jsonl`.
Corrected world (child-only community tied to articles of community 0 and parents of community 2); per-block step sizes
(fraction × RMS of each block's start), fractions 0.01 / 0.03, epoch limit 5,000; arms NNDSVD start, random start,
random start + O3 candidate (λ 0.1, 1, from epoch 0). A duplicate copy of the run was launched by mistake and stopped
after ~3 min, before it wrote anything. Results: started at the planted truth, both noisy worlds stay there (cosine
0.995 / 0.999, child×article within share 0.85 / 0.84 vs 0.84 planted); no arm passes the noiseless criterion: NNDSVD
starts reach relative error 0.002–0.003 and recover 5 of 6 communities (cosines 0.75–1.0) but never the weak child-only
community (cosine ≈ 0.016; child×article within share 0.73–0.80); random starts reach lower loss (0.0004) with
communities mixed across facets (cosines 0.02–0.49; within share 0.12–0.42); O3 at λ = 1 drives the within share to
1.00 without recovering the communities (cosines 0.01–0.64, some communities absent from child×article) and worsens
the fit (relative error 0.2); fraction 0.03 destabilises the KL fits; NNDSVD with squared error needs ~2,700 epochs
(0.03) to > 5,000 (0.01). [LOG]

### RL-210 — 2026-11-10 — code-check world, round 3: hybrid start (12 fits, owner's approval; incline35, 17 min)

`fit/run_code_check3.py` (nohup, setsid); results `fullscale_pipeline/m1/fit/results/code_check_round3_2026-11-10/`.
Start = NNDSVD on a seed-specific 80% subsample of the visible anchor ties, propagation unchanged; round-2 world and
settings (per-block steps, fraction 0.01, limit 5,000). Start diversity between seeds (mean relative difference of the
start values): 10.8% vs 2.6% for plain NNDSVD. Alignment kept: child×article within share 0.73–0.91 (plain NNDSVD
0.73–0.80; planted 0.84); four communities recovered as with plain NNDSVD (cosines 0.76–1.0). New: in 4 of 12 fits
(seed 2 in three worlds, seed 1 in the noiseless squared-error world) the seeds land in a different solution where
community 0 and the child-only community share members (cosines 0.34–0.35 and 0.37–0.39) instead of the child-only
community being absorbed (0.016) — an alternative solution plain NNDSVD seeds never showed. Noiseless criterion still
not met (relative error 0.002–0.008; squared error not converged at 5,000 epochs). [LOG]

### RL-211 — 2026-11-10 — code-check world, round 4: learning rate recomputed every step (24 fits, owner's approval; incline35, 23 min)

`fit/run_code_check4.py` (nohup, setsid); results `fullscale_pipeline/m1/fit/results/code_check_round4_2026-11-10/`.
Per-block rate = fraction × the block's current RMS, every step (floor 1e-3 × starting RMS), fractions 0.01 / 0.03,
hybrid start, round-2 world. At 0.01 the recomputed rate behaves like the start-fixed rate of round 3 (same solutions
per seed, within share 0.70–0.81; squared error slightly less precise in 5,000 epochs, relative error 0.009–0.013 vs
0.005–0.008). At 0.03 squared error improves (noiseless relative error 0.0012–0.0041, the best so far; Gaussian
converges in 2,100–3,200 epochs) while KL degrades (noiseless relative error 0.38–0.59, within share 0.41–0.51;
Poisson 0.48–0.52). Block sizes (RMS) end at nearly the same values under both losses (differences ≤ ~15%) and change
during a fit by up to ~2× (child×article core 0.145 → 0.24–0.28; social cores and journal memberships × ~0.6).
Which communities are recovered depends on the seed's start, not on the rate rule. [LOG]

### RL-212 — 2026-11-10 — K* + 1 fits (2 fits, decided 2026-11-08/10; incline35)

`fit/run_kplus1.py`; results `fullscale_pipeline/m1/fit/results/kplus1_2026-11-10/kplus1.json`. Noiseless world (6 planted
communities) fitted at K = 7, hybrid start, recomputed per-block rate (squared error 0.03, KL 0.01); both converged
(4,441 / 4,395 epochs; squared-error loss 1e-5). The extra column is **not** empty: all 7 communities carry child×article
ties (presence of the smallest 0.25–0.31), with or without floor-level core cells read as 0; only under KL is one
community empty in article×journal (and so in the journal facet). Planted communities matched as at K = 6 (cosines
0.70–1.0) and the child-only community is still not recovered (0.03 / 0.001). Interpretation: with a free core matrix per
relation an extra column can split or extend a planted community and still fit exactly, so "the extra column is
flagged empty" was not a well-posed pass criterion. [LOG]

### RL-213 — 2026-11-10 — CSF3 rehearsal (owner submitted; jobs 24541040 [3 array tasks], 24541041 [aggregation])

`fit/slurm/rehearsal.sh` from login3; 17 jobs (16 tiny real-data fits, K = 3, 21 epochs; 1 deliberate failure); all ran on
node1282 (code e7280e5, clean), 20:22–20:25. 16 fits wrote spec/result/UZ/measures/entity to
`/mnt/hum01-rds/Basov/p91688di/m1_fits/rehearsal/` (RDS mounted on compute nodes); the failure was caught and written to
error.json, the other 7 fits of its task... (task 2 held only the failing job) — every other task finished; the dependent
aggregation ran after the array and wrote `_aggregate.json` (16 finished, 1 failed, 0 unfinished; both loss cells with 2
groups scored, every check counted, between-group stability). 54–57 s per fit (mostly loading and measures).
Cross-machine: two of the fits re-run on incline35 give bit-identical loss histories (max difference 0). [LOG]

### RL-214 — 2026-11-10/11 — checkpoint 3 on CSF3 (owner submitted; jobs 24541295 [9 array tasks × 8 fits], 24541296 [aggregation])

`fit/slurm/checkpoint3.sh`: 72 real-data fits (approach 1, hold-out group 1, K = 5 and 20, 3 seeds, terms off), tasks ran
20:34–01:18 (≈ 4.7 h wall), all 72 fits finished, no errors, memory 64 GB per task; outputs
`/mnt/hum01-rds/Basov/p91688di/m1_fits/checkpoint3/`; analysis `fit/checkpoint3_analysis.py` →
`fit/results/checkpoint3_analysis/checkpoint3_analysis.json`. Findings: (1) time per fit (hybrid, float64): K = 5 1,200–3,700 s,
K = 20 11,300–15,800 s (≈ 3 s per epoch at K = 20, about twice the 1.4 s measured for the loss alone on incline; not diagnosed);
the earlier estimate (≤ 2 h at K = 20) was too low. (2) Fraction rule: KL 0.02 and 0.03 stable at K = 5 and 20 (0.03 reaches
a lower loss and converges 3/3 at K = 20 where 0.01 does not converge in 5,000 epochs), contrary to the code-check world;
squared error fails the held-out criterion (S3) at 0.02 and 0.03, at both K. (3) Starts: random start mixes communities
across facets (child×article within share 0.04–0.16 vs 0.55–1.00 for NNDSVD and hybrid) with held-out AUC equal to or slightly
above the hybrid's; hybrid seed-to-seed stability lower than plain NNDSVD in 3 of 4 loss × K cells (chance-adjusted Track B hybrid 0.27–0.50, plain 0.18–0.86; the exception is squared error at K = 5: 0.27 vs 0.18);
random-start KL fits at chance (0.06–0.07). (4) Held-out squared error: random-start fits equal the zero-prediction error
(captured share ≈ 0.00), NNDSVD-type fits are above it (child×parent captured share −0.56 to −3.7), AUC 0.95–0.97 for all.
(5) float32 vs float64: final loss ≤ 1e-5 relative, epochs equal ± 1, membership agreement 0.999–1.000 (raw) vs seed-to-seed
chance-adjusted 0.2–0.5, convergence counts equal, 27–46 % faster. [LOG]

### RL-215 — 2026-11-11 — held-out squared-error decomposition of the checkpoint-3 fits (owner's permission; incline35, no new fits)

`fit/heldout_decomposition.py` → `fit/results/checkpoint3_analysis/heldout_decomposition.json`. The parts (hidden-tie error,
scaled hidden-empty-cell error) reproduce the stored scores (max relative difference 7.6e-8). Scale factors of the empty-cell
part: 20.9 (child×article), 352.1 (child×parent). Findings (group 1, approach 1, 3 seeds): (1) all fits predict ≈ 0 for
most hidden ties (median x̂/x = 0.002, also under KL); Σx̂/Σx = 0.08–0.11 (child×article), 0.004–0.13 (child×parent); hidden-tie
error is 0.91–0.92 (child×article) and 0.99 (child×parent) of the zero-prediction error although AUC is 0.95–0.97.
(2) Squared-error NNDSVD/hybrid fits on child×parent exceed the baseline: hidden-tie error 1.46–3.28× and scaled empty-cell
error 0.03–2.45× the baseline (K = 5 / 20); in the K = 20 hybrid fit 1.7–1.9 % of hidden ties are over-predicted (largest
x̂/x 34 at fraction 0.01, 60 at 0.03; top 1 % of hidden ties carry 8 % / 24 % of the tie error), and the top 0.1 % of
hidden empty cells (≈ 1,000 of 1 M) carry ≈ 99 % of the empty-cell Σx̂², the largest prediction (0.0052 / 0.0176) exceeding
the largest hidden tie value (0.0076 at 0.03). Over-predicted ties belong to sparsely tied child hyperedges (median 4 ties
vs 64). (3) KL fits: no such overshoot (largest x̂/x 3.8, largest empty-cell prediction 3e-4). (4) Squared-error held-out
score by fraction (hybrid, mean ± SE): K = 5 0.0239 ± 0.0003 / 0.0248 ± 0.0003 / 0.0295 ± 0.0040; K = 20 0.0281 ± 0.0016 /
0.0538 ± 0.0105 / 0.0699 ± 0.0154. Cause of the concentrated cells not established. [LOG]
*[CORRECTION 2026-11-12 to RL-214 point (4) and the dialog of 2026-11-11: random-start fits do not "equal the zero-prediction
error". Combined semantic captured share (1 − score ÷ zero-prediction score 0.02288): random 0.015–0.023; KL fits from NNDSVD
or hybrid starts 0.000–0.021 — the same level; only squared-error NNDSVD/hybrid fits fall below it (−0.29 to −2.06). The 0.004
quoted was the child×parent captured share alone, where random fits are at the baseline. Checked from heldout_decomposition.json.]*

### RL-216 — 2026-11-12 — KL fraction extension on CSF3 (owner submitted; 18 fits) + two checks without fits (incline33)
**KL fraction extension** (KL, fractions 0.05 / 0.075 / 0.1 × K = 5, 20 × seeds 1–3, hybrid start, float64, approach 1,
hold-out group 1, terms off): all 18 finished, no error file. Fraction rule (S2–S4 against the next smaller fraction): every
fraction 0.02–0.1 STABLE at both K — the top of the extended grid again passes. Mean seconds/epochs per fit, K = 20: 0.03
11,291 s / 3,508; 0.05 9,320 / 3,152; 0.075 9,506 / 3,196; 0.1 10,929 / 3,479 (K = 5: 1,242–1,616 s, fastest 0.03–0.075).
Combined held-out KL score (K = 20) 89.15 (0.03) → 89.07 / 88.84 / 88.78; author×affiliation AUC 0.856 → 0.850 / 0.844 /
0.847. Fits of this run were started before the new held-out measures (average precision, Spearman among hidden ties,
error concentration) were added; those can be computed afterwards from UZ.npz.
**Correction — score used in S3:** `checkpoint3_analysis.py` used the semantic-only combined score (child×article +
child×parent); the decided score (2026-10-29/11-03) also includes the approach's affiliation matrix (approach 1:
author×affiliation, weight 1/6). Switched to the decided score; recomputed: no S3 verdict changes (squared error: 0.02 and
0.03 fail at both K under both scores; KL: all pass under both).
**Cap check (owner's question on capping predictions at the largest observed value; squared-error hybrid fits, float64, group 1):**
largest visible tie value child×article 0.0112, child×parent 0.0059 (largest hidden tie child×parent 0.0076, i.e. above the
visible maximum). Predictions above the visible maximum: child×article 0–1 hidden ties, 0 hidden empty cells; child×parent
34–90 of 14,923 hidden ties (predictions up to 0.19) and 0–2 of 1,000,000 hidden empty cells. Clipping predictions at the
visible maximum would remove 2–64 % of child×parent's hidden-tie squared error and 0–88 % of its hidden-empty-cell part;
child×article ≤ 1.5 %. [LOG]

### RL-217 — 2026-11-13 — two-part held-out criterion on the checkpoint-3 and KL-extension fits (no fits; incline33)
`m1/fit/heldout_twopart_analysis.py` (new) with `measures.heldout_two_part` (new: degree-corrected AP, uncorrected AP,
AUC, degree-only baseline, partial Spearman); hybrid start, float64, approach 1, hold-out group 1, 3 seeds, terms off;
~1.5 min. Unit checks: weighted AP = AP with replicated empty cells; partial Spearman 0 for a degree-only predictor;
toy example AP 0.83 / 0.58 (s = 10) reproduced. Output `m1/fit/results/checkpoint3_analysis/heldout_twopart.json`.
**Findings.** (1) The degree-only rule (visible ties of row entity × column entity) matches or beats every fit on
uncorrected existence in child×article (AP 0.198 vs fits 0.131–0.197; AUC 0.965 vs 0.946–0.962); child×parent: AUC
baseline 0.936 vs KL fits 0.952–0.964 and squared-error fits 0.905–0.907, AP baseline 0.049 vs fits 0.020–0.051;
author×affiliation AUC baseline 0.829 vs KL K20 0.844–0.861, KL K5 0.806–0.824, squared error 0.581–0.697.
(2) Degree-corrected AP as specified (re-weighted empty cells) is unreliable here: effective sample size of the weights
4,414 (child×article) and 6,838 (child×parent) of 1,000,000 sampled empty cells; 12 % / 15 % of hidden ties sit in joint
bands with < 20 sampled empty cells and are left out; values 0.001–0.006 with seed SD up to 40 % of the mean.
(3) Value: plain Spearman among hidden ties is negative (−0.55 to −0.79): predictions rise with the entities' tie counts,
the weighted values fall with them; partial Spearman 0.03–0.13 (child×parent KL K20 slightly negative, −0.03).
(4) Fraction rule with the two equal guards (one SE over 3 seeds, one group): squared error K5 0.02 fails value, K20 0.02
and 0.03 stable; KL K5 and K20: 0.02 fails value. KL K5 value falls steadily with the fraction (0.081 → 0.068). These
verdicts rest on 3 seeds and one group and on the unreliable corrected AP; not used for a decision. [LOG]

### RL-218 — 2026-11-13 — two-part criterion re-run with the within-tie-count-class AP (no fits; incline33)
Existence = AP within tie-count classes (row entity's visible-ties band × column entity's, bands 1, 2–3, 4–7, …; each
class's AP with its own hidden ties and sampled empty cells, empty cells × s; classes averaged by hidden ties), replacing
the re-weighted AP of RL-217 (owner: "Within-band AP makes sense"). Check: one class reproduces the plain AP (0.583).
Hidden ties left out (class without a sampled empty cell): 1.5 % child×article, 1.9 % child×parent, 0 author×affiliation.
Seed SD 1–5 % of the mean (re-weighted AP: up to 40 %). Within-class AP, fits vs degree-only rule vs chance:
child×article 0.156–0.178 / 0.155 / 0.109; child×parent 0.061–0.083 / 0.044 / 0.020; author×affiliation 0.0024–0.0105 /
0.0033 / 0.0014. Fraction rule (equal guards, one SE over 3 seeds, group 1): squared error K5 0.02 fails value
(0.1032 → 0.0997, limit 0.0026), K20 0.02 and 0.03 stable; KL K5 0.02 fails value (0.0807 → 0.0736, limit 0.0032),
KL K20 0.02 fails value (0.0281 → 0.0238, limit 0.0039), KL K20 0.1 also fails existence. By the rule: 0.01 for both
losses. Output `m1/fit/results/checkpoint3_analysis/heldout_twopart_withinclass.json`. [LOG]

### RL-219 — 2026-11-13 — two-part criterion wired into the fit pipeline (code only; incline33)
`measures.combined_two_part` (existence = within-class AP over the relations with hidden cells, value = partial
Spearman over child×article and child×parent, both with the fit's relation weights rescaled to 1; semantic-equal
versions for comparisons across approaches and arms). `run_fit.py` stores `heldout_two_part` (per relation) and
`heldout_two_part_combined` (the decision score); the loss's own error scores are still stored, as reports.
`aggregate.py`: per K existence and value (mean over groups of the seed means; SE over groups); `choose_k` = rule b
(band by existence ≥ best − SE; a band K removed when its value is below the best K's by more than that K's value SE;
vetoes and fallback unchanged); `two_part_guard` for S3 and C1 (equal guards). Checks: the wired score reproduces RL-218
on the squared-error K5 0.01 cell (existence 0.0897, value 0.1032); test_checkpoint3_f8 all pass (hand cases updated to
higher-is-better, new cases for value removal and the guard; one new hand case first written with the wrong best K,
corrected); test_checkpoint3_measures all pass. [LOG]

### RL-220 — 2026-11-13 — stage-0 loss comparison code (S0-M1–M4, per-entity fit, decision rule) (code only; incline33)
`m1/fit/stage0_compare.py` (new): classes over hold-out groups (95% interval and mean vs δ; equivalence by two one-sided
tests, 90% interval within ±δ), δ from 999 half-splits of each loss's seeds ÷ √2; S0-M1 (D = W̄ − C̄ per track), S0-M2
option B (existence and value, 2026-11-13), S0-M3 cross-scoring measurements, S0-M4 (per track, combined), per-entity
training AUC by band, decision rule (gate by majority of candidate K → S0-M1 same → S0-M2 → S0-M4 → squared error;
majority over K, tie → squared error; flags never reverse). `measures.heldout_two_part` now also stores the within-class
AP split by the sparser entity's visible ties (1 / 2 / 3+). Tests `fit/tests/test_stage0_compare.py` all pass (hand
cases for classes, margin against its theoretical value, every step of the rule; one expectation first written wrongly
— a positive Δ inside ±δ is "equivalent", corrected; smoke run on checkpoint-3 fits at fraction 0.03, one group, so
classes are inconclusive by construction: K = 5, D (Track A, B) = 0.054, 0.003; KL seeds more stable by 0.15 (A and
B, adjusted) — illustrative only). Implementation choices awaiting the owner: candidate K = union of both losses'
candidates and fallbacks; δ pools both losses' half-splits; Track A placed entities pooled over both losses (S0-M1) or
per loss (S0-M4); S0-M1/M4 margins need ≥ 4 seeds per loss and group. [LOG]

### RL-221 — 2026-11-13 — item (l) evidence: placed vs not placed entities on checkpoint-3 fits (no fits; incline33)
Hybrid start, float64, fraction 0.03, approach 1, hold-out group 1, 3 seeds; placed rule of 2026-11-07 (mean reproduced
share over seeds − degree-only share > seed SD); weighted memberships and row totals (Σ_k Ũ_ik w_k) from seed 1.
Share placed (live entities), squared error K5 / K20: parent 0.65 / 0.82, child 0.56 / 0.82, article 0.30 / 0.44,
author 0.10 / 0.10, organisation 0.18 / 0.11, journal 0.03 / 0.18; KL K5 / K20: parent 0.57 / 0.67, child 0.95 / 1.00,
article 0.77 / 0.86, author 0.76 / 0.99, organisation 0.83 / 0.99, journal 0.71 / 0.97. Not placed with largest
weighted membership ≥ 0.9: 5–71 % (squared error), 10–87 % (KL). Median row total of not-placed ÷ placed: squared error
0.03–0.55, KL 0.48–3.3; median reproduced share of not-placed ≈ 0 under squared error, near the placed entities' under
KL. Interpretation: under squared error "not placed" is mostly weak engagement; under KL mostly reconstruction no better than
the degree-only reference. Small design (3 seeds, one group, terms off). [LOG]

### RL-222 — 2026-11-13 — tie weight held by entities regarded as placed (checkpoint-3 fits; no fits; incline33)
Same fits as RL-221 (fraction 0.03, approach 1, group 1, 3 seeds). Per facet: share of entities regarded as placed /
their share of the facet's observed tie weight (visible ties, all relations touching the facet) / their share of its
reconstructed tie weight (seed 1). KL: the three nearly equal (e.g. K5 parent 0.57 / 0.55 / 0.55, journal 0.71 / 0.61 /
0.62; K20 ≥ 0.63 throughout, child, author, organisation ≥ 0.98). Squared error: reconstructed weight concentrated on
entities regarded as placed (K5 journal 0.03 / 0.16 / 0.63, author 0.10 / 0.10 / 0.32, organisation 0.18 / 0.10 / 0.46;
K20 author 0.10 / 0.10 / 0.43, journal 0.18 / 0.05 / 0.54). [LOG]

### RL-223 — 2026-11-13 — timing test with the in-fit terms on submitted (owner, CSF3)
`fit/slurm/timing_terms.sh`: array job 24691587, 28 fits in 4 tasks × 7 (both losses × K 5, 20 × 7 arms; 900 epochs;
fraction 0.03; float32; approach 1, group 1, seed 1). Output `/mnt/hum01-rds/Basov/p91688di/m1_fits/timing_terms/`;
read with `fit/timing_analysis.py`. [LOG]

### RL-224 — 2026-11-13 — timing test with the in-fit terms on: results (job 24691587)
28/28 fits finished, no errors, 900 epochs each. Seconds per epoch, float32, fraction 0.03, 7 fits per node in
parallel: K5 ≈ 0.45–0.53, K20 ≈ 1.76–2.07 before the warm-up (identical computation in every arm; spread between arms
≈ ±6 %, i.e. node-to-node noise). After the warm-up, as a multiple of the terms-off arm: all terms 1.14–1.17; W
regulariser 1.02–1.09; spread ceiling 1.01–1.08; floor 1.00–1.03; floor with W 0.99–1.07; O3 1.00–1.04 — single terms
mostly within the noise. Stage-0 pass 1 estimate (1,000 fits: 2 approaches × 2 losses × K 3, 5, 8, 13, 20 × 5 groups ×
10 seeds; epochs to convergence from checkpoint 3 at 0.03, interpolated for K 3, 8, 13; seconds per epoch ≈ 0.1 × K):
≈ 740 CPU-hours. [LOG]

### RL-225 — 2026-11-13 — stage 0 pass 1 submitted (owner, CSF3)
Fit array job 24693492 (1,000 fits, 125 tasks × 8; tasks 0–5 running at 19:50–19:51, the rest pending on priority).
The aggregation submission was rejected (16 GB per core > the multicore limit of 8 GB); script fixed (8 GB × 2 cores)
with an aggregation-only option; aggregation job 24693626 submitted (afterany on 24693492). [LOG]

### RL-226 — 2026-11-14 — stage 0 pass 1 finished (jobs 24693492, 24693626)
1,000/1,000 fits finished, 0 errors; 737 CPU-hours (estimate 740); wall clock 19:50 → aggregation written 00:31.
Convergence (≤ 5,000 epochs): KL 500/500; squared error approach 1 K13 37/50, K20 46/50; approach 2 K8 49/50; all other
cells 50/50. K selection (two-part criterion, rule b; checks at fraction 0.2): approach 1 squared error — band {13, 20},
best 20, candidate 20, K13 to the owner (convergence alone), K3 and K5 fail the alignment veto; approach 1 KL — band
{5, 8, 13, 20}, best 13, K20 removed by value, candidates {5, 8, 13}; approach 2 squared error — band {13, 20}, best 20,
candidates {13, 20}, K3 fails gate and alignment, K5 alignment; approach 2 KL — band {5, 8, 13, 20}, best 13, K20
removed by value, candidates {5, 8, 13}. Existence 0.077–0.095 across all cells (SE ≈ 0.002–0.003); value: squared error
0.083–0.112, KL falls with K from 0.091–0.092 (K3) to 0.030 (K20). Every loss's band reaches K = 20 → the pre-registered
conditional K = 32 (2026-11-05) is triggered. One seed pair of Track A/B at K20 takes 0.2 s (loss comparison ≈ 1.5–2 h
single process). [LOG]

### RL-227 — 2026-11-14 — unconverged squared-error fits of stage 0 pass 1: loss curves (no fits)
All 18 fits that reached 5,000 epochs (approach 1 K13 ×13, K20 ×4; approach 2 K8 ×1) were still falling steadily:
loss down 0.29–1.23 % over the last 500 epochs, 1.1–3.1e-4 over the last 20 (stopping tolerance 1e-4), at most 1 rising
epoch in the last 500 — slow descent, not oscillation. Seeds recur across hold-out groups (K13: seeds 1, 2, 8 in 3–4
groups each; K20: seed 6 in 4 of 5 groups), so the slow cases follow particular starts. [LOG]

### RL-228 — 2026-11-14 — value score on training vs hidden ties by K (stage 0 pass 1; no fits)
Partial Spearman of observed vs reconstructed values controlling for tie counts (as the held-out value part), group 1,
seeds 1–3. On all training ties it is lower than on hidden ties (e.g. KL K3 0.067 vs 0.090) — a population difference:
hidden ties come only from entities with ≥ 2 ties. On training ties restricted to that population (47 % of child×article,
62 % of child×parent training ties), approach 1: KL 0.133–0.148, flat across K, while hidden-tie value falls 0.090 →
0.027 (gap 0.05 at K3 → 0.12 at K20: the in-sample/held-out gap widens with K — the pattern of over-fitting tie
strengths); squared error 0.071–0.111 on training, 0.087–0.112 on hidden ties, no gap. Approach 2 (all training ties
only) shows the same KL pattern. [LOG]

### RL-229 — 2026-11-14 — stage 0 extension submitted (owner, CSF3)
`fit/slurm/stage0_extension.sh`: fit array job 24719869 (213 fits: K = 32 × 200, squared-error approach-1 K = 13
reruns × 13; 8,000-epoch ceiling; 27 tasks × 8, 24 h), aggregation job 24719871 (afterany). Expected ≈ 6–8 h wall clock
if tasks start promptly; ≈ 1,000–1,100 CPU-hours. [LOG]

### RL-230 — 2026-11-14 — stage 0 extension finished (jobs 24719869, 24719871)
213/213 fits finished, all converged within 8,000 epochs: K = 32 median 4,331–5,166 epochs (max 5,429), 3.1–4.4 h per
fit; the 13 squared-error K = 13 reruns 5,378 median (max 6,129). 783 CPU-hours. Aggregation over 1,200 fits (reruns
replace originals), 0 failed. K = 32 is never the best K; bands — squared error {13, 20, 32} (best 20; K = 32 removed by
value; candidates {13, 20}, both approaches; approach-1 K = 13 now converged 50/50); KL {5, 8, 13, 20, 32} (best 13;
K = 20, 32 removed by value; candidates {5, 8, 13}, both approaches). The existence curve peaks inside the grid, so no
further extension. Loss comparison started on incline (`fit/results/stage0/stage0_compare_pass1.*`), candidate K =
union of the bands {5, 8, 13, 20, 32} per approach. [LOG]

### RL-231 — 2026-11-14 — warm-up re-examination from stage 0 pass 1 membership logs (no fits)
Share of entities whose largest weighted membership changed over the previous 50 epochs, median over 100 fits per
loss × K (both approaches), child hyperedges / articles: at epoch 100: KL 0.03–0.14 / 0.06–0.12, squared error
0.02–0.17 / 0.07–0.17; at epoch 300: KL 0.011–0.028 / 0.010–0.044, squared error 0.005–0.034 / 0.022–0.025; at epoch
600: 0.005–0.018 / 0.007–0.038. First epoch below 1 % per 50 epochs: KL child 350–500, articles 325–1,000 (rising with
K); squared error child 150–1,350, articles 675–1,200 and never in 43–78 % of fits at K 3–8. Below 0.1 %: KL 650–3,950;
squared error never (K ≥ 5). Interpretation: the large early reshuffle ends by epochs 200–300; afterwards memberships keep
drifting at ~1–3 % per 50 epochs, with no sharp break. [LOG]

### RL-232 — 2026-11-14 — stage-0 bare loss comparison on pass-1 fits (incline37, 19:55–21:05)
`python -m fit.stage0_compare` on the pass-1 + extension fits (reads saved fits; no fitting). Output
`fit/results/stage0/stage0_compare_pass1.{json,log}`. Candidate K {5, 8, 13, 20, 32}, both approaches; no loss fails the
stability gate. Per K (Δ = KL − squared error, classes over 5 hold-out groups): held-out existence KL better at K = 5,
inconclusive elsewhere (|Δ| ≤ 0.004); held-out value squared error better at every K (Δ −0.03 to −0.07), so S0-M2 never
decides; S0-M1 memberships differ at every K; S0-M4 seed stability: KL more stable at K = 5 (and 8 in approach 2),
squared error more stable at K ≥ 13 (Track B Δ −0.15 to −0.32). Bare result by the decided rule: squared error
(approach 1: 1 of 5 K for KL; approach 2: 2 of 5). Flags at every K: cross-scoring dominance by KL (KL fits have lower
held-out squared error and KL error), squared error regards far fewer entities as placed (e.g. K = 13 approach 1:
authors 0.08 vs 0.99, articles 0.46 vs 0.84, children 0.66 vs 1.00; Cohen's h 0.8–2.5), per-entity training AUC of
child×article rows/columns worse under squared error in bands 3–5 and 6+ (row band 2 Δ +0.31 to +0.46). Caveat found:
S0-M4 Track A is computed per loss over that loss's own placed entities, so squared error's stability is measured on a
much smaller, better-connected set. Not the verdict (pass 3).

### RL-233 — 2026-11-14 — seed stability re-read on the common set; pass-2 job prepared
(1) `fit/stage0_m4_common.py` (owner approved): seed stability (S0-M4) with both tracks restricted, per hold-out group, to
the entities placed under BOTH losses (Track B: mass weights outside the set 0). Common set ≈ squared error's own placed
set (K = 13, approach 1: authors 868 of 878 / KL 9,969; articles 895 of 1,002 / 1,804; children 67,097 of 67,163 /
97,691; parents 15,827 of 27,323 / 23,448). Outcome per K: KL more stable at K = 5 and 8 (both approaches; approach 1
K = 8 changes from inconclusive to KL), squared error more stable at K = 13, 20, 32. Majority unchanged: squared error
(2 of 5 K for KL in each approach). Track A on the common set falls with K under KL (0.50 → 0.16) and stays 0.29–0.39
under squared error. Output `fit/results/stage0/stage0_m4_common_pass1.{json,log}` (incline37, 23:06–23:25).
(2) λ_child basis (`fit/pass2_lambda.py`, hold-out group 1 = index 0; the first figures given to the owner used group
index 1 by mistake, values within 1%): squared error data loss 0.986 / 0.988, R 0.520 / 0.518; KL 1,382 / 1,283, R 1.132
/ 1.135 (approach 1 / 2). λ_child: squared error 0.057 / 0.19 / 0.57; KL 36.6 / 122 / 366 (ap. 1), 33.9 / 113 / 339
(ap. 2). (3) `plan.py stage0_pass2` → `slurm/jobs_stage0_pass2.jsonl` (600 fits), `slurm/stage0_pass2.sh` (75 tasks ×
8, 24 h, 8,000-epoch ceiling, aggregation chained). (4) Dry runs (340 epochs, approach 1, group 1, seed 1, r = 0.1):
the term switches on at epoch 300 (λR = 0.106 squared error) and R falls fast — squared error 0.56 → 0.005 by epoch 339
with data loss +0.1% vs the pass-1 fit at the same epoch; KL 1.19 → 0.20, data loss +1%. W-tied child hyperedges become
almost identical in membership early in the fit, when the data loss is still far from converged.

### RL-234 — 2026-11-14 — the fast fall of R in the pass-2 test fits is a collapse of tied child memberships
Test fits of RL-233 (approach 1, hold-out group 1, seed 1, 340 epochs, r = 0.1) against λ = 0 fits stopped at the same
epoch (scratch script; weighted memberships of child hyperedges; "tied" = child hyperedges with ≥ 1 tie in W, 68,755):
| fit | R (W ties) | mean squared distance, 200k random pairs of tied children | mean largest share, tied / untied | share of tied children in the most common main community | communities with > 1% of tied children |
|---|---|---|---|---|---|
| squared error, λ = 0 | 0.567 | 0.769 | 0.584 / 0.600 | 0.27 | 20 of 20 |
| squared error, λ = 0.19 | 0.005 | 0.026 | 0.161 / 0.585 | 0.82 | 6 |
| KL, λ = 0 | 1.186 | 1.564 | 0.892 / 0.927 | 0.11 | 13 of 13 |
| KL, λ = 122 | 0.202 | 0.598 | 0.535 / 0.923 | 0.15 | 13 |
R fell because tied children were flattened towards one common, nearly even split (squared error: largest share 0.16
with K = 20, even split 0.05), not because similar pairs came to agree while unrelated ones stayed apart. This is the
trivial minimiser of a graph-smoothness term (equal memberships on every connected child). KL is flattened too, less.
Pass 2 not submitted; options to the owner.

### RL-235 — 2026-11-15 — option B (contrast form) built; W components; A/B test prepared
`terms.WordSimilarityContrast` (R ÷ S; S = 2 (mean ‖p_i‖² − ‖mean p‖²) over child hyperedges with a W tie), switched by
`terms.w_form = "contrast"` in a job; tests `fit/tests/test_w_contrast.py` (value vs brute force, unchanged when every
membership is moved towards one common vector, gradient check) pass; `test_checkpoint2` still passes. λ = 0 basis
(`pass2_lambda_basis_v2.json`, hold-out group 1, 10 seeds): R ÷ S = 0.67 / 0.70 squared error, 0.73 / 0.73 KL (approach
1 / 2) — pairs tied in W differ about 30% less than pairs in general. Connected components of W over the 68,755 tied
child hyperedges: 3,190; the largest holds 60,737 (88%); 2,319 have 2 members. 340-epoch test, squared error, option B
r = 0.1 (λ = 0.146): R 0.007, S 0.258 (λ = 0: 0.77), R ÷ S 0.027, largest share of tied children 0.30 (λ = 0: 0.58),
50% of tied children in one main community, 14 communities main for > 1% — less flattened than option A at r = 0.1
(0.16, 82%, 6), still strongly smoothed: the large component can be made nearly uniform while the small components
keep S above 0. Test of A vs B: `plan.py w_form_test` (60 fits), `slurm/w_form_test.sh`, `fit/w_form_diagnostics.py`.

### RL-236 — 2026-11-15 — W-term A/B test submitted (owner)
CSF3 fit array job 24740567 (60 fits, 8 tasks × 8, 12 h per task), jobs `fit/slurm/jobs_w_form_test.jsonl`, outputs
`/mnt/hum01-rds/Basov/p91688di/m1_fits/w_form_test/`. When finished: `python -m fit.w_form_diagnostics --root
/mnt/hum01-rds/Basov/p91688di/m1_fits --stage w_form_test --out fit/results/stage0/w_form_test_diagnostics.json`
(incline). Pass 2 on hold until the owner chooses between options A and B.

### RL-237 — 2026-11-16 — W-term A/B test results (job 24740567)
60/60 fits converged. `fit/results/stage0/w_form_test_diagnostics.{json,log}`. Approach 1, hold-out group 1, seeds 1–3,
each arm paired with the λ = 0 pass-1 fit of the same seed. Mean over seeds (Δ = arm − λ = 0):
Squared error (K = 20; λ = 0: existence 0.0936, value 0.0866, largest share of tied children 0.61, untied 0.62, top
main-community share of tied 0.31, ~14 communities main for > 1%):
- A (decided form): r 0.001 / 0.003 / 0.01 / 0.03 / 0.1 → Δ existence +0.0002 / +0.0010 / +0.0035 / +0.0020 / +0.0001;
  Δ value −0.0090 / −0.0068 / −0.0047 / −0.0040 / −0.0068; largest share tied 0.41 / 0.37 / 0.33 / 0.29 / 0.26; top main
  share 0.37 / 0.42 / 0.47 / 0.56 / 0.73. Flattening from the smallest strength; value worse at every r.
- B (contrast form): Δ existence −0.0001 / +0.0009 / +0.0039 / −0.0000 / −0.0044; Δ value +0.0011 / +0.0015 / +0.0019 /
  −0.0005 / −0.0080; largest share tied 0.63 / 0.59 / 0.51 / 0.37 / 0.32; top main share 0.30 / 0.34 / 0.37 / 0.49 / 0.83.
  No flattening at r ≤ 0.003, moderate at 0.01 (best held-out: existence +0.0039, 3 of 3 seeds), strong from 0.03.
KL (K = 13; λ = 0: existence 0.0924, value 0.0440, largest share tied 0.88, untied 0.92, top main share 0.10, 13
communities):
- A: Δ existence ≤ +0.0006; Δ value −0.0003 / −0.0010 / −0.0001 / +0.0112 / +0.0210; largest share tied 0.88 / 0.88 /
  0.86 / 0.76 / 0.60; no concentration (13 communities, top 0.11).
- B: Δ existence +0.0001 / +0.0002 / +0.0004 / +0.0014 / +0.0020 (3 of 3 seeds at 0.1); Δ value −0.0001 / +0.0001 /
  +0.0008 / +0.0108 / +0.0296; largest share tied 0.88 / 0.88 / 0.88 / 0.83 / 0.68; no concentration; data loss +2.7% at
  0.1. Gains still rising at the grid edge.
Untied children's largest share unchanged in every arm. Limits: one hold-out group, 3 seeds, approach 1; seed stability
not measured; existence Δ mostly below the group-level noise (SE over groups ≈ 0.002).

### RL-238 — 2026-11-16 — pass 2 submitted by accident (job 24774361); prerequisites missed
Owner submitted `slurm/stage0_pass2.sh` by accident (fit array 24774361; at 07:14 ~52 tasks started, 416 fit directories,
0 finished; specs correct: contrast form, per-loss grid). Owner asks to cancel. Check of the record (assistant's
omission when calling pass 2 "ready"): two post-pass-1 decisions precede pass 2 — (1) the concentration floor: keep or
drop, from diagnostic (c); if kept and the losses differ substantially on (c), a floor pass goes between passes 1 and 2
and λ_child is calibrated with the floor on (design doc 2026-11-06); (2) S3 gate 1 (excess spread beyond seed noise and
harm to prediction; 2026-11-07); if it passes, S3 is tested in the same slot. Diagnostic (c) on pass 1 at K* (share of
child hyperedges with ≥ 2 articles, n ≈ 8,400, whose largest membership share exceeds 0.9): KL 0.066 / 0.071, squared
error 0.051 / 0.044 (approach 1 / 2); > 0.7: 0.18–0.21 for both. Gate 1 not yet computed (`measures.excess_spread`
exists; analysis on saved fits). Not blocking pass 2: graded cross-domain swap (bare, ≈ 160 fits), off-diagonal share
(O3 decided after stage 0), binary existence test.

### RL-239 — 2026-11-16 — S3 gate 1 on pass 1; floor shortfall
(1) `fit/s3_gate1.py` (incline, 07:23–07:27; outputs `fit/results/stage0/s3_gate1_a{1,2}_b{1,2}.{json,log}`), both
approaches × both losses at K*, 5 hold-out groups × 10 seeds, placed entities only. Prevalence = share of entities whose
mean excess spread (ρ = 1) over seeds exceeds their seed SD, against the same count between seed halves (mean of 50
halvings); harm = held-out AUC (hidden ties vs hidden empty cells, per entity) of entities with excess minus without,
within tie-count bands, against δ (199 halvings). Child hyperedges: squared error 0.3–0.6% with excess vs reference
5.7–8.0% (fails); KL approach 1 7.9% vs 4.7% (prevalence passes, from band 2: 8.9% vs 4.6%) but entities with excess
predict BETTER (AUC +0.024 > 0; harm fails); KL approach 2 4.5% vs 5.1% (fails). Articles: 0.0% with excess everywhere
(fails). Gate fails for child hyperedges and articles under both losses and approaches. Other facets: KL approach 1
authors pass both parts (16.1% vs 5.4%, mostly authors with 2 ties 19.3%; AUC −0.018 vs δ 0.016, from author×affiliation
hidden ties only); no other facet passes both. Mean excess of placed entities is negative almost everywhere (entities
less spread than their relation mixes). Reference is lenient (halves differ more often than a mean of 10 exceeds its SD
by chance), so the prevalence part is conservative.
(2) `fit/floor_shortfall_pass1.py` (hold-out group 1, 10 seeds, K*): child hyperedges with ≥ 2 articles (≈ 8,400) below
the floor minimum γ = 0.8: ω = 0 (between-article part only) KL 10.3% / 12.7%, squared error 3.9% / 3.3% (approach 1 /
2), mean shortfall 0.01–0.02 bits; ω = 1 (between + within) KL 20.9% / 37.9%, squared error 79.6% / 74.1%, mean
shortfall KL 0.05 / 0.12, squared error 0.49 / 0.43 bits. Median spread between articles KL 1.00, squared error 0.68–0.71
bits; own spread KL 1.39–1.42, squared error 1.72–1.77 bits; squared error's articles are themselves widely spread
(mean within-article spread 1.84–1.93 bits vs KL 0.13–0.31).

### RL-240 — 2026-11-16 — binary test results
6/6 fits converged (2,654–3,237 epochs). `fit/results/stage0/binary_test_diagnostics.{json,log}`. Binary fit (visible tie
values 1) minus weighted λ = 0 pass-1 fit of the same seed, approach 1, hold-out group 1:
squared error (K = 20): existence −0.0081 / −0.0088 / −0.0033 (mean −0.0067; weighted 0.0936), value −0.0307 / −0.0216 /
−0.0388 (mean −0.030; weighted 0.087) — worse in every seed on both parts.
KL (K = 13): existence +0.0013 / +0.0051 / −0.0030 (mean +0.0011; weighted 0.0924), value +0.0012 / +0.0072 / −0.0015
(mean +0.0023; weighted 0.044) — no consistent difference.
Largest membership share of tied child hyperedges unchanged (squared error 0.60–0.61, KL 0.87–0.88).
Interpretation: fitting the values does not cost existence prediction under either loss; under squared error the weights help
both existence and value prediction; under KL the fit predicts existence and value equally well with or without the
values (its value ranking is no better than a value-blind fit's). No case for a two-part or existence-only model.

### RL-241 — 2026-11-16 — binary follow-up: correction of "KL effectively ignores the tie values"
`fit/binary_followup.py` (saved fits; approach 1, hold-out group 1, seeds 1–3, K*). (a) Membership agreement
(chance-adjusted Track A / B): squared error binary vs weighted same seed 0.28 / 0.48, weighted vs weighted 0.28 / 0.51,
binary vs binary 0.37 / 0.63; KL binary vs weighted 0.15 / 0.22, weighted vs weighted 0.24 / 0.32, binary vs binary 0.29
/ 0.41. (b) Partial Spearman of x̂ with the real values at VISIBLE ties (controls: tie counts and product): KL weighted
0.022 (child×article) / 0.065 (parent×child), binary −0.117 / −0.164; squared error weighted −0.022 / 0.030, binary
−0.105 / −0.068. (c) Visible values: child×article CV 0.43, parent×child 0.38 (almost all distinct); author×affiliation
64% at one value. Correction: KL does NOT ignore the values — they change its communities (binary and weighted KL fits
agree less than two weighted seeds) and the weighted fit follows the visible values better than the binary fit; what it
takes from them does not carry over to hidden ties (held-out value equal, RL-240), consistent with RL-228 (KL fits the
strength of visible ties without predicting hidden ones). Under squared error the values change the communities little
but improve held-out existence and value. Mechanism not established.

### RL-242 — 2026-11-16 — mono-domain communities in pass 1 (read from saved measures, no fits)
Read from `measures.json` of the converged λ = 0 pass-1 fits (5 groups × 10 seeds per cell), decided mono-domain rule
(P_k(D₁) < 0.1 and P_k(D₂) ≥ 0.5) applied **per fit** (the "majority of seeds" step, which needs community matching across
seeds, not yet applied). At K* (squared error 20, KL 13): squared error approach 1 0.65 mono-domain communities per fit
(57% of fits have ≥ 1; 17 social-only, 13 semantic-only), approach 2 0.40 (34%; 14 social-only, 6 semantic-only); their
mean half-credit share of a relation's reconstructed tie weight 0.9–3.4% (average community 5%). KL: **0 at every K ≤ 20**
in both approaches (0.02 / 0.10 per fit at K = 32). Lowest presence of any community in either domain (median over
fits): KL 0.445 / 0.321, squared error 0.057 / 0.085 (approach 1 / 2). Semantic presence, 5th–95th percentile over
communities: KL 0.75–1.23 (every community near an average share of the modelled semantic ties), squared error
0.08–3.9. Mono-facet: ≤ 0.04 per fit at K*. Used to motivate the bare graded cross-domain swap (presented 2026-11-16).

### RL-243 — 2026-11-16 — bare graded cross-domain swap prepared (owner: "You can run the csf code")
Owner decisions 2026-11-16 (design doc): run alongside pass 2; per-fit counting; "present in both domains" = P_k ≥ 0.1 in
both (0.5 reported); interpretation rule with corrections a–d. Code: `run_fit.py` hook (arm `swap_p`: `worlds.graded_swap` on
the fit's data, swap seed = fit seed so chosen articles nest across p; permutation saved as `swap_perm.npy`, moved share
in `spec.json`); `plan.py swap_bare` → `slurm/jobs_swap_bare.jsonl` (160 fits: p 0.25/0.5/0.75/1 × 2 approaches × 2 losses
at K* × hold-out group 1 × seeds 1–10, terms off, fraction 0.03, float32, hybrid start, 8,000-epoch ceiling);
`slurm/swap_bare.sh` (20 tasks × 8 fits, 24 h); `fit/swap_analysis.py` (measures, margins, decided rule; diagnostics for
explanations 1/2 of a "no change": article overlap, band link). Tests `fit/tests/test_swap_bare.py` on the real trial
data, both approaches: all pass (semantic relations untouched; social degree sequences, hidden-cell counts, values and
norms kept; swaps within bands; one permutation across social relations; moved share 0.257/0.503/0.746/0.998; run_fit
hook end-to-end). Interpretation rule checked on the worked-example curves. pass 2 at the time: 598/600 fits finished, all
started (code change cannot reach it). p = 0 values (group 1, mean over seeds; squared error a1 9 converged fits):
mono-domain 0.78 / 0.30 (squared error a1 / a2), 0 / 0 (KL); mixed share at 0.1: 0.977 / 0.989 / 1.000 / 1.000;
weaker-domain median 0.358 / 0.411 / 0.801 / 0.751; ratio 0.512 / 0.581 / 0.674 / 0.582; article overlap 0.575 / 0.606 /
0.925 / 0.829; band link (Cramér's V above shuffle) 0.018 / 0.024 / 0.030 / 0.035.

### RL-244 — 2026-11-16 — stage-0 pass 2 results and the λ rule (599 of 600 fits)
Pass-2 array 24789580: 599/600 fits finished, 0 errors; 1 still running at the time (squared error, approach 1, r = 0.03,
group index 3, seed 6; started 14:02; the chained CSF3 aggregation waits for it). Aggregated on incline with the decided
code (`fit.aggregate`, scratch output), then `fit/pass2_lambda_rule.py` (new: rule b, largest λ; "stability not worse
than λ = 0" operationalised as the gate not failing at 0.2 where λ = 0 passes and Track A/B chance-adjusted not below
λ = 0's by more than λ = 0's SE over groups — assistant's interpretation of an undefined margin, to be confirmed) →
`results/stage0/pass2_lambda_rule_599.json`; flattening `fit.w_form_diagnostics` → `results/stage0/pass2_flattening_599.json`.
Existence (within-class AP, mean over 5 groups ± SE): every r within one SE of the best in all four cells (largest gap to
λ = 0 +0.0014 vs SE 0.002–0.003). Value (partial Spearman): squared error a1 0.097 / 0.101 / 0.103 / 0.105 (λ = 0 / r 0.003
/ 0.01 / 0.03), a2 0.083 / 0.089 / 0.093 / 0.095; KL a1 0.044 / 0.056 / 0.075 / 0.085 (λ = 0 / 0.03 / 0.1 / 0.3), a2 0.046 /
0.054 / 0.071 / 0.083. Stability (chance-adjusted Track A/B) rises slightly with r everywhere; the gate passes everywhere.
**Rule result: squared error r = 0.03 (λ_child 0.044 a1 / 0.042 a2), KL r = 0.3 (571 a1 / 530 a2) — both the highest
grid value.** λ = 0 removed by the value guard in all four cells. Highest-grid-value rule fires for KL (fit r = 1, ≈ 100
fits; owner to be told first). Flattening at the chosen r: squared error largest share of tied child hyperedges 0.36 vs
0.61 at λ = 0, share in the most common main community 0.41–0.43 vs 0.30, communities main for > 1% of them 10.6 vs 14.2;
KL 0.61 vs 0.88, 0.13 vs 0.11, 13 vs 13; untied child hyperedges unchanged; data loss squared error unchanged, KL +0.2 /
+2.7 / +5.4%. Convergence: all converged except squared error a1 r = 0.03 (48 of 49 finished).

### RL-245 — 2026-11-16 — KL r = 1 extension prepared (owner: "I approve the KL r = 1 extension; prepare the job")
`plan.py stage0_pass2_kl_r1` → `slurm/jobs_stage0_pass2_kl_r1.jsonl` (100 fits: KL, r = 1, λ_child 1,904 approach 1 /
1,766 approach 2, contrast form, K = 13, groups 1–5 × 10 seeds; identical to the pass-2 KL jobs except r and λ_child; no
job-id overlap); stage name stage0_pass2 so the λ rule reads it with the other r. `slurm/stage0_pass2_kl_r1.sh`
(13 tasks, 24 h, chained aggregation of the whole pass-2 stage). Smoke test on incline (approach 1, group index 0, seed
1, 360 epochs, 247 s): loss finite; at epoch 300 the term starts at 0.95 × the data loss (total 2,970 vs data 1,522),
falls to 66 by epoch 359; data loss 1,522 → 1,631 (+7%) in the first 60 epochs with the term.

### RL-246 — 2026-11-16 — squared error r = 0.1 prepared (owner: "I approve your proposal b for the values of r")
Squared error chose its highest grid value r = 0.03 in pass 2 (RL-244); no highest-grid-value rule was decided for it,
so the owner approved fitting r = 0.1. `plan.py stage0_pass2_se_r01` → `slurm/jobs_stage0_pass2_se_r01.jsonl` (100 fits:
squared error, r = 0.1, λ_child 0.146 approach 1 / 0.141 approach 2, contrast form, K = 20, groups 1–5 × 10 seeds;
identical to the pass-2 squared-error jobs except r and λ_child; no job-id overlap); stage name stage0_pass2.
`slurm/stage0_pass2_se_r01.sh` (13 tasks, 24 h; pass-2 squared-error fits took mean 2.0 h, max 4.8 h; chained aggregation
of the whole pass-2 stage). Smoke test on incline (approach 1, group index 0, seed 1, 360 epochs, 346 s): loss finite;
at epoch 300 the term is 0.108 (2.5% of the data loss 4.33, which is still falling at that point), 0.0026 by epoch 359;
the data loss keeps falling with the term on (4.33 → 3.27). Owner asked whether 0.03 → 0.1 is too large a step; answer
and proposal in the design doc (2026-11-16, pass-2 follow-ups), pending.

### RL-247 — 2026-11-17 — KL r = 1 results (job 24807473); λ rule on all 700 pass-2 fits
100/100 fits converged; aggregation of the whole pass-2 stage written 2026-11-16 23:57 (700 fits, none failed).
`fit.pass2_lambda_rule` → `results/stage0/pass2_lambda_rule_700.json`; flattening `fit.w_form_diagnostics` →
`results/stage0/pass2_flattening_700.json`. KL, approach 1 (approach 2 the same pattern), r = 0 / 0.03 / 0.1 / 0.3 / 1:
existence 0.0946 / 0.0959 / 0.0950 / 0.0961 / 0.0968 (SE 0.0016–0.0021); value 0.044 / 0.056 / 0.075 / 0.085 / 0.091
(SE 0.003–0.004; approach 2 r = 1: 0.090); stability Track A 0.259 → 0.289, B 0.328 → 0.378 (gate passes everywhere);
data loss +0.2 / +2.7 / +5.4 / +8.7%; largest share of tied child hyperedges 0.88 / 0.83 / 0.68 / 0.61 / 0.46 (untied
0.92–0.93 throughout); top main-community share of tied 0.105 → 0.138; communities main for > 1% 13 → 12.6. λ rule:
KL r = 1 chosen in both approaches (best by existence; after the value guard only r = 1 remains: r = 0.3's value is more
than one SE below). Squared error unchanged (r = 0.03; the 600th fit moved approach-1 Track A 0.366 → 0.362). Paired
per-group stability differences (reported): every chosen r is higher than λ = 0 in all 5 groups on both tracks except
squared error approach 1 Track B (+0.002, 2 of 5 groups lower); among non-chosen r, squared error approach 1 r = 0.003
Track B −0.008 (4/5 groups lower) and KL approach 2 r = 0.03 Track A −0.0012 (5/5) are below λ = 0 but within one SE of
λ = 0. Term at convergence: squared error 0.03–0.07% of the data loss, KL 2–3% at every r (R ÷ S falls 0.73 → 0.023 at
r = 1). The highest-grid-value rule fires again for KL; owner's decision pending (design doc 2026-11-17).

### RL-248 — 2026-11-17 — bare graded swap results (job 24804741)
160/160 fits converged. `python -m fit.swap_analysis` → `results/stage0/swap_bare.{json,log}` (p = 0 from pass 1; squared
error approach 1 has 9 converged p = 0 fits). Decided interpretation: squared error approach 1, approach 2 and KL approach 1 —
"no change" (no verdict measure moves beyond its margin); KL approach 2 — "heterogeneity follows the data" (weaker-domain
median 0.751 → 0.666 and ratio 0.582 → 0.498, falling with p). Diagnostics: overlap falls with p under squared error
(approach 1 0.575 → 0.500, approach 2 0.606 → 0.569), flat under KL approach 1 (0.925); band_link 0.02–0.04 throughout.
Full presentation to the owner pending.

### RL-249 — 2026-11-17 — squared error r = 0.1 finished (job 24825747), not yet read
Submitted by the owner; 100/100 fits converged (max 5,728 epochs), last finished 14:37; chained aggregation (job
24825748) rewrote `stage0_pass2/_aggregate.json` at 15:22 (800 fits, none failed or unfinished). λ rule and flattening
not yet run; owner asked to be told first what is completed but unreported.

### RL-250 — 2026-11-17 — squared error r = 0.1 read; λ rule on all 800 pass-2 fits
`fit.pass2_lambda_rule` → `results/stage0/pass2_lambda_rule_800.json`; flattening → `results/stage0/pass2_flattening_800.json`.
Squared error, r = 0.03 vs 0.1: existence approach 1 0.0953 → 0.0907 (band line 0.0932: best r = 0.01, 0.0961 − SE 0.0029),
approach 2 0.0947 → 0.0915 (band line 0.0932); r = 0.1 lies outside the existence band in both approaches, lower than
r = 0.03 in 5/5 hold-out groups and lower than λ = 0 in 5/5. Value 0.1048 → 0.0966 (approach 1), 0.0945 → 0.0890
(approach 2), lower than r = 0.03 in 5/5 groups (it would also fail the value guard). Stability rises (Track A 0.362 →
0.376 / 0.378 → 0.401); gate passes. Data loss 0.987 → 0.989. Flattening: share of tied child hyperedges in the most
common main community 0.42 → 0.80 (approach 1) / 0.43 → 0.83 (approach 2); communities main for > 1% of them 10.6 → 7.9
/ 10.7 → 7.3; largest share 0.36 → 0.31; untied unchanged (0.58–0.59). λ rule: squared error r = 0.03 stays chosen in
both approaches (no longer the highest fitted value). Stage-0 λ_child for pass 3: squared error r = 0.03 (0.0439 / 0.0423),
KL r = 1 (1,904 / 1,766; upper limit to λ calibration).

### RL-251 — 2026-11-17 — mono-domain communities in pass 1: recurrence, tie weight, members, chance check (no fits)
`fit/mono_domain_pass1.py` → `results/stage0/mono_domain_pass1.{json,log}`; pass-1 λ = 0 fits at K* (converged: squared
error approach 1 46, others 50). **Recurrence (decided "majority of seeds" step):** each mono-domain community was matched
in the other seeds of its hold-out group (Hungarian on weighted membership columns stacked over facets, cosine; the
Track A/B matching). None is mono-domain in the majority of seeds: squared error approach 1, 30 per-fit instances, mono
in the same direction in 1 seed (22) or 2 seeds (8) of 9–10; approach 2, 20 instances, 1 (16) or 2 (4). Matched
counterparts are present in both domains: their presence in the low domain, median 0.26 (social-only) / 0.32
(semantic-only) in approach 1, 0.20 / 0.34 in approach 2; below 0.2 in a median 4 / 2 (approach 1) and 5 / 2 (approach
2) of 9 seeds. Match cosine median 0.56 / 0.45 (approach 1), 0.38 / 0.59 (approach 2); all communities, group 1 seed 1 vs
others: median 0.64 / 0.65 (quartiles 0.43–0.86 / 0.49–0.85). → By the decided rule, **no mono-domain community in
pass 1** under either loss or approach (KL: none even per fit). **Tie weight:** present-domain presence median 0.64 /
0.55 (approach 1 social-only / semantic-only), 0.69 / 0.58 (approach 2); other communities' median presence 0.55–0.63.
**Members** (weighted membership, all entities, no placement filter): social-only communities, entities of semantic
facets whose largest membership is k, median 987 (approach 1) / 960 (approach 2), ≥ 0.5: 775 / 723 (other communities:
median 4,142 / 4,136 semantic entities largest in k); semantic-only, social entities largest in k 58 / 11, ≥ 0.5 33 /
5.5 (others 258 / 88). **Which relation is low:** social-only — child×article 0.056 / 0.038, child×parent 0.092 / 0.113;
semantic-only (approach 1) — author×affiliation 0.007, article×journal 0.05, author×article 0.10; (approach 2) —
article×affiliation 0.08, article×article 0.06, article×journal 0.087. **Chance check:** every held-out relation is above
its within-class chance AP in every fit (AP ÷ chance, minimum over fits: author×affiliation 3.0, article×affiliation 1.2,
child×article 1.4, child×parent 2.1); author×article, article×journal and article×article have no held-out cells, so
the check cannot be made for them. **Sensitivity of the per-fit count to the low line** (0.05 / 0.1 / 0.2): squared
error approach 1 0.13 / 0.65 / 2.7 (fits with ≥ 1: 13 / 57 / 96%), approach 2 0 / 0.40 / 2.24 (0 / 34 / 92%); KL 0 / 0 /
0 and 0 / 0 / 0.02. Lower of a community's two presences, 5th percentile: squared error 0.064 / 0.097, KL 0.44 / 0.33.

### RL-252 — 2026-11-17 — follow-up checks to RL-248/RL-251 for the owner's questions (no fits)
Scratch scripts on saved fits (pass 1 group 1 + `swap_bare`; λ = 0, K*). **(1) Members of the weak domain** (first 12
mono-domain instances per squared-error setting): the semantic entities whose largest weighted membership is a social-only
community have **ordinary tie counts** (median visible ties: child 2 vs 2 for other children; parent 5–6 vs 5) — this
corrects the RL-251 presentation's inference "weakly tied hyperedges". They are mostly parent hyperedges (≈ 575–925 per
instance, ≈ 1.6–2.6% of live parents, ≈ 45% of an average community's parent members) with few children (≈ 80–530,
0.1–0.5% of live children). The community's share of the weighted membership columns: parent ≈ 0.03–0.045, child
≈ 0.007–0.01 (average community 1/K = 0.05). Interpretation: the community holds a near-average parent side whose parents are
tied mainly to children of other communities; it has almost no child side, and child×article is where its semantic
presence is lowest. Semantic-only communities have 1–57 social members per facet (authors with 2 ties like other
authors; a few articles, some with many ties). **(2) Value part of the chance check:** partial Spearman (chance 0)
minimum over pass-1 fits, squared error: child×article 0.059 / 0.037, child×parent 0.081 / 0.068 (approach 1 / 2) —
above 0 in every fit. Under **KL, child×parent value is ≈ −0.008 ± 0.009 at every p (at chance)**; no consequence for the
mono-domain verdict (KL has no instances). **(3) Semantic held-out across the swap** (group 1, mean ± SD over seeds,
p = 0 → 1): child×article existence (within-class AP) squared error 0.1802 ± 0.0028 → 0.1791 ± 0.0034 (approach 1),
0.1732 → 0.1730 (approach 2); KL 0.1711 → 0.1703, 0.1700 → 0.1694; child×parent and the values equally flat (all
changes < 1 SD). → Giving every article another article's social side does not change how well the model predicts the
article's hidden child ties: in these fits the social side adds no detectable information for predicting ideas. Limit:
articles with many visible child ties need no social help; a split by the article's visible child-tie count is not yet
done (cheap, saved fits).

### RL-253 — 2026-11-17 — facet detachment in pass 1; link-matrix structure and the start (no fits)
Owner request (2026-11-17): how steady is a community whose semantic side is carried by parent hyperedges; do other
facets show a similar dominance; are such fits concentrated (K, other settings) or dispersed. `fit/facet_detachment_pass1.py`
→ `results/stage0/facet_detachment_pass1.{json,log}`; all converged λ = 0 pass-1 fits (1,195; K 3–32). **Detached** =
facet presence P_k(f) ≥ 0.5 while a facet g tied to f directly is < 0.1 (lines of the mono-domain rule).
**Parents without children: never** (0 in every fit, every K, both losses and approaches). Reason: child×parent's link
matrix is diagonal in every fit (off-diagonal entries at the 1e-7 floor), so a community's parent-side and child-side
measurements in that relation are equal. The RL-251/252 "parents" observation is a membership count (≈ 800 parents with
the community as their largest membership, beside ≈ 80–530 children) of a community with a small semantic side, not a
detachment. **Other facets:** detachment is common and rises with K in every setting; at K*: author present /
organisation absent 1.54 per fit (80% of fits) squared error approach 1, 2.40 (100%) KL approach 1; article / journal
absent 1.11 (67%) and 0.86 (68%); approach 2 article / organisation absent 0.76 (62%) squared error, 1.46 (88%) KL,
article / journal absent 0.68 (48%), 1.40 (88%). Squared error only: article ↔ child (0.2–0.43 per fit each direction),
article ↔ author, journal → article. Spread evenly over hold-out groups; **no case recurs in the majority of seeds** at
K* (1 of 405 squared-error cases: journal → article, 5 of 9 seeds); under KL the matched counterparts are fully
present (median 0.79–0.90). → dispersed over seeds, concentrated by K (rises with K) and loss (KL: author →
organisation in every fit). **Mechanism, measured:** share of a community's half credit in blocks shared with other
communities (off-diagonal share), median over non-detached communities at K*: child×parent 0 (all settings);
child×article 0.33 / 0.28 squared error, 0 KL; author×article 0.89 squared error, 0 KL; author×affiliation 1.0 (both
losses); article×journal 1.0 squared error, 0.43 / 0.53 KL; article×affiliation 1.0 / 0.75; article×article 1.0 / 0.89.
Detached cases have off-diagonal share 0.84–1.0 in the relation concerned. Where the link is off-diagonal, the tied facet
(organisations, journals) is grouped in its own columns and linked to other columns through the link matrix, so column k
does not denote the same group in both facets. **The start sets the semantic structure** (checkpoint-3 fits, group 1,
approach 1, K 5 / 20, 3 seeds per start, 12–21 hybrid): child×parent off-diagonal share 0.0 under the plain and hybrid
NNDSVD starts (both start the two semantic link matrices diagonal) but 0.86–1.0 under the random start (squared error
0.863 / 0.951; KL 1.0); child×article 0.14–0.67 vs 0.97–1.0 (squared error), 0 vs 1.0 (KL). Social relations end
off-diagonal under every start (author×affiliation 0.68–1.0). Limits: random start 3 seeds per cell, KL K = 20 random
fits not converged; one group, approach 1. Consistent with code-check rounds 1–3 (RL-208–210, design doc 2026-11-10): random
starts mix communities across facets, the reason the NNDSVD-type (hybrid) start was chosen. New here: under the hybrid
start the alignment holds on the semantic side but not on the social side. Feeds O1/O3 (off-diagonal share; this is the
pending pass-1 off-diagonal share analysis) and the start decision.

### RL-254 — 2026-11-17 — swap follow-ups (i) and (ii) prepared (owner: "I actually do not object testing in parallel different options")
`worlds.graded_swap(single_band=True)` (one band for all articles), `run_fit` arm key `swap_single_band`; `plan.py
swap_followup` → `slurm/jobs_swap_followup.jsonl` (80 fits, stage "swap_bare": (i) p = 1, one band, K* (20 / 13);
(ii) p = 1, degree bands, next coarse K above K* (squared error 32, KL 20; p = 0 references = pass-1 group 1 seeds 1–10);
both approaches × both losses × seeds 1–10, terms off, hybrid start, float32, 8,000-epoch ceiling); `slurm/swap_followup.sh`
(10 tasks × 8 fits, 24 h). Test on the real trial data, both approaches: permutation valid, semantic relations untouched,
social tie counts, hidden-cell counts and values kept; moved share 0.999 (single band) vs 0.998 (banded); the new social
side has the same tie count for 11–13% of articles with one band vs 31–36% with bands. Existing job ids unchanged (the
new arm key appears only in the new jobs). Not submitted (owner submits on CSF3).

### RL-255 — 2026-11-17 — link structure at K*: labelling of single-relation facets vs genuine spread; missing affiliations / journals (no fits)
Owner questions 2026-11-17: why is the off-diagonal share of author×affiliation / article×journal ≈ 1, why does
article×journal differ between losses; owner's point that absence of organisations / journals may be a true result
(authors with no known affiliation, articles with no journal). `fit/link_structure_pass1.py` →
`results/stage0/link_structure_pass1.{json,log}`; converged pass-1 λ = 0 fits at K*, seeds 1–10, 5 groups (196 fits).
**Labelling:** organisations, journals and parents each appear in one relation matrix only; for them U_a Z U_bᵀ =
U_a (ZΠ)(U_bΠ)ᵀ for any permutation Π with nothing else in the loss changed, so their community numbers are not fixed
by the loss. Relation-level within share (Σ_k part(k,k) ÷ total), as fitted → after relabelling the column facet
one-to-one (Hungarian, maximal diagonal tie weight); effective number of partner communities per row community
(label-free; exp of entropy, weighted): KL — author×affiliation 0.23 → 0.96, 1.04 partners; article×affiliation 0.38 →
0.91, 1.06; article×journal 0.33 / 0.32 → 0.73 / 0.69, 1.64 / 1.68; author×article (not a single-relation facet) 0.66 →
0.93, 1.13; article×article 0.55 → 0.98, 1.05. Squared error — author×affiliation 0.07 → 0.41, 3.32 partners;
article×affiliation 0.07 → 0.38, 4.16; article×journal 0.07 / 0.03 → 0.35 / 0.36, 4.74 / 4.45; author×article 0.12 →
0.40, 3.04; article×article 0.01 → 0.39, 3.74; child×article 0.58 / 0.57 → 0.76 / 0.74, 1.69 / 1.86. child×parent 1.0,
1 partner everywhere (no relabelling needed). → Under KL the ≈ 1 off-diagonal share is **mostly labelling**: each
author / article community links to about one organisation / journal community under another number. Under squared
error a **genuine spread** remains after relabelling: each community's social ties go to ≈ 3–5 partner communities.
The loss difference in article×journal is mainly spread (4.5–4.7 vs 1.6–1.7 partners), not labelling. (The per-community
median of 1.0 in RL-253 reflects that most communities' own link entry is at the floor; the relation-level within share
is carried by a few communities.) **Detachment after relabelling** (per fit): KL author → organisation 2.40 → 1.60,
article → journal 0.86 → 0.74 (approach 1), article → organisation 1.46 → 1.14, article → journal 1.40 → 1.10
(approach 2); squared error author → organisation 1.54 → 1.59, article → journal 1.11 → 0.52 / 0.68 → 0.20, article →
organisation 0.76 → 0.76. Remaining cases are not explained by one-to-one relabelling (e.g. two row communities sharing
one partner community). **Missing data (owner's point):** share of a community's row-facet membership weight carried by
entities with no known affiliation / journal, detached (after relabelling) vs other communities: author×affiliation
0.049 / 0.046 vs 0.048 / 0.050 (KL / squared error; 5.8% of authors lack an affiliation); article×affiliation 0.012 /
0.015 vs 0.012 (1.5% of articles); article×journal ≈ 0 vs ≈ 0 (0.2% of articles lack a journal). → missing affiliations
or journals do not account for the detached cases at this level. Not tested: why squared error spreads (start vs loss).

### RL-256 — 2026-11-17 — swap follow-ups submitted (owner), job 24848752
Owner submitted `fit/slurm/swap_followup.sh` on CSF3: array job **24848752** (80 fits, 10 tasks × 8, 24 h): (i) p = 1 with
one band at K*, (ii) p = 1 with degree bands at K = 32 (squared error) / 20 (KL); both approaches, group 1, seeds 1–10
(RL-254). Read afterwards with `fit/swap_analysis.py` beside the bare swap.

### RL-257 — 2026-11-17 — diagonal-start test prepared (owner: "Please prepare the code and document the expected outcomes so we could compare the results with them")
Arm: hybrid start of pass 1 with every social core matrix started as c·I + 1e-4 (`init.diagonal_social_links`; c keeps
each relation's starting reconstruction norm over observed rows equal to the random core's); U and the semantic cores
unchanged. `run_fit` job key `social_link_start: "diagonal"`; `plan.py start_test` → `slurm/jobs_start_test.jsonl`
(40 fits: K* 20 / 13, both approaches × both losses, group 1, seeds 1–10, terms off, float32, 8,000-epoch ceiling);
`slurm/start_test.sh` (5 tasks × 8, 24 h; run with bash from a CSF3 login node). Tests (`fit/tests/test_start_test.py`,
real trial data, both approaches, K 13 / 20): U and anchor cores bitwise equal to the hybrid start of the same seed;
social cores diagonal with off-diagonal 1e-4; reconstruction norm equal to the random core's (≤ 2e-16 relative); random
cores put 0.04–0.09 of their mass on the diagonal (≈ 1/K); end-to-end K = 3, 30 epochs through `run_fit` passes.
Measurement: `fit/start_test_analysis.py` (paired by seed, 2-SE rule; partner measurement by the midpoint between 1 and the
reference median; outcomes 1–4 for squared error, KL as control); dry run with the reference fits as both arms gives
zero differences and outcome 2 as constructed. Expected outcomes and interpretation rule written before any fit:
`plans/ticket107_start_test.md` (interpretation rule proposed, for the owner's confirmation). Not submitted.

### RL-258 — 2026-11-17 — diagonal-start test submitted (owner), job 24849355
Owner submitted `fit/slurm/start_test.sh` on CSF3: array job **24849355** (40 fits, 5 tasks × 8, 24 h), queued behind
the swap follow-ups (24848752: tasks 0–2 running at submission, 3–9 pending). Read afterwards with
`fit/start_test_analysis.py` against `plans/ticket107_start_test.md` (interpretation rule still awaiting the owner's
confirmation).

### RL-259 — 2026-11-17 — off-diagonal diagnostic across K (decided stage-0 diagnostic); every facet's numbering is free (correction)
`fit/offdiag_diagnostic_pass1.py` → `results/stage0/offdiag_diagnostic_pass1.{json,log}`; all converged pass-1 λ = 0 fits
(1,195), per relation × loss × approach × K, medians. **Effective number of partner communities** (label-free), K 3 → 32:
squared error — article×journal 1.03 → 6.1 (approach 1) / 1.00 → 6.1 (approach 2); author×affiliation 1.4 → 4.8;
article×affiliation 1.8 → 5.0; author×article 1.5 → 3.6; article×article 1.3 → 5.2; child×article 1.1–1.9; rising
steadily with K (K* = 20: 3.0–4.7). KL — author×affiliation 1.00–1.11; article×affiliation 1.00–1.11; author×article
1.00–1.22; article×article 1.05–1.16; article×journal 1.0–1.8; child×article 1.00 at every K. child×parent 1.00 everywhere.
Off-diagonal share in tie-weight units as fitted vs after one-to-one renumbering of the column facet (K*): KL
author×affiliation 0.85 → 0.04, author×article 0.44 → 0.08, article×affiliation 0.62 → 0.09, article×journal 0.67–0.71
→ 0.26–0.29; squared error 0.88–0.99 → 0.59–0.65 (social), child×article 0.42–0.43 → 0.24–0.26. Core-cell form beside
it (decided): same pattern. **Correction (supersedes RL-253/255 wording "single-relation facets" and the statement to the
owner that renumbering articles would change the loss):** with free link matrices, renumbering ANY one facet's
communities, with every link matrix touching it rearranged on that side, leaves every reconstructed value unchanged — checked
on a KL approach-1 K = 13 fit (authors alone, authors + organisations, children + parents, journals: max relative change
of reconstructed values at visible ties and hidden cells 5e-17–2e-16). So "community k is the same number across facets"
(R-A) is not fixed by the loss for any facet; it is fixed only by the start (NNDSVD aligns children, parents and
articles; propagation aligns authors, organisations and journals to articles) and kept or lost along the optimisation
path. Measured drift as fitted: semantic facets stay aligned (child×article, child×parent); social facets drift (KL
author×article 0.44 as fitted vs 0.08 renumbered). Consistent with the toy's per-relation permutation issue
(FINDINGS §14). Consequence: measurements that combine facets by community number (presence by domain, mono-domain rule,
detachment, swap presence measures, Track A/B matching across stacked facets) are affected to the extent of the social
drift; label-free measurements (effective partners, held-out, loss) are not. The start test's primary measurement (partners) is
label-free.

### RL-260 — 2026-11-17 — alignment of community numbering implemented (owner: "I approve the renumbering", "I agree with proposal a")
`fit/align.py`: read-time alignment of every facet's numbering to the articles' (Hungarian on tie-weight parts, one facet
at a time from the reference: children via child×article, parents via child×parent, then journals / authors /
organisations); option (a) always applied, match strength (Σ_k part(k,k) ÷ T_r) reported as fitted and aligned; saved
fits untouched; per fit `aligned.json` next to the fit on RDS (permutations, match strength, presence / domain / facet
presence and mono flags under the aligned numbering). Tests `fit/tests/test_align.py` (real pass-1 fits at K*, both
approaches × both losses): reconstructed values unchanged (≤ 5e-16); stored permutations reproduce the alignment
exactly; scrambling every non-article facet and re-aligning gives the same result (independent of the fitted
numbering); match strength never lower after alignment on chain relations. Example match strength as fitted → aligned:
KL approach 1 author×affiliation 0.23 → 0.96, author×article 0.84 → 0.98; squared error approach 1 child×article 0.51 →
0.86, author×article 0.09 → 0.43, author×affiliation 0.00 → 0.56, article×journal 0.06 → 0.43. **Correction to RL-259:**
"semantic facets stay aligned" holds under KL only; under squared error children's numbering drifts too (child×article
0.51 → 0.86). article×article (articles on both sides) is not renumbered: its off-diagonal part is structure. Precompute
over stage0_pass1 + swap_bare started (`results/stage0/align_precompute.log`); re-reading of mono-domain, detachment,
swap presence measures and Track A/B under the aligned numbering follows.

### RL-261 — 2026-11-17 — swap, mono-domain and detachment re-read under the aligned numbering (no fits)
`M1_ALIGNED=1` loaders (RL-260) → `results/stage0/aligned/{swap_bare,mono_domain_pass1,facet_detachment_pass1}.{json,log}`;
fitted-numbering swap measurement re-run as a check (`aligned/swap_bare_fitted_check.json`): reproduces RL-248 exactly (swap
measurement now excludes the one-band follow-up fits, which share K* and p = 1). **Swap (decided interpretation rule unchanged):**
squared error approach 1 — fitted "no change" → aligned **"heterogeneity follows the data"**: mono-domain per fit 0.67 →
1.50 (effect +0.83, margin 0.71), mixed share at 0.1 0.965 → 0.862 (−0.103, margin 0.064; falls at every step to p = 0.75);
weaker-domain median −0.059 (margin 0.088), ratio −0.013 (0.055) not beyond. KL approach 2 — fitted "heterogeneity follows
the data" → aligned **"no change"** (near miss): weaker-domain median −0.078 vs margin 0.080, ratio −0.061 vs 0.069 (seed
margins larger under alignment: 0.080 vs 0.045). Squared error approach 2 and KL approach 1: "no change" under both.
Overlap and band link are article-side measurements and do not change. **Mono-domain (pass 1, K*):** per-fit counts at the
0.1 line 0.65 → 0.85 (squared error approach 1), 0.40 → 0.52 (approach 2), KL 0 → 0.02 / 0; instances 39 / 26 / 1 / 0;
mono in the same direction in at most 3 of 9–10 seeds → still **no mono-domain community by the decided rule**.
**Detachment (K*, per fit, fitted → aligned):** squared error approach 1 article → journal 1.11 → 0.52, child → article
0.43 → 0.15, author → organisation 1.54 → 1.59; KL approach 1 author → organisation 2.40 → 1.60, article → journal 0.86 →
0.74; approach 2 squared error article → journal 0.68 → 0.20, article → organisation 0.76 → 0.76; KL article → journal
1.40 → 1.10, article → organisation 1.46 → 1.14. Recurring in the majority of seeds: 1 (squared error approach 1), 2 (KL
approach 1), 0, 0. Stage-0 selection under the aligned numbering (stability gate, vetoes, K choice) running
(`/mnt/hum01-rds/.../stage0_pass1/_aggregate_aligned.json`).

### RL-262 — 2026-11-17 — why detachment remains after alignment: shared main partner (no fits)
Aligned numbering, pass 1 at K*, per fit: number of organisation communities that are the **main partner** (largest
reconstructed tie weight) of two or more author (approach 1) / article (approach 2) communities: median 1 (KL approach 1),
5 (squared error approach 1), 2 (KL approach 2). Detached communities (row facet present ≥ 0.5, organisations under the
same number < 0.1): KL approach 1 — 80 cases, 68 have a main partner that is also another row community's main partner
(the one-to-one alignment gave it to the other), 74 have an essentially empty organisation column under their own number
(organisation side < 0.001); squared error approach 1 — 73 / 68 / 62; KL approach 2 — 57 / 57 / 53. → Remaining
detachment is mostly two row communities whose ties go mainly to the same organisation community, with the organisation
facet using fewer distinct communities than K; the leftover organisation column carries almost nothing. Wording fixed for
the owner: not "communities sharing a community". Aligned stage-0 selection restarted detached (previous run stopped
with the session, no output).

### RL-263 — 2026-11-17 — stage-0 selection under the aligned numbering; seed agreement of social facets (no fits)
`M1_ALIGNED=1 python -m fit.aggregate --root …/m1_fits --stage stage0_pass1` → `…/stage0_pass1/_aggregate_aligned.json`
(log `results/stage0/aligned/aggregate_pass1.log`); compared with `_aggregate.json` (fitted numbering).
**K choice unchanged in all four settings** (band, value removals, candidates, best K identical: squared error K* = 20,
candidates 13/20; KL K* = 13, candidates 5/8/13). Held-out existence and value are identical (they read reconstructed
values, which renumbering does not change). Ghost veto unchanged (0 everywhere). **Stability gate and child×article
alignment veto** (both read community numbers across facets) change only below the band: squared error K = 3 and 5
(e.g. approach 2 K = 3 gate failures 14 → 5 fits, K = 5 alignment failures 11 → 0; approach 1 K = 3 alignment failures
20 → 33); no K inside the band fails either check under either numbering, at any counting fraction (0.1–0.5).
**Seed agreement (Track A/B, chance-adjusted, mean over groups), K*:** KL rises slightly (approach 1 B 0.328 → 0.343;
approach 2 0.347 → 0.395). Squared error falls: approach 1 A 0.343 → 0.189, B 0.545 → 0.277; approach 2 A 0.346 → 0.214,
B 0.542 → 0.335. The fall is in the social facets (per-facet Track B, squared error approach 1: author 0.63 → 0.18,
journal 0.52 → 0.17, organisation 0.53 → 0.15; child and parent unchanged).
**Check (`fit/perfacet_stability_kstar.py` → `results/stage0/aligned/perfacet_stability_kstar.{json,log}`):** per-facet
Track B, chance-adjusted, all groups at K*, three ways: (1) one matching across all facets (the decided method) under the
fitted numbering; (2) the same under the aligned numbering; (3) each facet matched across seeds on its own (does not
depend on numbering). Squared error approach 1: author 0.545 / −0.002 / 0.594; journal 0.415 / −0.018 / 0.456;
organisation 0.435 / −0.014 / 0.471; article 0.559 / 0.369 / 0.610; child 0.505 / 0.516 / 0.516; parent 0.811 / 0.807 /
0.810. Approach 2: journal 0.347 / −0.018 / 0.428; organisation 0.498 / −0.003 / 0.557. KL (both approaches): (2) ≈ (3)
for every facet (e.g. approach 2 organisation 0.166 / 0.337 / 0.294).
→ **Interpretation.** Under squared error, each social facet's own grouping of entities is as reproducible across seeds as the
semantic facets' (3); what is not reproducible is **which article community a social community is aligned to**: under
the aligned numbering it agrees across seeds at chance level (2 ≈ 0). The agreement under the fitted numbering (1) comes
from the start (social memberships are propagated from articles and keep the start's numbering), not from the data.
Under KL the aligned numbering is reproducible. This is the seed-level counterpart of the spread in RL-255/259 (3–5
partner communities under squared error): with several partners, the one-to-one match picks a different partner in
different seeds. Bears on R-A under squared error and on reading the diagonal-start test; does not change K*. The
stability gate still passes under squared error because article, child and parent carry the mean over facets.

### RL-264 — 2026-11-18 — reference values for the owner's relaxed diagonal rule (no fits)
Owner (2026-11-18): "we demand higher main diagonal score for the anchor matrices (child*article) which makes the
community socio-semantic. For the rest I would consider relaxing the assumption and requiring that main diagonal > any
off diagonal value", with the caveat that true communities may have diverse practices (an ongoing split publishing in
different journals; an emerging community whose members are at different universities and rarely collaborate).
Read on pass-1 fits at K*, all groups, seeds 1–10, aligned numbering (`fit/relaxed_rule_reference.py` →
`results/stage0/aligned/relaxed_rule_reference.json`). Per relation, median over fits: share of reconstructed tie weight
in communities whose own-numbered cell of the parts table exceeds every other cell of its row and of its column ("both";
weighted by half credit), and the number of such communities of K.

| Relation | KL a1 (K 13) | SE a1 (K 20) | KL a2 (K 13) | SE a2 (K 20) |
|---|---|---|---|---|
| child×article | 1.00 (13) | 0.87 (13) | 1.00 (13) | 0.86 (13) |
| child×parent | 1.00 (13) | 1.00 (20) | 1.00 (13) | 1.00 (20) |
| author×article | 0.96 (11) | 0.46 (6) | — | — |
| author×affiliation | 0.98 (10) | 0.56 (5) | — | — |
| article×affiliation | — | — | 0.96 (11) | 0.54 (5) |
| article×journal | 0.84 (10) | 0.57 (6) | 0.82 (9) | 0.50 (5) |
| article×article | — | — | 0.55 (6) | 0.00 (0) |

Row-only / column-only shares in the JSON (e.g. squared error approach 1 article×journal: row 0.83, column 0.47).
→ Under KL the relaxed rule holds for most communities in every relation except article×article; under squared error
it holds for about half the tie weight in the social relations (5–6 of 20 communities) and for 13 of 20 in the anchor.

### RL-265 — 2026-11-18 — diagonal-start test: interpretation rule revised to the owner's diagonal rule (no fits read)
Owner approved the revised interpretation rule (design doc 2026-11-18). `fit/start_test_analysis.py` rewritten before any start-test
fit was read (20 of 40 on RDS at the time):
- aligned numbering throughout;
- diagonal rule (part(k,k) > every other cell of its row and column) for every relation except child×article, including
  article×article under both losses;
- child×article guard > 0.5 (`ANCHOR_UNIT`, owner's choice pending; the script refuses to classify until it is set);
- failures with main partners, per-community main partners in every relation, and recurrence of failures across seeds
  (each facet matched across seeds on its own; recurs = in more than half of the other seeds);
- outcomes 1 start artefact / 2 start not the cause / 3 trade-off / 4 mixed; KL control.
`--dry-run` (reference as both arms) runs in 3 min on incline: every paired difference 0, outcome 2 everywhere, as
expected. Reference values (pass 1, group 1): see `plans/ticket107_start_test.md` §4. Notable: rule failures almost never
recur across seeds under squared error (recurring share of failure weight 0–0.11); under KL, article×article failures
recur in 0.51 of their weight (articles sharing authors across topic communities, reproducibly).
Checks: article×article is P5 of chunk12v3 (articles linked through shared persons), not citations — the assistant's
description of it as citations (message of 2026-11-18) was wrong, and RL-260's phrase "its off-diagonal part is
structure" was an unsupported aside (the relation is not renumbered because both sides are articles). Its masked
self-cells (an article with itself) are 0.2 % (squared error) / 0.4 % (KL) of the reconstructed tie weight and change
no measurement. Under squared error, only 1.2 % of article×article tie weight lies on the diagonal (KL 0.55; 1/K would be
0.05).

### RL-266 — 2026-11-18 — child×article requirement per community (owner's decision), measured on pass 1 (no fits)
Owner decided the anchor guard is per community (design doc 2026-11-18): in child×article, every community's
own-numbered cell > half of its child×article tie weight, children side and articles side. `fit/start_test_analysis.py`:
`ANCHOR_UNIT = "community"`, plus paired differences in the number of passing communities and their tie-weight share.
All pass-1 fits, every K, aligned numbering (`fit/anchor_community_rule_by_k.py` →
`results/stage0/aligned/anchor_community_rule_by_k.json`). Each table cell: fits in which every community passes / fits;
median number of failing communities per fit; failing communities' combined tie weight ÷ the fit's total child×article
reconstructed tie weight, each community's tie weight being its half credit (median over fits).

| K | SE a1 | SE a2 | KL a1 | KL a2 |
|---|---|---|---|---|
| 3 | 0/50; 2; 0.06 | 0/50; 2; 0.06 | 50/50 | 50/50 |
| 5 | 0/50; 2; 0.02 | 0/50; 3; 0.04 | 50/50 | 50/50 |
| 8 | 0/50; 3; 0.04 | 0/49; 3; 0.07 | 50/50 | 50/50 |
| 13 | 0/50; 5; 0.09 | 0/50; 5; 0.17 | 50/50 | 50/50 |
| 20 | 0/46; 8; 0.16 | 0/50; 8; 0.15 | 50/50 | 50/50 |
| 32 | 0/50; 14; 0.05 | 0/50; 14; 0.09 | 38/50 | 34/50 |

→ Squared error never meets the requirement; its failing communities carry little child×article tie weight (2–17 %).
At K = 3, 2 of 3 communities fail with 6 % of the weight. KL meets it up to K = 20. Whether it becomes a veto in
K choice / loss choice is put to the owner.

### RL-267 — 2026-11-18 — are the communities failing the child×article requirement ghosts? (no fits)
`fit/anchor_failures_vs_ghosts.py` → `results/stage0/aligned/anchor_failures_vs_ghosts.json`. Pass 1, squared error,
K* = 20, all groups, converged seeds, aligned numbering; failing = own-numbered child×article cell ≤ half of the
community's child×article tie weight on either side (RL-266). **Ghosts by the M1 definition** (no placed entity in any
facet has the community as its largest weighted membership; `measures.ghosts`, 2026-11-07): **0** of 358 failing
communities (approach 1) and 0 of 379 (approach 2); also 0 among passing ones. Profile (medians per community, failing
vs passing; "placed main members" = placed entities whose largest weighted membership is the community):

| | Approach 1 failing | Approach 1 passing | Approach 2 failing | Approach 2 passing |
|---|---|---|---|---|
| placed main members: articles | 0 | 5 | 0 | 4 |
| placed main members: child hyperedges | 261 | 3,618 | 378 | 3,560 |
| placed main members: parent hyperedges | 969 | 734 | 1,159 | 702 |
| placed main members: authors / organisations / journals | 5.5 / 3 / 0 | 8 / 2 / 1 | — / 2 / 1 | — / 2 / 1 |
| size: community's half credit averaged over relations × K (1 = fair share) | 0.51 | 0.75 | 0.52 | 0.67 |
| communities below 0.5 × fair share (toy-era low-mass line, CLAUDE.md §4.22) | 179 of 358 | 194 of 562 | 184 of 379 | 218 of 621 |

→ Not ghosts. They are communities whose semantics (mainly parent hyperedges, fewer child hyperedges) is not matched by
articles of their own: no placed article has them as its largest membership. Size separates them only weakly.
"Placed" is the strict in-sample subset (reproduced share beyond the degree-only rule by more than the seed SD), so
placed counts are small for articles.

### RL-268 — 2026-11-18 — swap follow-ups (i) one band, (ii) larger K: read (no new fits)
Job 24848752 finished: 80/80 converged, no errors; 62 fits newly aligned (`fit.align --stages swap_bare`; all 240 swap
fits now have aligned.json). New `fit/swap_followup_analysis.py` → `results/stage0/swap_followup.{json,log}` (fitted
numbering) and `results/stage0/aligned/swap_followup.{json,log}` (aligned, primary). Decided swap measures and margins;
step 1 of the decided rule (p = 1 vs p = 0; no intermediate p, so no reversal check). Hold-out group 1, seeds 1–10
(squared error approach 1, p = 0 at K*: 9 converged). Verdicts, aligned numbering (fitted in brackets where it differs):

| Comparison | SE a1 | SE a2 | KL a1 | KL a2 |
|---|---|---|---|---|
| (i) one band p = 1 vs p = 0, K* | no change | no change | no change | no change |
| bare swap: banded p = 1 vs p = 0, K* (as RL-261) | follows the data | no change | no change | no change (follows) |
| one band vs banded, both p = 1, K* | no change (conflicting: mono-domain −0.60 vs margin 0.57) | no change | no change | no change |
| (ii) banded p = 1 vs p = 0, larger K (SE 32, KL 20) | no change | no change | no change (follows: ratio −0.032 vs 0.029) | no change |

Squared error approach 1, aligned, effect (margin): one band vs p = 0 mono-domain per fit +0.83 (1.03), mixed share at
0.1 −0.097 (0.100) — the same size as the banded swap (+0.83 (0.71), −0.103 (0.063)), but the one-band arm's seeds vary
more; one band vs banded: 0.00 (0.86), +0.006 (0.098). Larger K: mono-domain per fit already 2.2–2.6 at p = 0 under
squared error (vs 0.6–0.7 at K = 20), and unchanged at p = 1 (+0.1 (1.2), +0.0 (1.0)). Band link (Cramér's V above
shuffle) one band 0.006–0.011 vs banded 0.021–0.044: the one-band swap does remove the degree-band link. Overlap
(article side): unchanged by one band (e.g. KL a1 0.925 at p = 0, banded and one band). The fitted-numbering banded K*
result for SE a1 here (mixed share −0.022 vs margin 0.021, "follows") differs from RL-248 ("no change") only through the
random seed halvings of the margin: a call at the margin.
Reported beside (reporting only): child×article requirement per community — squared error fails in every fit of every
arm (7–8 failing communities at K = 20, 14 at K = 32), KL passes in every fit; diagonal rule shares (aligned) show no
consistent change with the swap (e.g. SE a1 author×article 0.46 p = 0, 0.66 banded, 0.46 one band; KL a2 article×article
0.60 / 0.65 / 0.48 at K = 13, 0.19 / 0.01 at K = 20).
→ Neither explanation of "no change" holds: removing the degree bands (explanation 1) adds nothing to the effect, and a
larger K (explanation 2) does not let the swap separate the domains. The presence measurements change little when people
and ideas are unlinked; the article-side overlap stays high under KL even with one band.

### RL-269 — 2026-11-18 — diagonal-start test read (job 24849355)
40/40 fits finished, no errors; aligned (`fit.align --stages start_test`). **Convergence (8,000-epoch ceiling):** KL
10/10 in both approaches (diagonal arm faster: median 2,304 vs 2,993 epochs approach 1; 1,850 vs 2,133 approach 2);
**squared error 3/10 (approach 1) and 0/10 (approach 2)**. The unconverged squared-error fits are close to the stopping
rule but still descending: relative change over the last 20 epochs 1.4–4.4e-4 (rule: < 1e-4), loss falling ≈ 0.01 per
1,000 epochs; they pass the reference arm's final data loss (median 0.987) at about epoch 4,000 and end at 0.918–0.936.
About 4 h per squared-error fit (KL 0.5–0.9 h).
`fit/start_test_analysis.py` (decided rule, converged seeds paired) → `results/stage0/start_test.{json,log}`. Script
change before reading: an arm with fewer than 2 seeds converged in both arms is reported "not readable" (was a crash);
recurrence needs ≥ 2 converged seeds. Supplementary measurement, **not the decided rule** (every fit at its last epoch
counted, labelled): `--include-unconverged` → `results/stage0/start_test_supplementary.{json,log}`.
**KL (control; decided rule, 10 paired seeds): "changed" — the diagonal start is better on every measurement.** Data loss
lower (approach 1 −5.96, SE 0.59, on ≈ 1,382; approach 2 −4.89, SE 0.33); held-out existence +0.0013 (SE 0.0005) /
+0.0006 (noise), value +0.0035 / +0.0086 (both beyond 2 SE); social relation losses lower, child×parent loss higher
(+2.0 / +2.8). Diagonal rule share → 1.00 in every relation (approach 1: author×article 0.96, author×affiliation 0.99,
article×journal 0.90 → 1.00; approach 2: article×affiliation 0.95, **article×article 0.60**, article×journal 0.76 →
1.00); partner communities → 1.00; no rule failure left. Detached communities per fit −2.4 / −2.3. Stability (aligned,
chance-adjusted Track B) 0.359 → 0.443 / 0.405 → 0.461; gate 10/10 both arms. Anchor requirement met in every fit, both
arms. Note: KL approach 2 article×article failures in the reference recurred across seeds (0.51 of their weight) and
vanish in the diagonal arm with a better fit → recurrence across seeds can come from a shared start, not only from a
real practice.
**Squared error, decided rule: not readable** (approach 1: 2 seeds converged in both arms; approach 2: none).
**Squared error, supplementary (all 10 seeds, last epoch):** data loss −0.060 (SE 0.003) / −0.055 (0.001); held-out
existence −0.008 / −0.011 (lower beyond 2 SE), value +0.012 / +0.023 (higher). Diagonal rule share in the social
relations ≈ 0.5 → 0.96–1.00 (approach 2 article×article 0.00 → 0.96); partner communities 2.9–4.8 → 1.0–1.6.
child×article: within share 0.78 → 0.94 / 0.73 → 0.90, but communities with more than half of their child×article tie
weight on their own number 12.5 → 9 / 12.5 → 8.5 of 20 (more failing communities, each smaller: failing communities'
combined tie weight ÷ the fit's child×article tie weight 0.16 → 0.04 / 0.15 → 0.08) → anchor guard not met. Presence:
mixed share at 0.1 0.96 → 0.75 / 0.98 → 0.78; weaker-domain median 0.43 → 0.12 / 0.41 → 0.10: **communities separate
by domain under the diagonal start.** Outcome by the pre-stated logic: 3 (trade-off) for every social relation, set off
by held-out existence and the anchor guard, not by data loss (which favours the diagonal start); child×parent is 1.00
in both arms (ceiling), so the setting label "4, mixed" is an artefact of the rule. Stability for the diagonal arm is
not readable (3 / 0 converged fits).

### RL-270 — 2026-11-18 — child×article requirement on pass-2 fits; closure check of the diagonal start (no fits)
(1) Pass-2 fits aligned (`fit.align --stages stage0_pass2`, 800 fits). `fit/anchor_community_rule_by_k.py --stage
stage0_pass2` → `results/stage0/aligned/anchor_community_rule_by_k_pass2.json`: with λ_child on, squared error fails
the child×article requirement in **every** fit at every r (K 20: 0/49–50 fits pass per r; failing communities 8–10;
their combined tie weight ÷ the fit's child×article tie weight 0.16–0.21); KL passes in every fit at every r (K 13).
So λ_child does not repair squared error on this requirement; pass 3 (each loss at its λ*) cannot change it.
(2) `fit/closure_check.py` → `results/stage0/aligned/closure_check.json` (owner's concern that the diagonal start may
over-close communities). Start-test arms, group 1, seeds 1–10, aligned numbering; each entity's main community =
largest weighted membership. Per relation: share of observed (visible) tie weight crossing main-community boundaries
(data), the same share of the reconstructed tie weight over the loss cells (reconstruction), ratio reconstruction ÷ data
(< 1 = more closed than the data), chance share. KL, reference → diagonal arm, medians over fits:

| Relation | data | reconstruction | ratio | chance |
|---|---|---|---|---|
| a1 author×article | 0.41 → 0.24 | 0.38 → 0.25 | 0.95 → 1.04 | 0.92 |
| a1 author×affiliation | 0.30 → 0.22 | 0.33 → 0.29 | 1.10 → 1.29 | 0.89–0.91 |
| a1 article×journal | 0.71 → 0.67 | 0.67 → 0.61 | 0.95 → 0.91 | 0.92 |
| a2 article×affiliation | 0.46 → 0.37 | 0.48 → 0.38 | 1.05 → 1.01 | 0.91 |
| a2 **article×article** | 0.64 → 0.40 | 0.54 → **0.17** | 0.84 → **0.41** | 0.88–0.91 |
| a2 article×journal | 0.73 → 0.66 | 0.70 → 0.60 | 0.97 → 0.91 | 0.91 |
| child×article (both) | 0.34–0.36 | 0.34–0.37 | 0.96–1.05 | 0.92 |

→ The parts table's 1.00 (all reconstructed tie weight on same-numbered community pairs) does not mean ties stay
inside communities: entities keep mixed memberships, so the reconstruction still carries 25–60 % of the tie weight
across main-community boundaries, close to the data's own share (ratio 0.9–1.3) in every relation except
**article×article** (articles linked through shared authors, approach 2), where the diagonal arm reconstructs 0.17 against
the data's 0.40 (over-closure; reference 0.84). The diagonal arm's partition itself puts more of the data within
communities (data share falls, e.g. author×article 0.41 → 0.24) — both well below chance (≈ 0.9). Limit: the partition
is the model's own.

### RL-271 — 2026-11-18 — idf vs log-degree weighting of child hyperedges: where the weight goes (no fits)
Owner's idea (design doc 2026-11-18): replace idf by a log transform so that frequent entities stay more frequent but
stand out less. Trial build (`psych_trial_v3`): 2,136 articles, 97,850 child hyperedges; articles per child hyperedge
(df): median 1, 90th percentile 1, 99th 14, 99.9th 127, max 1,142; **91 % appear in one article**. A child hyperedge's
total child×article weight (column sum; ignoring log(1 + tf) and the articles' partial row normalisation) under:
no weighting = df; current idf = df · (ln(N/(df + 1)) + 1); log-degree = log(1 + df) (each tie × log(1 + df) ÷ df).
df = 1 / 10 / 100 / 1,000: none 1 / 10 / 100 / 1,000; idf 8 / 63 / 405 / 1,758; log-degree 0.69 / 2.4 / 4.6 / 6.9.
Share of all child×article column weight on child hyperedges in one article: none 0.51, idf 0.62, **log-degree 0.80**;
in ≥ 10 articles: 0.35 / 0.23 / **0.06**. → Log-degree damping on the child side would put 80 % of the semantic anchor's
weight on child hyperedges that cannot link two articles (CLAUDE.md §4.21 (d)), and shrink shared ones to 6 %.

### RL-272 — 2026-11-18 — GPT triangulation of the social log-damping arm reviewed; total-mass check (no fits)
File `triangulation on log weighting by GPT` (repo root, owner's commit ca99a41). Checked against code and data:
(1) log(1 + d) ÷ d correct (agreed); GPT's log₂ variant differs by a constant factor, removed exactly by the
whole-relation normalisation → equivalent. (2) Correction of our own text: the Euclidean (L2) row scaling is on the
other side of the affiliation relations (persons, approach 1; articles, approach 2), not on organisations; organisation
columns are undamped; GPT's point stands that damping one side multiplies with the other side's weights, so an entity's
total is log(1 + d) only for binary ties. (3) GPT's point on the KL loss confirmed: relations are scaled to Frobenius
norm 1 over visible cells (`data.fit_data`) and the KL loss of a relation scales with its total mass (KL(cx‖cy) = c ·
KL(x‖y)). Measured on the trial build (hold-out group 1, visible ties): total mass (sum of values) after the Frobenius
scaling, undamped → damped: article×journal 46.2 → 32.9 (× 0.71), author×affiliation 107.0 → 90.8 (× 0.85),
article×affiliation 63.2 → 58.4 (× 0.92), author×article 100.2 → 99.5 (× 0.99) — damping makes values less equal, so
under a fixed L2 norm the relation loses mass and therefore weight in the KL loss: a confound with the relation weights.
Weight held by the top 1 % of entities: journals 0.19 → 0.03, organisations 0.11 → 0.03–0.04, authors 0.04 → 0.03
(author article counts ≤ 17 in the trial, so the author part changes little). (4) Data transformation vs weighted loss:
like all current weighting, the arm transforms observed tie values (zeros unchanged). Not raised by GPT: d must be
counted per fold on visible ties only (as the per-fold weights, 2026-11-03), or hidden ties leak into the weights.

### RL-273 — 2026-11-18 — GPT review of the mass-restoration proposal; M1 code checked against its conditions (no fits)
Review: `triangulation on log weighting by GPT`, from line 136 (pasted by the owner). Its verdicts: holding total mass
fixed (not the Frobenius norm) is the right invariant for a relation's overall scale under KL — correct; restoring
each damped relation to its undamped visible mass — recommended as the primary arm; data rescaling vs multiplying w_r —
equal objectives and optima, conditionally; equal Adam trajectories — not established; "the relation's loss share is
unchanged" — too strong (only the overall scale is held; the realised loss may change, which is the intended effect).
Conditions checked in the code: (a) one core matrix per relation, each its own Adam group with step size × its current
RMS (`solver.fit`, lr_mode "recompute", the production default) → rescaling Z_r by q rescales its steps by q:
equivariant; (b) no weight decay, no gradient clipping, no penalty on the size of Z_r (stage-0 fits have no terms);
(c) zero cells enter the KL loss through Σ x̂ over observed rows × all columns minus hidden and masked cells
(`loss.relation_loss`) → scale with Z_r; (d) Z_r is a direct parameter (no softplus). Not exactly equivariant: the
positivity floor (clamp at 1e-7, absolute), Adam's ε (1e-8, absolute), and the start (social core matrices are not
scaled to the data) — small for q between 1.0 and 1.4. Not raised by the review: the weighted memberships
(`terms.column_weights`, `measures.weighted_memberships`) add up the relations touching a facet by the size of their
core matrices, so they read the relations' scale. Data rescaling keeps that measurement on the undamped relation's scale;
multiplying w_r would not (Z_r stays at the damped scale) — the two are not equivalent for the membership measures or
for terms that read them. Open, not in the review: the values the hidden ties are scored against in this arm.

### RL-274 — 2026-11-18 — Social log-damping arm coded; equivalence test prepared (18 fits, not submitted); entity totals
Owner: "shall we check first that rescaling and w_r work same way?", "shall we remeasure the positivity floor and adam
ε as well as other parameters", "If you think there is nothing to discuss right now, please prepare the test" (pending
points judged not to change the test: matched starts make the start question irrelevant to it; terms off). Code:
`data.damp_values` / `fit_data(log_damping="data"|"weight")` (d = visible ties in the fold, d = 0 read as 1, hidden
ties get the same factor, mass restored per GPT §F order); `run_fit` arm keys `log_damping`, `damping_start: matched`;
spec.json records damping info and relation weights; `plan.damping_test` (18 jobs: KL, K 13, both approaches, group
1, seeds 1–3, arms weight / data_matched / data, diagonal start); `slurm/damping_test.sh`; measurement script
`damping_test_analysis.py`; unit test `tests/test_damping.py`. Checks (no fits; plans/ticket107_damping_test.md §5):
masses reproduce RL-272; smoke run 30 epochs: matched A and B equal to float32 precision; under the diagonal start
92 % of core cells sit at the positivity floor (the setting most likely to break exact equivalence); gradients far
above ε; step-size floor not reached. Entity totals (`damping_entity_totals.py`): totals still rise with d; largest
journals' mass share 0.47 → 0.12, largest organisations' 0.17 → 0.05; author×article changes little in the trial.

### RL-275 — 2026-11-18 — Damping test submitted (job 24899341); KL core matrices end exactly diagonal (saved fits, no new fits)
Owner submitted `damping_test.sh` (18 fits, 3 tasks). Found while dry-running the measurement script and checked on the
saved KL fits at K = 13 (hold-out group 1, seeds 1–10; pass 1 = random social start, start test = diagonal social
start): **share of off-diagonal core cells at the positivity floor (1e-7)** and **off-diagonal share of reconstructed
tie weight (Σ_{k≠l} part(k,l) ÷ T)**, medians over fits.
- Semantic relations (child×article, child×parent), both starts: 1.000 at the floor; off-diagonal share 0.0000. The
  anchors start diagonal (NNDSVD singular values + 1e-4 off the diagonal) in both arms and stay exactly diagonal.
- Social relations, random start: 0.91–0.99 at the floor; off-diagonal share approach 1 article×journal 0.24,
  author×article 0.07, author×affiliation 0.03; approach 2 article×article 0.41, article×journal 0.31,
  article×affiliation 0.10.
- Social relations, diagonal start: 1.000 at the floor (min over fits 0.98–1.00); off-diagonal share 0.0000 in every
  relation.
First-order check (gradient of the training loss at the saved solution, float64): no floor cell has a negative
gradient in any fit, either start — raising any single floor cell would raise the loss, so the diagonal cores are a
genuine constrained local optimum, not the optimiser stuck at the clamp (and the diagonal start's training loss is
lower, RL-269). Consequences: under KL (i) the child×article requirement and, under the diagonal start, the diagonal
rule are met by construction (no off-diagonal weight exists), so they cannot fail as tests; (ii) under the diagonal
start a tie between communities can be reconstructed only through the two entities' mixed memberships, never through a
community-to-community link — the mechanism behind the article×article closure ratio 0.41 (RL-270).

### RL-276 — 2026-11-19 — Start trade-off per relation (saved start-test fits, KL, K 13, group 1, 10 paired seeds; no fits)
Owner's check 1b2 ("the way other matrices are initialised does not worsen the article*article reconstruction accuracy
more than it improves the accuracy of others"). Final training loss per relation, diagonal start − random start, mean
over seeds (SE), and weighted by w_r (sums to the total change). Approach 1: child×parent +2.03 (0.30; +0.07 %),
child×article +0.56 (0.42), author×article −9.37 (1.53; −1.6 %), author×affiliation −25.5 (2.7; −4.5 %),
article×journal −4.75 (0.53; −2.4 %); weighted total −5.96 (0.59). Approach 2: child×parent +2.81 (0.15; +0.09 %),
child×article −4.33 (0.81; −0.3 %), article×affiliation −14.8 (1.6; −4.4 %), **article×article −2.63 (1.35; −1.3 %)**,
article×journal −9.66 (0.50; −4.8 %); weighted total −4.89 (0.33). Interpretation: by training loss the diagonal start does
not worsen article×article (slightly better, ≈ 2 SE); only child×parent worsens, by < 0.1 %. Yet article×article's
closure ratio is 0.41 (RL-270): the loss over all cells and the share of cross-community tie weight reconstructed disagree
for this relation. article×article has no hidden cells, so no held-out measurement. Limit: compares random vs fully
diagonal starts only; a start with room for off-diagonal links is not yet fitted.

### RL-277 — 2026-11-19 — Do memberships blur to make up for missing off-diagonal links? (saved fits, no new fits)
Owner's question on the caveat to 1b1 (a closure ratio near 1 may hold only because memberships blur). `fit/blurring_check.py`
→ `results/stage0/aligned/blurring_check.{json,log}`. KL, K 13, group 1, 10 paired seeds, random social start (pass 1)
vs diagonal social start (start test), aligned numbering. Main communities by largest weighted membership; a tie is
"crossing" if its two ends have different main communities. Co-membership of a tie's ends = Σ_k p_k q_k (chance =
Σ_k p̄_k q̄_k, ≈ 0.08–0.09). Findings (random → diagonal): (1) memberships overall get sharper, not blurrier — mean
entropy authors 0.72 → 0.45 bits, journals 0.87 → 0.78 / 1.00 → 0.80, organisations (approach 2) 0.63 → 0.46, articles
(approach 2) 0.36 → 0.31; (2) the partition follows the social ties more: crossing share of tie weight author×affiliation
0.81 → 0.22, author×article 0.50 → 0.24, article×affiliation 0.76 → 0.37, article×article 0.66 → 0.40, article×journal
0.82 → 0.66 / 0.82 → 0.66; semantic relations unchanged; (3) the remaining crossing ties are reconstructed through shared
membership: co-membership on crossing ties author×affiliation 0.05 → 0.34, author×article 0.17 → 0.35, article×affiliation
0.07 → 0.22, article×article 0.14 → 0.24, article×journal 0.08 → 0.14 (random start: at or below chance), and the
row-end entities of crossing ties are more spread than the facet average (authors at crossing author×article ties 0.95
bits vs 0.45 for all authors; author×affiliation 0.92 vs 0.48; articles at crossing article×article ties 0.53 vs 0.38).
Interpretation: the caveat holds in a local form — under diagonal cores the entities at the ends of crossing ties carry mixed
memberships while the rest of their facet sharpens. [Precision added 2026-11-19: their spread is about the same as
under the random start (authors at crossing author×article ties 0.95 → 0.95 bits, author×affiliation 0.79 → 0.92,
articles at crossing article×article ties 0.57 → 0.53); what changes is that their memberships now overlap the other
end's (co-membership up). "Crossing share" is a share of the OBSERVED tie weight under each fit's own partition, so its
fall reflects re-assignment of main communities, not different data.] Whether that mixing is real dual belonging or compensation for missing links cannot
be told here: the random start (which has off-diagonal links) reconstructs crossing ties poorly (co-membership at chance,
higher loss), so it is no counterfactual; a start with room for off-diagonal links (proposed S2/S3) is. Limit: crossing
ties are defined by each fit's own main communities, so the two arms' crossing sets differ.

### RL-278 — 2026-11-19 — Start test 2 prepared (130 fits, not submitted); cell-key defect found and fixed
Owner: "I agree with S1–S3; test 3 levels, 5% 10 and 20%". Plan and expected outcomes: `plans/ticket107_start_test2.md`.
Code: `init.offdiagonal_start` (off-diagonal cell (k,l) = level · √(d_k d_l), whole core rescaled so the relation's
starting reconstruction keeps its Frobenius norm; social cores, and with `semantic` the anchor cores); `run_fit` job
keys `random_links` (S1: these relations keep the hybrid start's random core), `offdiag_level`, `offdiag_semantic`;
`plan.start_test2` (KL, K 13, group 1, seeds 1–10: S1 approach 2 = 10; S2 and S3 × 5/10/20 % × both approaches = 120);
`slurm/start_test2.sh` (17 tasks × 8 fits, 12 h); measurement script `start_test2_analysis.py` (start-test measurements plus
closure ratio, off-diagonal share and floor share, blurring measurements, stability; paired against the diagonal and the
random arms). Checks: start shapes and norms as intended (approach 2, level 0.1: off-diagonal ÷ diagonal 0.100 in every
changed core, starting reconstruction norm unchanged); 3 smoke fits through `run_fit` (25 epochs, RDS scratch, deleted
afterwards) and `fit.align` ran; dry run of the measurement script on them. **Defect found by the dry run:**
`aggregate.cell_key` did not include the start variants, so `latest_fits` would have kept one fit per (approach, seed)
across all start-test-2 arms. Fixed: `START_KEYS` (social_link_start, random_links, offdiag_level, offdiag_semantic)
enter the cell key only when set — keys of all existing fits unchanged (400/400 sampled identical); start-test-2 jobs
130 distinct cells. Earlier stages unaffected (no stage mixed start variants; the start test had its own stage).

### RL-279 — 2026-11-19 — Damping equivalence test read (job 24899341); start test 2 submitted by the owner
Start test 2 submitted by the owner 2026-11-19 (job id not given). Damping test: 18/18 fits converged (approach 1:
2,197–2,384 epochs; approach 2: 1,840–2,022), no errors. `fit/damping_test_analysis.py` →
`results/stage0/damping_test.{json,log}`. (a) Implementations (data rescaling A vs relation weight B, matched start;
3 seeds): total loss relative difference 4.9e-6 / 4.5e-6 (approach 1 / 2) vs seed-to-seed 1.8e-3 / 7.5e-4 (ratio
0.003 / 0.006); total-loss paths never differ by > 1e-4 before the end; epochs differ by 0–4; reconstruction on visible
ties A vs q·B relative 3e-4–9e-4 (approach 1), 1.4e-3–1.5e-2 (approach 2) vs seed-to-seed 0.53–1.06 (ratios ≤ 0.026);
diagonal-rule shares and child×article failures identical; weighted memberships overlap 0.998–1.000 as fitted and
0.999–1.000 with B's damped cores × q → **"equivalent in practice"**. The membership difference predicted in RL-273
exists but is ≤ 0.002 at these q. Fixed-size settings: 92 % of every core matrix's cells at the floor in every arm
(all off-diagonal cells, the diagonal start) — identical in A and B; no parameter block with ≥ 1 % of gradient entries
below 10 ε; smallest block size 0.16–0.21 × its start (step-size floor 1e-3 not reached). (b) Start scale (A from the
ordinary start vs A matched): total loss 3.1e-4–4.6e-4 relative (ratio to seed spread 0.26 / 0.42), reconstruction
ratios 0.07–0.31, memberships overlap 0.91–0.99, ≈ 100 fewer epochs → "drift": the start's scale moves the solution
by about a quarter to two-fifths of the seed-to-seed spread. (d) Preview (damped A, ordinary start, vs undamped start-
test fits, 3 seeds): held-out existence −0.0018 / −0.0004 / −0.0013 (approach 1), −0.0003 / −0.0004 / +0.0010
(approach 2); diagonal rule 1.00 and no child×article failures in both (met by construction under diagonal cores) —
uninformative. Consequences: the mass restoration acts exactly as the intended relation-weight correction (measured);
the arm should run from the same start as its undamped reference (ordinary start), so the comparison differs only in
the data; the result is expected to carry over to the start chosen by start test 2.

### RL-280 — 2026-11-19 — Start test 2 read (130/130 converged, no errors)
Aligned (`fit.align --stages start_test2`); `fit/start_test2_analysis.py` → `results/stage0/start_test2.{json,log}`.
KL, K 13, group 1, seeds 1–10; paired by seed against the diagonal arm (start test) unless stated.
**Off-diagonal links do not survive from structured starts.** S2 and S3 at 5 / 10 / 20 %: every off-diagonal core cell
back at the positivity floor in every relation (median share 1.000; off-diagonal share of reconstructed tie weight
1e-6–1e-5), including the semantic cores in S3 — except article×journal at 20 %: 0.3–2.2 % of its off-diagonal cells
stay above the floor, off-diagonal share 0.002 (approach 1) / 0.021–0.026 (approach 2). Off-diagonal weight survives
only from random starts: pass 1 (article×article 0.41, article×journal 0.24–0.31) and S1 (article×article 0.19).
**Training loss (data loss, paired vs diagonal):** approach 1 S2 5 % −1.01 (SE 0.15), 10 % −0.76 (0.23), 20 % +0.57
(0.29, within); S3 5 % −1.45 (0.22), 10 % −1.28 (0.22), 20 % −0.07 (0.28, within). Approach 2 S2 5 % −0.31 (0.11),
10 % +0.19 (within), 20 % +0.82 (0.12, higher); S3 5 % −0.87 (0.10), 10 % −0.61 (0.19), 20 % −0.45 (within). S3 5 %
vs S2 5 %: −0.45 (0.19) / −0.55 (0.15), lower; S3 5 % vs S3 10 %: −0.17 (0.18) / −0.26 (0.15), within. Loss ≈ 1,376 /
1,278, so these are ≤ 0.1 %. Held-out existence: every arm within 2 SE of the diagonal arm. Held-out value: lower
beyond 2 SE at 10–20 % in S2 and at 20 % in S3 (−0.0016 to −0.0042); 5 % within noise. Stability (chance-adjusted
Track B; one number per arm, no SE): rises with the level — approach 1 diagonal 0.443, S2 0.451 / 0.458 / 0.466, S3
0.447 / 0.453 / 0.460; approach 2 0.461, S2 0.471 / 0.477 / 0.482, S3 0.469 / 0.472 / 0.477; random 0.359 / 0.405.
Child×article requirement: 13/13 communities in every fit of every arm (still met by construction: diagonal cores).
**Closure ratio article×article:** diagonal 0.41; S2/S3 0.42–0.46 (+0.02 to +0.04, beyond 2 SE from 10 %); S1 0.66
(+0.28, SE 0.03); random 0.84.
**S1 (article×article random, approach 2):** data loss +1.18 (0.27, higher); article×article's own loss +4.34 (1.3,
higher); child×article +3.14 (0.48), article×affiliation +1.32 (0.41) higher; child×parent −1.57, article×journal
−0.92 lower; weighted changes: article×article +0.72, child×article +0.78, article×affiliation +0.22, child×parent
−0.39, article×journal −0.15; held-out value −0.0061 (0.0007, lower); stability 0.452 vs 0.461.
Interpretation against the pre-stated outcomes (plans/ticket107_start_test2.md §4): S2/S3 → outcome 1 (off-diagonal cells
return to the floor; loss equal or slightly lower at 5–10 %); S1 → outcome 3 (off-diagonal survives, loss higher,
article×article's own reconstruction worse) — S1 adoption criterion not met. No dose–response in off-diagonal share
(only article×journal at 20 %); stability rises and held-out value falls with the level. Proposed start rule (§5, not
yet confirmed by the owner): lowest training loss → S3 5 % and S3 10 % tied (within 2 SE); tie-break by closure ratios
closer to 1 and higher stability → S3 10 % (article×article 0.43 vs 0.42, author×article 1.01 vs 1.02 in approach 1,
stability +0.006 / +0.003); the two are practically equivalent.

### RL-281 — 2026-11-19 — O1 decided; why KL fits fail the child×article requirement at K = 32 (saved fits, no fits)
Owner: "I think under KL O1 is indeed preffered" (design doc). Check before presenting the child×article tolerance /
veto point: pass-1 KL fits at K = 32 (random social start, all 5 groups × 10 seeds) fail the requirement in 12/50
(approach 1) and 16/50 (approach 2) fits, one community each (RL-266). Under the fitted numbering every such fit has
one child community whose child×article core column carries non-floor off-diagonal cells (31 of 31): child hyperedges
of that community are used by articles of nearly every other community. Example (approach 1, group 1, seed 6): the
community's own cell 2.26 is its whole article-side row (2.26), but only 11 % of its child-side column (19.87); its
next-largest column cells 0.95 and 0.92 come from other article communities. The community holds 2.5–3.2 % of the
child×article tie weight. In the other fits at K = 32, and in every fit at K ≤ 20, the child×article core is exactly
diagonal (off-diagonal cells at the floor), so the requirement cannot fail there. Interpretation: at K = 32 KL forms one
"shared vocabulary" child community linked to most article communities — the case the requirement exists to catch
(semantics not belonging to the community's own articles). Not yet checked under the chosen start (S3 10 %).

### RL-282 — 2026-11-19 — Profile of the child communities failing the child×article requirement at K = 32 (no fits)
Owner: "You can make this analysis, but I'd notice that idf weighting reflects rather our assumptions than reality ...
with no weighting applied most frequently used hyperedges ... should have larger values/weights". `fit/
shared_child_community_profile.py` → `results/stage0/shared_child_community_profile.{json,log}`; pass-1 KL fits at
K = 32, all groups, fitted numbering; failing community vs the median of the other communities of the same fits
(approach 1 / approach 2; 12 / 16 failing communities, one per fit).
- Its main hyperedges are few and widely used: 379 / 214 (others 3,235 / 3,226); mean document frequency 33 / 57
  (others 1.6); share used by one article 0.69 / 0.44 (others 0.91). Most-used examples (single-atom hyperedges):
  provide, generate, suggest, make, base, result, offer, develop, apply, combine, explore, improve, highlight, present,
  follow; approach 2 also model, evaluate, example, leverage, employ — generic scholarly vocabulary.
- Used evenly by the articles of almost every community: effective number of using article communities 26 / 28 of 32
  (others 1.0); its own article community's share of its child-side tie weight 0.17 / 0.12 (others 1.00).
- Size read two ways (each visible tie split among community pairs by the fitted model; summed with the weighted
  values vs raw term frequencies): child side 4.9 % / 5.0 % weighted vs 8.5 % / 9.3 % raw; article side 0.8 % / 0.6 %
  weighted, 0.5 % / 0.6 % raw; half credit 2.9 % / 2.8 % weighted vs 4.6 % / 5.1 % raw (others ≈ 3 % both ways).
  Without idf the community would carry about twice the child-side weight — idf currently discounts it.
- Social side: 4 / 8 main journals but large (median 59 / 16 visible articles per journal; others 1), holding 10 % /
  15 % of article×journal ties (others 1.4 % / 1.3 %); main articles 345 / 264 (others 44 / 43) although its article-
  side child×article weight is small; main authors / organisations about as other communities.
- Same group across fits: overlap of the 100 hyperedges with the largest membership 0.03 (others ≈ 0) — a weak
  measure (memberships near 1 for many generic hyperedges, ties broken arbitrarily); the most-used hyperedges listed
  above recur in both approaches and in different fits.
Interpretation: supports the catch-all interpretation (b) — generic academic language used by everyone plus a few very large
journals, whose articles carry little semantics of their own in this community — rather than (a) a socially large
community whose substantive vocabulary others borrow. Upstream question raised (not decided): single-atom generic
predicate / concept hyperedges in the child facet are close to stopwords for scientific prose.

### RL-283 — 2026-11-19 — child×article requirement: T1 + V1 decided; soft measurements of the K = 32 failing communities
Owner: "I choose T1 + V1" (design doc). Owner on terminology: "article community" misleads (communities span all
facets) → wording from now on: "community k read on the article side" / "the articles' memberships in k". Soft
measurements beside RL-282's argmax labels (`fit/shared_child_community_soft.py` → `results/stage0/
shared_child_community_soft.{json,log}`; each entity counted with its weighted membership), failing vs other
communities of the same fits, approach 1 / 2: soft number of hyperedges Σ_j p_jc 361 / 185 (others 3,186 / 3,168);
soft number of articles 337 / 261 (others 44 / 44); soft number of journals 3.4 / 6.7 (others 10.2 / 10.5);
membership-weighted mean document frequency of its hyperedges 19.1 / 35.6 (others 1.6); membership-weighted mean journal
size 44.5 / 25.7 visible articles (others 4.8 / 4.6); co-membership Σ_k p_k q_k of the two ends of child×article ties
reaching its hyperedges (tie-weighted, weight p_jc) 0.18 / 0.12 (others 0.55 / 0.53; chance 0.027 / 0.028); profile
overlap between a hyperedge's membership and the mean membership of the articles using it, averaged over hyperedges
(weight p_jc) 0.83 / 0.75 (others 0.80 / 0.76). Interpretation: soft sizes agree with the argmax labels; the tie-weighted
co-membership confirms that the ties reaching this community's hyperedges mostly come from articles whose memberships
lie elsewhere; the hyperedge-averaged overlap does not separate it, because most of its hyperedges by count are used
by a single article (69 % / 44 %) while the few widely used ones carry the ties — counting hyperedges equally is the
wrong unit for a question about usage (GLOSSARY: ties → co-membership).

### RL-284 — 2026-11-19 — Inventory: single-word child hyperedges (trial build, hold-out group 1, visible ties; no fits)
Child hyperedges by number of atoms — share of hyperedges / of child×article ties / of raw usage (term frequencies) /
of weighted values (log(1+tf)·idf, as fitted); mean number of articles using each: 1 word 6.8 % / 33.8 % / 43.8 % /
27.0 %, mean 8.5; 2 words 26.6 % / 25.6 % / 22.9 % / 27.1 %, mean 1.6; 3+ words 66.7 % / 40.6 % / 33.3 % / 45.9 %,
mean 1.0. Single-word hyperedges by atom type: concept 4,672, predicate 1,677, modifier 291. Single-word hyperedges
used by ≥ 10 / ≥ 50 / ≥ 100 articles: 879 / 238 / 109 hyperedges carrying 27.1 / 18.7 / 13.4 % of ties, 37.4 / 29.0 /
23.2 % of raw usage, 19.5 / 12.4 / 8.5 % of the weighted values. Multi-word hyperedges used by ≥ 50 articles: 34
(e.g. "be use", "be not", "be train", "our study", "base be", "be generate"). Context: the generic-vocabulary community
at K = 32 (RL-282) is built from such hyperedges.

### RL-285 — 2026-11-19 — Generic child hyperedges: draft classification (step 1) and role in the fits (step 2); no fits
Owner: "I approve all 3 points" (inventory and classification; role in existing fits; robustness arm only if they
matter). **Step 1** (`fit/generic_hyperedges.py`, DRAFT rule for the owner's review; review list of the 272 hyperedges
used by ≥ 50 articles: `plans/ticket107_generic_hyperedges_review.md`): G genre (every atom in a list of scientific-
writing vocabulary), F focal (only focal topic atoms: llm, bert, chatgpt …), ? ambiguous (generic in form, possibly a
method or object of this corpus: train, predict, model, performance …), S substantive. Over all child hyperedges —
hyperedges / share of ties / raw usage / weighted values: G 2,220 / 20.4 % / 25.8 % / 14.2 %; F 404 / 1.7 / 5.7 / 1.8 %;
? 556 / 2.6 / 3.1 / 2.1 %; S 94,670 / 75.2 / 65.4 / 81.9 %. Review list: G 213, ? 33, S 16, F 10. One rule bug fixed
before reporting (auxiliary be/M missing from the modifier list). **Step 2** (`fit/generic_role.py` →
`results/stage0/generic_role.{json,log}`; KL, hold-out group 1, 10 seeds; decided setting = start test 2 S3 10 % K 13,
and pass 1 at K 8 / 13 / 20 / 32; medians over fits; approach 1, approach 2 alike):
(a) Composition — every community carries about the corpus share of genre: G share of a community's child-side tie
weight median 0.14 (raw 0.26), largest 0.15–0.19 at K ≤ 20 (raw 0.27–0.31); at K = 32 largest 0.21 / 0.32 (raw 0.33
/ 0.47) — the catch-all community.
(b) Mixing — genre hyperedges' memberships are spread nearly evenly: tie-weighted entropy G 2.9 bits at K 13 (even =
3.70), ? 2.5, F 1.9, S 0.63. Communities look semantically alike mainly through them: mean pairwise cosine between
communities' child-side usage vectors at K 13 (decided setting) 0.44 with all hyperedges, 0.24 without G, 0.14 with S
only (approach 2: 0.44 / 0.25 / 0.14); at K 8: 0.51 / 0.31 / 0.20; K 32: 0.27 / 0.12 / 0.07.
(c) Held-out existence — hidden child×article ties over-represent widely used hyperedges: G 3,795 of 8,687 hidden ties
(44 %, vs 20 % of visible ties; likely the hold-out eligibility, which needs both ends to keep other ties — to check).
Within-class AP / chance (decided setting, approach 1): all 0.171 / 0.109; G 0.311 / 0.203; F 0.415 / 0.151; ? 0.327 /
0.105; S 0.052 / 0.021. Across K (pass 1, approach 1): all 0.168 / 0.171 / 0.164 / 0.163 at K 8 / 13 / 20 / 32; G 0.301
/ 0.313 / 0.296 / 0.292; S 0.054 / 0.052 / 0.053 / 0.053 — the variation of the decided score across K follows the
genre ties; the substantive ties' score is flat.
Interpretation: genre hyperedges do not form their own community below K = 32, but they (i) make every community's semantic
profile partly the same (they roughly triple the mean cosine between communities), and (ii) supply almost half of the
hidden child×article ties of the decided held-out score, so the K choice partly measures how well the model predicts
generic language. They matter by the step-2 criterion; the classification is a draft pending the owner's review.

### RL-286 — 2026-11-19 — Ambiguous class folded into substantive (owner); steps 1–2 re-run
Owner: "the examples you placed in ambiguous category belong to the substantive because they are endemic to the
computational or model building/using articles but they denote substantive actions carried by authors or someone they
cite" → `generic_hyperedges.AMBIGUOUS_IS_SUBSTANTIVE = True`; class ? retired. Classes now: G 2,220 hyperedges / 20.4 %
of ties / 25.8 % raw usage / 14.2 % weighted; F 404 / 1.7 / 5.7 / 1.8 %; S 95,226 / 77.9 / 68.4 / 84.0 %. Review list:
G 213, S 49, F 10. Step 2 re-run (`results/stage0/generic_role.{json,log}`), decided setting K 13, approach 1 (approach 2
alike): S membership entropy 0.68 bits (G 2.92); mean cosine between communities 0.44 all / 0.24 without G / 0.19 S only;
held-out existence within-class AP / chance: all 0.171 / 0.109, G 0.311 / 0.203 (3,795 hidden ties, 44 %), F 0.415 /
0.151 (296), S 0.071 / 0.029 (4,596). Across K 8 / 13 / 20 / 32 (pass 1, approach 1): S 0.073 / 0.072 / 0.073 / 0.070
(flat); G 0.301 / 0.313 / 0.296 / 0.292. Conclusions of RL-285 unchanged.

### RL-287 — 2026-11-19 — Focal hyperedges classed substantive (owner); review list rebuilt for the owner
Owner: "I agree to keep focal words cubstantive" → `generic_hyperedges.FOCAL_IS_SUBSTANTIVE = True`; classes now G
(genre) 2,220 hyperedges / 20.4 % of ties / 25.8 % raw usage / 14.2 % weighted, S 95,630 / 79.6 / 74.2 / 85.8 %.
Review list rebuilt in two tables (`plans/ticket107_generic_hyperedges_review.md`): G 213, S 59 (focal topic terms
marked); 23 genre rows flagged "borderline: action by the authors?" (evaluate, compare, assess, outperform, examine,
conduct, test, investigate, analyze, design, method, implement, validate, analysis, calculate, experiment, measure,
collect, compute, and auxiliary forms) for the owner's decision. Step 2 re-run with two classes (decided setting, K 13,
approach 1 / 2): S membership entropy 0.71 / 0.70 bits (G 2.92); mean cosine between communities 0.44 all, 0.24 S only;
held-out existence within-class AP / chance: G 0.311 / 0.203 (3,795 hidden ties), S 0.078 / 0.035 (4,892) / 0.080.

### RL-288 — 2026-11-19 — Owner's review of the genre list applied; same word under different atom types measured
Owner's review (commit 95b51e2): 91 rows of the genre table marked S — 81 single-atom rows (all 23 borderline rows among
them, plus achieve, develop, apply, improve, identify, propose, support, create, build, researcher, case, limitation,
question, information, author, evidence, framework, pattern, gap, …) and 10 two-atom rows. Applied in
`fit/generic_hyperedges.py`: the single-atom rows move the typed word out of the genre lists (`OWNER_S_ATOMS`); the
two-atom rows are exact-hyperedge overrides (`OWNER_S_HYPEREDGES`). Five of the two-atom rows are not implied by a
moved word (be select, be provide, can provide, be observe, future study): select/P, provide/P, observe/P and study/C
alone stay genre — to confirm with the owner. Classes now (visible ties, hold-out group 1): G 1,046 hyperedges (was
2,220) / 13.1 % of ties / 17.9 % of raw usage / 8.8 % of weighted values; S 96,804 / 86.9 / 82.1 / 91.2 %.
Step 2 re-run (`results/stage0/generic_role.{json,log}`; the draft-rule run kept as `generic_role_draft_rule.*`),
decided setting K 13, approach 1 (approach 2 alike): membership entropy G 3.02 bits, S 0.83; mean cosine between
communities' child-side usage vectors 0.44 all hyperedges, 0.31 S only; held-out existence within-class AP / chance:
G 0.339 / 0.212 (2,471 hidden ties, 28 %), S 0.118 / 0.066 (6,216). Across K 8 / 13 / 20 / 32 (pass 1): S 0.117 /
0.118 / 0.116 / 0.116 (approach 1), 0.118 / 0.118 / 0.116 / 0.108 (approach 2) — flat except approach 2 at K 32.
Conclusions of RL-285 hold with smaller magnitudes.
Atom type (owner's question: "same word in different role is treated as separate entities?"): yes — the build keeps the
atom type (P predicate, C concept, M modifier) in each atom's identity (design doc §1, 2026-10-13: help/P ≠ help/C), and
W compares typed atoms too, so nothing links use/P and use/C. `fit/typed_forms.py` (full build, no fits;
`results/stage0/typed_forms.{json,log}`): 935 of 96,883 bare word sets have more than one typed form (1,902 hyperedges,
1.9 % of used hyperedges) but they carry 12.2 % of ties and 16.2 % of raw usage, because they are frequent words. In
most the main form dominates (use/P 1,035 articles, use/C 23); real splits: process P 90 / C 84, result C 277 / P 123,
prompt C 166 / P 69, work C 114 / P 52, review P 44 / C 44, score P 53 / C 44, answer, experience, concern, detail,
output, measure, design. Merging the forms would add 2,297 article–hyperedge ties to the main form (of 175,086 ties,
1.3 %), and article pairs sharing at least one hyperedge would rise 1,279,004 → 1,283,859 (+0.4 %; substantive
hyperedges only +1.0 %, genre +0.15 %; of 2,280,180 pairs). Classification typed vs by bare word: 73 hyperedges differ
(0.2 % of ties; e.g. study/P, use/C, need/C, present/C are S typed, G by bare word); G share of ties 13.8 % vs 14.0 %
(full build). Effect on fits not measured (needs a rebuild and refits).

### RL-289 — 2026-11-19 — Genre list final (owner); atom types stay distinct (owner); steps 1–2 re-run
Owner: "move those words to S as well and I agree to keep words with different graphbrain-based roles as distinct
entitied" → provide/P, select/P, observe/P, study/C added to `OWNER_S_ATOMS`; atom type stays part of an atom's identity
(the build is unchanged; the typed genre rule is the one used; `typed_forms.py` stays as the record of the check).
Final classes (visible ties, hold-out group 1): G 953 hyperedges / 12.1 % of ties / 16.4 % of raw usage / 8.2 % of
weighted values; S 96,897 / 87.9 / 83.6 / 91.8 %. Final list: `plans/ticket107_generic_hyperedges_final.md` (of the
272 hyperedges used by ≥ 50 articles: G 114, S 158); the owner's marked review stays in
`plans/ticket107_generic_hyperedges_review.md`. Step 2 re-run, decided setting K 13, approach 1 (approach 2 alike):
membership entropy G 3.03 bits, S 0.84; mean cosine between communities 0.44 all, 0.33 S only; held-out existence
within-class AP / chance: G 0.330 / 0.201 (2,302 hidden ties, 26.5 %), S 0.129 / 0.074 (6,385). Substantive score
across K 8 / 13 / 20 / 32 (pass 1): 0.127 / 0.128 / 0.125 / 0.126 (approach 1), 0.129 / 0.128 / 0.128 / 0.118
(approach 2). Interpretations of RL-285 hold: genre spread evenly over communities, raises their similarity, and the held-out
score's variation across K comes from genre ties; on substantive ties alone the score is flat over K 8–32 (approach 2
lower at K 32).

### RL-290 — 2026-11-19 — With and without genre: two full studies (owner)
Owner (on R2 vs R3): "I think it is better to have with and without genre analysis to be separate full-fledge studies.
whatever is tried on one should be tried and tested on another." → neither R2 (robustness arm only) nor R3 (replace):
study A = the current build (genre hyperedges in), study B = a build without the 953 genre hyperedges of the final
list (RL-289); every run of one is run on the other. Open, to settle one by one: (1) whether the stage-0 runs already
done on study A (passes 1–2, start test 2, damping test, swap) are repeated on study B, or only some; (2) the build
rules of study B (parent hyperedges that lose genre children: merged or emptied parents; W; units and articles left
empty); (3) whether choices made in study A (K, λ_child, start) may differ in study B, and how the two are compared.

### RL-291 — 2026-11-19 — Study B repeats the KL runs of stage 0 (owner)
Owner: "I approve repeating the KL runs" (option (b) of RL-290 question 1): on study B (build without genre) the KL runs
done on study A are repeated — pass 1 KL with the K = 32 extension (≈ 600 fits), pass 2 KL with r = 1 (≈ 400), the
swap and its follow-ups (KL), the KL half of the diagonal-start test, the damping test (18) and start test 2 (130);
≈ 1,430 fits. The squared-error runs are not repeated (the loss choice is taken as shared). Then pass 3 in both studies.
Next: study B's build rules.

### RL-292 — 2026-11-19 — What removing genre hyperedges does to the rest of the build (study B, no fits)
`fit/genre_build_effects.py` (`results/stage0/genre_build_effects.{json,log}`), the builder's own record loading and
unit rules, then the 953 genre hyperedges removed as nested children and as cousins. Nothing vanishes: no parent
hyperedge is left without a child (every parent has a focal child, and focal hyperedges are substantive), no sentence
unit or article is dropped, every article keeps child×article ties. Child×article: 22,445 ties removed (12.8 %); per
article the share of its ties removed is median 14 % (p10 6 %, p90 27 %, max 60 %); the partial row normalisation
then raises the weights of its remaining ties. Parents (identity = the multiset of its children's identities): 16,330
of 35,983 lose a genre child; recomputing the identity merges 618 study-A parents into 174 study-B parents (35,983 →
35,539); most merges join 2–4 parents, the largest join parents that differed only by a genre predicate: 88 parents
"<genre verb> + llm" → one parent "llm", 39 → "chatgpt", 19 → "bert", 18 → "gpt_4". W (child×child): 7,559 of
156,291 ties (4.8 %) have a genre end; 220 substantive hyperedges have W ties only to genre hyperedges.

### RL-293 — 2026-11-19 — Study B build rules (owner) and build
Owner: "I approve your proposal" → study B = the same builder and rules with the genre hyperedges left out of its
input: parent identities recomputed from the surviving children (618 study-A parents merge into 174), W rebuilt on
study B's hyperedges (idf over them, top-5 reselected, τ 0.4), all weights recomputed by the existing formulas; social
matrices identical to study A. `chunk12v3.py --exclude-children genre_hyperedges_final.json` (list of the 953 genre
identities, `fullscale_pipeline/m1/genre_hyperedges_final.json`, RL-289); without the option the builder reproduces
study A's build exactly (all 13 matrices, both idf vectors, index and missing rows identical; checked by a rebuild).
Study B build: `/mnt/hum01-rds/Basov/p91688di/m1_chunk12v3/psych_trial_v3_nogenre/` (61 s): 2,136 articles, 96,897
child hyperedges, 35,539 parent hyperedges, 2 units dropped (as in A), W 149,761 ties (A 156,291); P1–P5 identical to
A. No hold-out drawn yet (next question). Hold-out inheritance measured: A's hidden child×article ties on substantive
hyperedges = 64,472, exactly study B's eligible ties; 21 row × group cells (1 in group 1) exceed B's row cap by one tie;
none ineligible. Parent×child: 107,949 of 148,763 A hidden ties map to B; 492 B ties come from merged parents with
conflicting A groups, 1,261 exceed B's row cap, 9 the column cap, 40 are ineligible under B.

### RL-294 — 2026-11-19 — Study B hold-out: fresh draw (owner); study-B pass 1 prepared
Owner (H1 vs H2): "I think more rigorous will be to have a fresh sampling" → study B's hold-out groups drawn on its
own build by the same procedure and seed (107): `psych_trial_v3_nogenre/holdout/` — child×article 64,472 eligible ties
all placed (6,399–6,494 per group; group 1 6,411), parent×child 108,377 (10,734–11,051), author×affiliation 4,741,
article×affiliation 4,071; 1,000,000 empty cells per group (article×affiliation 527,458). Comparisons of held-out
scores between studies A and B therefore include the variation between draws.
Study-B pass 1 prepared (not submitted): `plan.B_stage0_pass1` → `fit/slurm/jobs_B_stage0_pass1.jsonl`, 600 jobs,
identical to study A's 600 KL jobs of pass 1 + K = 32 extension except `stage: "B_stage0_pass1"` and `build` (checked);
submit with `bash fit/slurm/B_stage0_pass1.sh` (≈ 660 CPU-hours from study A's same fits). `aggregate.py` gained
`--build` (submit_aggregate.sh passes `$BUILD`) and refuses fits from another build than the one it reads (checked
both ways on a 30-epoch smoke fit of study B).

### RL-295 — 2026-11-19 — Comparison of studies A and B: C3 (owner)
Owner: "I approve C3" → each study chooses its own K and λ_child by the same rules (main result), and each is also
fitted at the other study's choice (comparison at fixed settings). Pass 3 is one protocol for both studies; its K grid
covers both studies' chosen K (study A runs first; B's K* is added as a top-up to A when B's pass 1 is read, and
vice versa). Owner submitted study-B pass 1 (job id not given).

### RL-296 — 2026-11-19 — Pass 3 K grid (owner)
Owner: "I approve your K grid proposal" → pass 3 K ∈ {5, 8, 13, 20} in both approaches (pass-1 KL candidates {5, 8, 13}
plus K = 20, which pass 1 removed only by the value guard at λ = 0 and which keeps K = 13 off the grid's end); K = 32
added only if pass 3's best K is 20 (decided grid-end rule); the other study's chosen K added as a top-up (C3, RL-295).

### RL-297 — 2026-11-19 — λ_child basis per K and under the decided start (no fits)
`fit/pass3_lambda_basis.py` (`results/stage0/pass3_lambda_basis.{json,log}`): the pass-2 quantity (λ_child = r × data
loss ÷ (R ÷ S) on the fitted λ = 0 solution, hold-out group 1, mean of 10 seeds), KL. Pass 1 (random social start):
approach 1 K 5 / 8 / 13 / 20 = 2,227 / 2,078 / 1,904 / 1,773; approach 2 = 2,048 / 1,909 / 1,766 / 1,644 (seed CV
0.3–0.8 %); K = 13 reproduces pass 2's basis exactly. Start S3 10 % (start test 2, K = 13): 1,898 / 1,766, i.e.
0.997 / 1.000 × the pass-1 value. The basis falls about 20 % from K 5 to K 20 (data loss falls, R ÷ S rises); the start
moves it by ≤ 0.3 %, so pass-1 fits give the per-K basis for pass 3 without new λ = 0 fits first.

### RL-298 — 2026-11-19 — Pass 3 λ_child values (owner)
Owner: "I think its better to fit option b with 3 values and occupy more cores/spend a bit more time now than
discovering that we got into an unlikely case where fitting all three whould have been the best option" → pass 3 fits
r ∈ {0, 0.3, 1} at every K, λ_child = r × the pass-1 basis of that K and approach (RL-297): 2 approaches × 4 K × 3 r ×
5 groups × 10 seeds = 1,200 fits per study (≈ 900 CPU-hours).

### RL-299 — 2026-11-19 — Pass 3 order of choice: J1 (owner)
Owner: "I approve J1 option" → in pass 3, the λ rule is applied at each K first (r*(K) among r ∈ {0, 0.3, 1}: existence
within one SE of the best r, value guard, largest remaining r if stability is not worse than at λ = 0); the K protocol
then compares the cells (K, r*(K)). All 12 cells per approach are reported beside the choice (existence, value,
stability, gate, vetoes), so a disagreement with choosing K at λ = 0 or at r = 1 is visible. Owner's question answered:
pass 3 fits a fixed grid (no search between grid values); the coarse-to-fine K refinement is stage 2's (decided
2026-11-03: every integer K inside the band(s) of the coarse curve at J*, large intervals first by geometric midpoints).

### RL-300 — 2026-11-19 — Mono-domain communities in pass 3: report only (owner)
Owner: "For this stage report only" → in stage 0 (pass 3) mono-domain communities (decided rule: P_k < 0.1 in one
domain and ≥ 0.5 in the other, in most seeds) are counted and reported at every (K, r) cell, no veto; whether they
become a veto from stage 2 on is open (to decide later).

### RL-301 — 2026-11-19 — Pass 3 built (study A), ready to submit
Owner: "I approve the sizing, please proceed with the plan" (5 groups × 10 seeds, 8,000-epoch ceiling). Built:
`plan.stage0_pass3(study)` → `fit/slurm/jobs_stage0_pass3.jsonl` (1,200 jobs: K 5 / 8 / 13 / 20 × r 0 / 0.3 / 1 ×
approaches 1, 2 × groups 1–5 × seeds 1–10; KL, S3 10 % start keys, contrast form, fraction 0.03, float32, warm-up 300;
λ_child = r × the pass-1 basis, e.g. K 13 r 0.3 = 571.1 / 529.7 as in pass 2); `lambda_from_r` jobs are grouped by r in
`aggregate.cell_key` (6 cells × 200 fits; no older job has the key, older cell keys unchanged). `fit/pass3_choice.py`
(J1: `pass2_lambda_rule.rule` per K over r, then `aggregate.choose_k` over (K, r*(K)) at fraction 0.2; grid-end flag;
the full (K, r) table). `fit/pass3_readings.py` (aligned; per cell: T1 and would-be V1, failing communities' tie-weight
share and genre share, mono-domain count and recurrence, off-diagonal share and floor cells, closure ratio,
co-membership on crossing ties, diagonal-rule shares and partners, mosaic vs blend (floor diagnostics), flattening,
study A's held-out existence split genre / substantive; 8 workers). `slurm/stage0_pass3.sh` (150 tasks × 8 fits, 12 h)
chains `slurm/submit_pass3_post.sh` (align → aggregate as fitted and aligned → measurements → choice →
`fit/results/stage0/pass3_{choice,readings}_A.{json,log}`). Smoke test (20 fits of 40 epochs, scratch, marked converged
for the code test only): alignment, both aggregations, choice and measurements ran in both approaches (no errors); the
S3 10 % start and λ_child reach the fits (spec). Study B's pass 3 uses the same code (`stage0_pass3("B")`) once B's
pass-1 basis (`pass3_lambda_basis.py --build` B) exists.

### RL-302 — 2026-11-19 — Pass 3 (study A) submitted (owner, CSF3)
Fit array job 24948267 (1,200 fits, 150 tasks × 8); post-processing job 24948268 (afterany on 24948267: alignment,
aggregation as fitted and aligned, measurements, J1 choice). Study-B pass 1 submitted earlier the same day (job id not given).

### RL-303 — 2026-11-20 — Study B pass 1 finished and read (no genre hyperedges)
600/600 fits finished, 0 errors, all converged within the ceilings (epochs median 681 at K 3 to 4,968 at K 32; K 32
≈ 3–4 h per fit); aggregation job 24944842 (`B_stage0_pass1/_aggregate.json`, copy in `fit/results/stage0/`).
Held-out existence (within-class AP, combined; mean over 5 groups ± SE) K 3 / 5 / 8 / 13 / 20 / 32: approach 1 0.0649 /
0.0726 / 0.0732 / 0.0733 / 0.0734 / 0.0726 (SE 0.0009–0.0016); approach 2 0.0659 / 0.0739 / 0.0742 / 0.0752 / 0.0747 /
0.0729. Value (partial Spearman): approach 1 0.077 / 0.071 / 0.061 / 0.046 / 0.027 / 0.017; approach 2 0.076 / 0.073 /
0.059 / 0.046 / 0.027 / 0.016. K protocol (rule b, fraction 0.2): approach 1 best 20, band {5, 8, 13, 20, 32}, 32
removed by value, candidates {5, 8, 13, 20}; approach 2 best 13, band {5, 8, 13, 20}, 20 removed by value, candidates
{5, 8, 13}. No gate, ghost, alignment or convergence failure anywhere. Study A (same jobs, RL-226/230): best 13 in both
approaches, band {5 … 32}, candidates {5, 8, 13}. Existence is lower in B (0.073–0.075 vs 0.093–0.095; genre ties were
the easier ones, RL-289; the hidden cells also differ by the fresh draw) and is flat over K 5–32 in both studies
(range 0.0008 / 0.0023 in B, 0.0018 / 0.0018 in A, against SEs 0.001–0.002); only K 3 is clearly lower. Value is the
same in A and B. Seed stability (chance-adjusted Track A, mean over groups ± SE): B below A at every K, most at small K
and with larger spread between groups — approach 1 K 5 0.328 ± 0.030 (A 0.414 ± 0.005), K 13 0.209 ± 0.007 (A 0.259),
K 20 0.179 (A 0.190); approach 2 K 5 0.393 ± 0.019 (A 0.418), K 13 0.218 ± 0.011 (A 0.266). Approach 1's best K moves to
20 by 0.0001 (13: 0.0733, 20: 0.0734, SE 0.0015/0.0009); because the value guard is measured against the best K, K 20
stays a candidate there. λ_child basis for B (`pass3_lambda_basis.py --build` B → `pass3_lambda_basis_B.json`):
approach 1 K 5 / 8 / 13 / 20 = 2,251 / 2,065 / 1,875 / 1,730; approach 2 2,066 / 1,893 / 1,728 / 1,598 (within 2 % of A).

### RL-304 — 2026-11-20 — Study B repeats at K 13 (owner)
Owner: "I approve option a, K 13 for both approaches" → study B's repeats of study A's KL runs (pass 2, start test 2,
swap and follow-ups, diagonal-start test, damping test) run at K 13 in both approaches, exactly as in A, so each is
paired with A's at the same setting; B's own K choice is made in its pass 3 (C3). B's pass 2 stays in the plan (owner
told it is mostly redundant with pass 3's r grid; not removed).

### RL-305 — 2026-11-20 — Lower seed stability in study B: per facet and per group (no fits)
From the pass-1 aggregates (per-facet Track B, raw; mean over hold-out groups), study A | B: approach 1 K 13 — article
0.462 | 0.414, author 0.366 | 0.306, child 0.544 | 0.466, journal 0.457 | 0.419, organisation 0.197 | 0.197, parent
0.481 | 0.445; approach 2 K 13 — article 0.459 | 0.406, child 0.543 | 0.454, journal 0.446 | 0.417, organisation
0.292 | 0.269, parent 0.479 | 0.426; at K 5 the same pattern, at K 20 smaller differences. So the drop is not confined
to the child facet (where it could be the genre rows themselves agreeing): articles, authors and parents are less
reproducible too; organisations unchanged. Per hold-out group (Track A adjusted), K 5: A 0.41–0.43 in every group;
B approach 1 0.27–0.43 (three groups ≈ 0.27–0.29), approach 2 0.34–0.45 — some groups of B are much less stable
(groups are not paired between studies: fresh draws). Owner asked how the "shared anchor" interpretation can be tested.

### RL-306 — 2026-11-20 — Lower seed stability in study B: tests 1–3 (no fits)
Owner: "Run tests 1–3". `fit/stability_genre_tests.py` (`results/stage0/stability_genre_tests.{json,log}`): pass-1 KL
λ = 0 fits, K 5 and 13, both approaches, 5 groups × 10 seeds, studies A and B; seed pairs matched as Track A/B.
**Test 1 (measurement):** leaving the genre hyperedges out of study A's child facet barely changes A's stability
(approach 1 K 5 Track A adjusted 0.414 → 0.414, Track B 0.473 → 0.470; child facet Track B raw 0.796 → 0.779; K 13
0.259 → 0.258); B stays lower (0.328 / 0.389). The A–B gap is not the genre rows agreeing with themselves.
**Test 2 (per article):** article agreement across seeds (1 − JS distance of matched memberships) A 0.68 → B 0.60
(approach 1 K 5), 0.51 → 0.46 (K 13); approach 2 0.67 → 0.63, 0.49 → 0.43. Predicting B's agreement from the article's
remaining ties with study A's curve (agreement by tie count) leaves B lower by 0.074 / 0.049 / 0.030 / 0.049: B's
articles are less stable than A's articles with the same number of ties. The residual does not grow with the share of
the article's ties that were genre (slopes −0.05 / +0.05 / −0.08 / +0.02, mixed sign). (A direct regression of the drop
on genre loss at fixed remaining ties is negative, −0.13 to −0.26 ± 0.04, but this is expected under "less data" too:
at equal remaining ties, more genre loss means more ties in A.) → not explained by each article's own tie loss, and not
concentrated where genre was lost: a model-wide loss of determinacy.
**Test 3 (solution modes):** in every group of both studies the two-cluster split is 1–2 outlying seeds against the
rest (sizes 1/9, 2/8), not two modes; in B's unstable groups (approach 1 K 5, groups 2, 4, 5: Track A adjusted 0.27–0.29)
the 8–9 main seeds agree less among themselves (0.55 vs A 0.62) and the outliers sit further away (0.48–0.49 vs A
0.59–0.60); training losses of the clusters differ by ≤ 1.2 loss SD. → a flatter set of solutions, not several clean ones.
Open: whether the model-wide effect comes from genre's evenly spread mass (anchor) or from fewer ties in total; only the
fit-based controls (random thinning B′, shuffled genre A′) separate them.

### RL-307 — 2026-11-20 — Pass 3 (study A) finished and read; grid-end extension K = 3 prepared
Jobs 24948267 / 24948268: 1,200/1,200 fits converged, 0 errors; post-processing wrote `pass3_{choice,readings}_A`.
**J1 (RL-299):** r*(K): approach 1 K 5 / 8 / 13 / 20 = 0.3 / 0.3 / 1 / 1; approach 2 = 0.3 / 1 / 1 / 1 (at K 5 r = 1
falls out of the existence band, 0.0878 / 0.0913 vs best 0.0973 / 0.0987; elsewhere the value guard leaves the largest r).
K protocol over (K, r*): existence at r* approach 1 0.0973 / 0.0969 / 0.0967 / 0.0949 (SE 0.0015–0.0035), approach 2
0.0987 / 0.0962 / 0.0968 / 0.0950; best K 5 in both; band approach 1 {5, 8, 13, 20}, approach 2 {5, 8, 13}; value
(0.104 at K 5, SE 0.0018 / 0.0023) removes every larger K (approach 1 0.099 / 0.092 / 0.085; approach 2 0.098 / 0.085)
→ **candidate K = 5, r = 0.3, both approaches.** Existence is flat over K (range 0.0024 / 0.0037 against SEs 0.0015–
0.0035); K 5 is best by 0.0004–0.0006 over K 13 at r = 1; the value guard, measured against the best-existence K and
falling with K in every pass, then decides. No gate, ghost, alignment or convergence failure. Seed stability
(chance-adjusted Track A) at r*: approach 1 0.626 / 0.513 / 0.409 / 0.316, approach 2 0.662 / 0.553 / 0.427 / 0.335
(pass 1, random social start, λ = 0: 0.41 / 0.35 / 0.26 / 0.19). **Grid end:** K = 5 is the lowest grid value → by the
stage-0 decision (2026-11-19, "extended if the new K* falls at the grid's end") K = 3 is to be fitted; `pass3_choice.py`
flagged only the top end (corrected: both ends, judged on the chosen K) → `plan.stage0_pass3_K3`,
`slurm/stage0_pass3_K3.sh` (300 fits; λ_child basis at K 3: A 2,501 / 2,299, B 2,347 / 2,145; regenerated pass-3 jobs
identical to the submitted ones).
**Measurements** (`pass3_readings_A`): T1 fails only at K 20 — approach 1 3–4 / 50 fits, approach 2 10 / 26 / 18 of 50 at
r 0 / 0.3 / 1, would-be V1 at r 0.3 and 1 (approach 2); failing communities carry 3–4 % of child×article tie weight and
33–37 % genre in their child-side weight (catch-all, as RL-281–283). Off-diagonal share of child×article 0 up to K 13,
0.006–0.024 at K 20. Mono-domain: none (one non-recurring instance, approach 2 K 20 r 1). Article×article closure ratio
(approach 2) rises with r: K 5 0.45 / 0.92 / 1.04, K 13 0.43 / 0.67 / 0.90. Flattening of W-tied child hyperedges: R ÷ S
0.70 / 0.04–0.07 / 0.01–0.03 (r 0 / 0.3 / 1); mean largest membership of tied hyperedges 0.88–0.91 / 0.59–0.67 /
0.45–0.48, untied 0.92–0.96 throughout; own spread of hyperedges with ≥ 2 articles rises with r (K 5: 0.99 / 1.56 /
2.12 bits). Study A's held-out existence on substantive hidden ties 0.126–0.139 (chance 0.072), highest at K 5 r 0.3
(0.139 both approaches); genre ties 0.33–0.36 (chance 0.215).

### RL-308 — 2026-11-20 — Pass 3 K = 3 extension submitted (owner); paired measurement of the K choice
Owner submitted `stage0_pass3_K3.sh` (job id not given). Paired by hold-out group (K 5 at r* minus each other K at its
r*, mean ± SE over the 5 groups), from `pass3_readings_A`: existence approach 1 +0.0004 ± 0.0021 (K 8), +0.0005 ±
0.0025 (K 13), +0.0024 ± 0.0026 (K 20); approach 2 +0.0025 ± 0.0013, +0.0020 ± 0.0022, +0.0038 ± 0.0031 — within noise;
value approach 1 +0.0053 ± 0.0013, +0.0122 ± 0.0024, +0.0186 ± 0.0029; approach 2 +0.0061 ± 0.0019, +0.0188 ± 0.0022,
+0.0261 ± 0.0030 — K 5 better by 3–9 SE; substantive-only existence (study A) approach 1 +0.0015 ± 0.0022, +0.0058 ±
0.0032, +0.0079 ± 0.0043; approach 2 +0.0044 ± 0.0026, +0.0074 ± 0.0037, +0.0082 ± 0.0040 — K 5 ahead by about 1–2 SE.
So the K choice is made by held-out value, which clearly favours small K; existence does not separate K.

### RL-309 — 2026-11-20 — K protocol: option (b) (owner); pass 3 (study A) re-read
Owner: "I approve option b" → when choosing K, held-out existence defines the band; held-out value is reported but
removes no K (rule b's value guard, 2026-11-13, no longer removes K); every band K passing the gate, ghost, alignment
and convergence checks (and V1 where it acts) is a candidate; inspection and the text check choose among them, as the
original protocol (2026-11-03/09: "choice within the band after the stability gate by inspection and the text check,
reasons recorded"). The λ rule over r at each K (pass 2 rule, J1 step 1) is unchanged. Code: `aggregate.choose_k(...,
value_guard=False)` (default unchanged for earlier measurements; reports what rule b would remove), `pass3_choice.py` uses
it, keeps rule b beside it, `--v1 reported|acting` (stage 0: reported), grid-end flags on the candidate set.
Pass 3 study A under (b) (`pass3_choice_A.{json,log}` rewritten): approach 1 band and candidates {5, 8, 13, 20} (r* 0.3 /
0.3 / 1 / 1); approach 2 band and candidates {5, 8, 13} (r* 0.3 / 1 / 1; K 20 outside the band, and V1 would veto it).
V1 acting or reported makes no difference here. Grid ends: K 3 extension already running (lowest coarse K). K = 32:
not added in pass 3 — RL-296 adds it only if the best K is 20 (best by existence is 5), and stage 2 fits K = 32
unconditionally (decided 2026-11-03). Related decided case for stage 2 (2026-11-03/09): "band too wide to decide → add
the 5 unused hold-out groups (SE ≈ √2 smaller)".

### RL-310 — 2026-11-20 — Option (b) applies to stage 2 too (owner); study B's repeats to prepare
Owner: "Yes, it applies to stage 2 too; prepare study B's repeats" → option (b) is the K protocol rule from pass 3 on,
stage 2 included (RL-309).

### RL-311 — 2026-11-20 — Study B repeats prepared (not submitted)
`plan.B_repeats` → `fit/slurm/jobs_B_repeats.jsonl`: 688 jobs = every KL job of study A's pass 2 (+ r = 1), bare swap
and follow-ups, diagonal-start test, damping test and start test 2, at K 13 as in A (follow-up (ii) at K 20 as in A);
checked identical to A's KL jobs except stage "B_<stage>", build and λ_child (= r × B's basis at K 13: approach 1 56.2 /
187.5 / 562.4 / 1,874.6, approach 2 51.8 / 172.8 / 518.5 / 1,728.2). Stages: B_stage0_pass2 400, B_start_test2 130,
B_swap_bare 120, B_start_test 20, B_damping_test 18. `slurm/B_repeats.sh` (86 tasks × 8 fits, 12 h; ≈ 600 CPU-hours)
chains `slurm/submit_B_repeats_post.sh` (alignment of all study-B stages incl. pass 1; aggregation of B's pass 2 as
fitted and aligned). Smoke test: one job of every type (15, 30 epochs, scratch, approach 2 / both) ran without error.
The stage-0 analysis scripts (pass2_lambda_rule, swap_analysis, start_test_analysis, start_test2_analysis,
damping_test_analysis) still read study A's stages and build; a study option is to be added before B's results are read.

### RL-312 — 2026-11-20 — Study B repeats submitted (owner); study switch for the analysis scripts
Owner submitted `B_repeats.sh` (job id not given). `fit/data.py`: `M1_STUDY=B` makes study B's build the default
(`BUILD_A` / `BUILD_B`) and maps stage names (`data.stage("swap_bare")` → "B_swap_bare"); fit jobs carry their build and
are unaffected. Used in start_test_analysis (hence closure_check, blurring_check, start_test2_analysis references),
swap_analysis, swap_followup_analysis, damping_test_analysis, start_test2_analysis (default stage); loops over both
losses skip a loss with no fits (study B is KL only), pass2_lambda_rule likewise. Checked: without M1_STUDY the
defaults are study A's and pass2_lambda_rule on A's aggregates gives the recorded choices (squared error r 0.03, KL r 1).

### RL-313 — 2026-11-20 — Pass 3 (study A) with the K = 3 extension: read under option (b)
K = 3 jobs finished (post-processing 25000862 over all 1,500 pass-3 fits; 1,500 converged, 0 errors). K 3: r* = 0.3 in
both approaches (r = 1 drops existence: 0.0850 / 0.0865). Existence at r* (approach 1 / 2): K 3 0.0923 / 0.0936, below
the band's cut-off (0.0938 / 0.0956); paired by hold-out group, K 5 − K 3 = +0.0049 ± 0.0019 / +0.0052 ± 0.0016 (K 5
higher in 4 of 5 groups); substantive-only existence +0.0062 ± 0.0032 / +0.0082 ± 0.0023; value K 3 higher by
0.018 ± 0.002 / 0.019 ± 0.001. → K 3 is outside the band in both approaches; the band's lower edge lies between 3 and 5.
**Study A's stage-0 verdict (option b, V1 reported):** candidates approach 1 K {5, 8, 13, 20} (r* 0.3 / 0.3 / 1 / 1),
approach 2 K {5, 8, 13} (r* 0.3 / 1 / 1; K 20 outside the band, would-be V1 too). Rule b would have kept K 5 only.
No gate, ghost, alignment or convergence failure; T1 holds at K 3 (0 / 50); stability falls with K (Track A adjusted at
r*: approach 1 0.760 / 0.626 / 0.513 / 0.409 / 0.316 for K 3 / 5 / 8 / 13 / 20). K = 32 not added (RL-296: only if the
best K is 20; stage 2 fits it unconditionally). Approach 1's candidates reach K 20 (top of the grid): the upper edge of
its band is not located in stage 0.

### RL-314 — 2026-11-20 — Study B repeats read (K 13; same scripts as A with M1_STUDY=B)
Results in `fit/results/stage0/B/`. All 688 fits converged.
**Pass 2 (λ rule):** r = 1 chosen in both approaches, as in A (highest grid value). Existence flat over r (approach 1
0.0733 / 0.0741 / 0.0731 / 0.0734 / 0.0737 for r 0 / 0.03 / 0.1 / 0.3 / 1, SE 0.0015–0.0017); value rises with r (0.046
→ 0.107; A 0.044 → 0.091); stability rises with r (Track A 0.209 → 0.231). (In B the best-existence r is 0.03, so the
value guard removes only λ = 0; in A it was r = 1.)
**Diagonal-start test:** KL fits better with the diagonal social start (paired data loss −8.1 ± 0.7 / −5.4 ± 0.4;
A −6.0 ± 0.6 / −4.9 ± 0.3), fewer detached entities (−3.4 / −2.7), child×article requirement met; held-out existence
and value not different beyond 2 SE in B (A: both slightly higher). Same verdict as A ("KL better with the diagonal
start").
**Start test 2:** by the start rule used for A (lowest paired training loss; within 2 SE closure ratios nearest 1 and
higher stability): approach 1 S3 5 % and S3 10 % tied on loss (+0.14 ± 0.15), S3 10 % closer closure (|ratio − 1| 0.108
vs 0.109) and more stable (0.302 vs 0.294); approach 2 S3 10 % lowest loss, S3 5 % tied (+0.13 ± 0.14), S3 10 % closer
and more stable (0.300 vs 0.292) → **S3 at 10 %, as in A.** S1 (article×article random) again worse (+2.4 ± 0.3).
Article×article closure 0.40–0.43 under S2/S3 (A 0.41).
**Damping test:** (a) implementations A vs B equivalent in practice (ratio to seed spread ≤ 0.022; A ≤ 0.006); (b)
start scale: approach 2 drift (0.37; A 0.42); approach 1 labelled "not equivalent" (2.05) only on the total-loss
measurement, whose 3-seed spread in B is unusually small (2.3e-4 vs A 1.8e-3); the reconstruction measurements are 0.10–0.32 (A
0.08–0.31) and membership overlap under the start change 0.89–0.98 (between seeds 0.24–0.32). No consequence: the decided
arm runs from the ordinary start, as its reference.
**Swap (aligned):** bare swap "no change" in both approaches (as A). Follow-ups: no change except approach 2 at K 20
(p = 1, banded): weaker-domain presence −0.095 (margin 0.071) and lower/higher presence ratio −0.075 (margin 0.060) →
"heterogeneity follows the data"; A's same comparison moved the same way below its margins (−0.050 / 0.096, −0.040 /
0.048).
**For study B's pass 3:** every repeat reproduces A's stage-0 choices (KL, diagonal social start, S3 10 %, r up to 1);
B's pass 3 can run the same protocol: K 3 / 5 / 8 / 13 / 20 (K 3 included from the start, as A's extension), r 0 / 0.3 /
1 with B's basis, S3 10 %, 5 groups × 10 seeds (1,500 fits).

### RL-315 — 2026-11-20 — Study B pass 3 prepared (not submitted)
Owner: "Yes, prepare study B's pass 3". `plan.stage0_pass3("B", Ks=(3, 5, 8, 13, 20))` → `fit/slurm/jobs_B_stage0_pass3.jsonl`:
1,500 jobs, checked identical to study A's 1,500 pass-3 jobs (pass 3 + K 3 extension) except stage
"B_stage0_pass3", build and λ_child (B's basis; r = 1: approach 1 K 3 / 5 / 8 / 13 / 20 = 2,347 / 2,251 / 2,065 / 1,875 /
1,730, approach 2 2,145 / 2,066 / 1,893 / 1,728 / 1,598). Start S3 10 % (B's start test 2 gives the same choice, RL-314).
`slurm/B_stage0_pass3.sh` (188 tasks × 8 fits, 12 h; ≈ 900–950 CPU-hours) chains `submit_pass3_post.sh` with STUDY=B and
B's build (→ `pass3_{choice,readings}_B`). Smoke test (16 fits of 40 epochs, scratch, marked converged for the code
test): fits, alignment, aggregation with B's build, measurements (study B: no genre split) and the J1 / option (b) choice ran
without errors.

### RL-316 — 2026-11-20 — Study B pass 3 submitted (owner, CSF3)
Fit array job 25048179 (1,500 fits, 188 tasks × 8); post-processing job 25048180 (afterany on 25048179: alignment,
aggregation with B's build, measurements, J1 choice under option (b) → `pass3_{choice,readings}_B`).

### RL-317 — 2026-11-21 — Pass 3 (study B) finished and read
Jobs 25048179 / 25048180: 1,500/1,500 fits converged, 0 errors; `pass3_{choice,readings}_B`. **r*(K)** (J1 step 1):
approach 1 K 3 / 5 / 8 / 13 / 20 = 0.3 / 0.3 / 0.3 / 1 / 0; approach 2 = 0.3 / 0.3 / 1 / 1 / 0. At K 20 the term lowers
existence (paired r 0 − r 1: +0.0021 ± 0.0009 / +0.0029 ± 0.0008), so λ = 0 is chosen there (A: r 1 at K 20).
**K protocol, option (b):** existence at r*: approach 1 0.0702 / 0.0740 / 0.0745 / 0.0729 / 0.0746 (best K 20, cut-off
0.0735) → band and candidates {5, 8, 20}; approach 2 0.0712 / 0.0758 / 0.0741 / 0.0741 / 0.0754 (best K 5, cut-off
0.0749) → {5, 20}. Bands are not contiguous: K 13 (and K 8 in approach 2) fall just below the cut-off at r* = 1, while
K 13 at r = 0 would be inside (paired r 0 − r 1 at K 13: +0.0008 ± 0.0005 / +0.0015 ± 0.0008). Paired, K 20 (r 0) − K 5
(r 0.3): +0.0006 ± 0.0006 / −0.0004 ± 0.0009 (a tie); K 5 − K 3: +0.0038 ± 0.0012 / +0.0046 ± 0.0015 (K 3 out). Value at
the candidates: K 5 0.105 / 0.101, K 20 (r 0) 0.033 / 0.034 (paired K 5 − K 20 +0.071 ± 0.004 / +0.067 ± 0.002). Rule b
would keep approach 1 {5, 8, 20} (best K 20, so the value guard removes nothing), approach 2 {5}.
No gate, ghost, alignment or convergence failure. **T1 holds in every cell (0 failing fits at every K, K 20
included; A: K 20 failed through the genre catch-all community).** Mono-domain: none recurring. Off-diagonal share of
child×article ≤ 0.0004. Stability below A at every K (Track A adjusted at r*: approach 1 0.614 / 0.506 / 0.439 / 0.333 /
0.251; A 0.760 / 0.626 / 0.513 / 0.409 / 0.316). Article×article closure (approach 2) as in A (K 5: 0.50 / 0.94 / 1.10
for r 0 / 0.3 / 1). Flattening at r 1 as in A (R ÷ S 0.002–0.03).
**Grid end:** approach 1's best K by existence is 20, the grid's top → RL-296's condition ("K = 32 only if pass 3's best
K is 20") is met for study B, approach 1 → to the owner. C3: candidate K of each study lie on the other's grid (no
top-up from candidates).

### RL-318 — 2026-11-21 — No K = 32 in stage 0 (owner)
Owner: "I agree with recomendation 3" → K = 32 is not fitted in stage 0, although study B's approach-1 best K by
existence is 20 (RL-296's condition; the trigger is a tie, K 20 − K 5 = +0.0006 ± 0.0006); stage 2 fits K = 32
unconditionally in both studies (decided 2026-11-03). Stage 0 hands on the candidate sets (RL-313, RL-317).

### RL-319 — 2026-11-21 — Band at the best r (B2, owner); stage-0 candidates re-read
Owner: "I approve B2" → in the K protocol a K's place in the band is judged on its best existence over r (any r that
gives existence within one SE of the best K's); the K is then carried forward at r*(K) from the λ rule, and the gate and
vetoes are read on the carried cell (K, r*(K)) — an implementation choice, stated here (all checks pass in every cell of
both studies, so it changes nothing now). Applies to stage 2 as option (b) does. Code: `pass3_choice.py --band-at
best_over_r` (default; `r_star` = the earlier J1 measurement). Re-read (`pass3_choice_{A,B}`): **study A** approach 1
{5, 8, 13, 20}, approach 2 {5, 8, 13} (unchanged); **study B** approach 1 {5, 8, 13, 20} (K 13 admitted at r 0, carried
at r* 1), approach 2 {5, 8, 13, 20} (K 8, 13 admitted at r 0.3 / 0, carried at r* 1). Bands contiguous in all four.

### RL-320 — 2026-11-21 — What the combined existence score is made of (study A pass 3; saved measures only)
Combined existence = relation-weighted mean of within-class AP over the relations with hidden cells (child×article
0.375, child×parent 0.375, the approach's affiliation relation 0.25): e.g. approach 1 K 5 r 0.3: 0.375 × 0.181 + 0.375 ×
0.076 + 0.25 × 0.0037 = 0.097. Per relation (mean over the cell's 50 fits), within-class AP / chance / degree-only
baseline (rank by the product of the two entities' visible tie counts, within the same classes): child×article 0.181 /
0.110 / 0.156 (K 13 r 1: 0.175); child×parent 0.076 / 0.020 / 0.046 (0.077); author×affiliation 0.0037 / 0.0013 /
0.0036 at K 5, 0.0096 at K 13; article×affiliation (approach 2) 0.013 / 0.0056 / 0.0105 (0.016). Combined chance ≈ 0.049
(approach 1). Prevalence of hidden ties among hidden cells: child×article 0.0004, child×parent 0.00004, author×affiliation
0.0002, article×affiliation 0.0008. AUC 0.95–0.96 on the semantic relations, but the degree-only rule reaches 0.966 on
child×article (above the model's 0.961), which is why the decided score is within-class AP.

### RL-321 — 2026-11-21 — Study A pass 3: the measurements not yet reported (from pass3_readings_A / aggregates)
At r*(K), both approaches. **Off-diagonal share** of reconstructed tie weight: 0 (≤ 0.0002) in every relation at every
K, floor share of off-diagonal core cells 0.97–1.00; exception child×article at K 20 (0.006 / 0.016). **Diagonal rule /
effective partners:** 1.00 everywhere (child×article 1.03 / 1.08 at K 20). **Closure ratio** (reconstructed ÷ observed
tie weight crossing main communities): child×article 0.91–1.02, parent×child 1.04–1.20, author×article 1.03–1.14,
article×affiliation 1.07–1.11, article×journal 0.91–0.98 (K 20: 0.78 / 0.85), author×affiliation 1.13–1.40 (rising with
K: K 5 1.20, K 13 1.33, K 20 1.40). **Co-membership on crossing ties** (Σ_k p_k q_k, tie-weighted) vs within-community
ties vs random pairs: above chance at K ≥ 5 (e.g. child×article K 5 0.233 / 0.714 / 0.194; K 13 0.133 / 0.616 /
0.068), **below chance at K 3** (child×article 0.293 vs 0.346, article×journal 0.295 vs 0.351, parent×child 0.317 vs
0.346). **Mosaic vs blend** (child hyperedges with ≥ 2 articles): share below 0.8 × between-article spread 0.08–0.13
(ω = 0), 0.13–0.25 (ω = 1); mean shortfall 0.02–0.04 bits; articles nearly pure (membership entropy 0.17–0.52 bits),
hyperedges' own spread 1.25–3.13 bits, rising with K and r (K 13 r 1: 2.85 of log2 13 = 3.70) — nearly pure articles
bridged by spread ideas; the spread is largely the word-similarity term's (r 0 at K 13: 1.42 bits). **Lowest-loss seed
per group** (decided: reported, flagged if the band differs): approach 1 band {5, 13, 20} (main {5, 8, 13, 20}),
approach 2 {5, 8} (main {5, 8, 13}) → flagged; single seeds are noisier (SE 0.002–0.004). **Stability between hold-out
groups** (lowest-loss seed of each group, chance-adjusted Track A): below within-group stability by 0.07–0.15 (K 5 0.539 /
0.575 vs 0.626 / 0.662; K 13 0.316 / 0.330 vs 0.409 / 0.427).

### RL-322 — 2026-11-21 — Author×affiliation closure above 1: where the extra crossing weight comes from (no fits)
Owner: "Start with the author×affiliation closure check". `fit/closure_affiliation_check.py` (study A pass 3, approach
1, K 5 r 0.3 / K 13 r 1 / K 20 r 1, 50 fits each, aligned; medians over fits; `results/stage0/closure_affiliation_check`).
Sanity: all persons 1.198 / 1.333 / 1.402, as RL-321. **By the person's number of organisations** (7,373 / 1,519 / 578
persons with 1 / 2 / 3+; 71 / 19 / 10 % of tie weight): closure ratio 1.32 / 1.03 / 0.99 (K 5), 1.44 / 1.24 / 1.04
(K 13), 1.55 / 1.30 / 1.06 (K 20) — the excess is in persons with ONE organisation, not in multi-affiliated persons
(hypothesis rejected). **Where it sits:** 0.3–2 % of the reconstructed crossing weight lies on observed ties; the rest on
empty cells (person × organisation pairs with no tie). **Organisation side**, by size (persons tied; thirds): small 6.0
/ 7.6 / 14.3, medium 2.2 / 2.3 / 2.8, large 1.0 / 1.1 / 1.1 — the data put a small organisation's few persons in its own
main community (crossing 2–4 %), the reconstruction sends 25–34 % of its weight across. Person membership spread 0.39–0.47
bits (single-affiliation), 0.53–0.75 (3+); organisations 0.07–0.34. Mechanism (measurement): persons' secondary memberships
(from their articles and co-authors) spread reconstructed affiliation weight onto organisations of those other
communities where no tie exists; the effect grows with K. Consistent with author×affiliation held-out existence no
better than the degree-only rule at K 5 (RL-320).

### RL-323 — 2026-11-21 — Affiliation closure: proposals 1–3 agreed (owner)
Owner: "I agree with your proposals 1-3" → (1) the closure ratio split by persons' number of organisations and by
organisation size becomes a standing measurement (`fit/closure_affiliation_check.py`); (2) it is read again in stage 1's
social log-damping arm; (3) interpretation: a community's organisation profile is partly implied by its persons'
secondary memberships, not only by observed affiliations. Owner raised, not insisting: a larger loss weight for the
affiliation relations (author×affiliation, article×affiliation). Owner asked whether approach 1 and approach 2 differ
→ the same check run for approach 2 (article×affiliation).

### RL-324 — 2026-11-21 — Affiliation closure in approach 2 (article×affiliation)
`closure_affiliation_check.py --approach 2` (`results/stage0/closure_affiliation_check_a2`; rows = articles). Overall
closure 1.073 / 1.072 / 1.080 at K 5 / 13 / 20 (approach 1: 1.20 / 1.33 / 1.40) — smaller and flat in K. Same pattern
inside: articles with 1 / 2 / 3+ organisations (644 / 540 / 919 articles; 22 / 23 / 55 % of tie weight): 1.39 / 1.16 /
0.96 (K 5), 1.25 / 1.12 / 1.00 (K 13), 1.30 / 1.11 / 0.99 (K 20); organisations by size (1 / 2 / 3+ articles): 2.3 / 1.2 /
1.0 (K 5), 2.4 / 1.2 / 1.0 (K 13), 3.4 / 1.3 / 1.0 (K 20). Extra crossing weight again almost all on cells without ties
(0.3–2.3 % on ties). The difference between approaches comes mainly from the mix: in approach 2 most tie weight is on
articles with 3+ organisations (reproduced ≈ 1), in approach 1 on single-affiliation persons (71 %); articles' memberships
are also less spread (0.30–0.51 bits) than they are mixed in their organisations.

### RL-325 — 2026-11-21 — Mosaic vs blend under the word-similarity term (no fits)
`fit/mosaic_term_check.py` (study A pass 3, K 5 and 13, r 0 / 0.3 / 1, both approaches, hold-out group 1, 10 seeds;
`results/stage0/mosaic_term_check`). Shared child hyperedges (≥ 2 articles): 8,054 W-tied, 345 untied. Excess spread =
own spread − the most mixed of its contexts (its articles' memberships, its parents'; measures.excess_spread, ρ 1).
W-tied, median excess (share > 0; share > 0.5 bit): r 0: −0.10 to −0.26 (0.14–0.22; 0.01–0.02); r 0.3: −0.04 to +0.04
(0.46–0.52; 0.19–0.32); r 1: +0.44 to +0.71 (0.71–0.84; 0.46–0.57). Own spread (bits): K 13 r 0 / 0.3 / 1 = 1.43 / 2.17 /
2.88 (approach 1). Untied (no term acting): −0.06 to −0.55 at every r (≤ 0.29 > 0). Held-out existence of hidden
child×article ties of W-tied hyperedges (within-class AP; chance 0.111): r 0 0.171–0.175, r 0.3 0.169–0.177, r 1
0.166–0.171 — no gain from spreading, a small loss at r 1. → At λ = 0 ideas are less mixed than their contexts (mosaic,
as RL-239); r 0.3 brings the typical W-tied idea to the mix of its most mixed context; r 1 makes most W-tied ideas more
mixed than any context they are observed in (by > 0.5 bit for about half), without better prediction of where they occur.

### RL-326 — 2026-11-21 — Contexts of an idea's spread, hyperedges with a non-zero similarity in W included (owner's questions on "excess spread")
Owner questioned the name and the interpretation (a high-valence idea such as "logit" is used across disciplines), asked
which entities' mixture is used and under which r it was measured. `fit/mosaic_w_context.py` (study A pass 3, approach
1, K 13, group 1, seeds 1–10; medians over the 8,054 W-tied ideas with ≥ 2 articles, then over fits), r 0 / 0.3 / 1:
own spread 1.43 / 2.17 / 2.88 bits; mix of its articles 1.48 / 1.56 / 1.66; most mixed of articles' and parents' mixes
1.56 / 1.81 / 1.87; mix of its hyperedges with a non-zero similarity in W (W-weighted average of their memberships) 2.63 / 2.69 / 3.07; own spread
minus the most mixed of all three contexts −1.03 / −0.54 / −0.19 (share above 0: 0.03 / 0.02 / 0.03). A single article's
spread (median) 0.00 / 0.03 / 0.19. → Excess spread (RL-325) exists only relative to an idea's usage (articles,
parents); relative to its hyperedges with a non-zero similarity in W it never exceeds. Memberships at each r are those of that r's fits.

### RL-327 — 2026-11-21 — Owner on words as context; idea spread against the mean / median of its contexts
Owner (recorded as stated): "the choice of words can convey meanins or local practices/conventions. Therefore, words are
informative for understanding how ideas are being locally interpreted." and "given the ok numbers of own spread compared to
its semantic neighbours ... I would focuse on false positive and false negative existence - not the spread of words per se
as long as own - mist mixed of its hyperedges with a non-zero similarity in W is ok"; asked why the most mixed context, not the mean / median.
`fit/mosaic_w_context.py` extended (same fits as RL-326): parents' mix 1.39 / 1.63 / 1.62 bits (r 0 / 0.3 / 1); own spread
minus the mean of the three contexts (articles, parents, hyperedges with a non-zero similarity in W) −0.34 / +0.05 / +0.57 (share above 0: 0.19 / 0.54 /
0.80); minus their median −0.11 / +0.08 / +0.71 (0.26 / 0.56 / 0.76).

### RL-328 — 2026-11-21 — Spread guard: G0 (owner); r tie-break raised by the owner; stability across r
Owner: "I choose G0" → no spread guard in λ calibration; excess spread (and the W-context measurement) stays reported;
r is judged by held-out prediction and the decided guards. Owner raised (to settle): "Instead of taking the highest by
defauls if several values are in the same band, I would consider taking the one with better other characteristics like
stability, etc". Measured on study A pass 3 (aggregates; paired by hold-out group, mean ± SE over 5 groups), in the five
cells whose existence band holds several r: chance-adjusted Track A is higher at r 1 than at the other band values in
every one (e.g. approach 1 K 13: r 0.3 − r 1 = −0.022 ± 0.001; approach 2 K 13: r 0 − r 1 = −0.049 ± 0.004); the mean of
the per-facet Track B over facets other than child hyperedges likewise (−0.009 to −0.079, SE ≤ 0.003); the social facets
alone (authors, organisations, journals) do not change with r (differences ≤ 0.01; journals slightly lower at r 1).

### RL-329 — 2026-11-21 — λ rule R2 (owner); pass-3 choices re-read
Owner: "I approve R2 with value reported only" → λ rule at each K: (1) band = r values with existence within one SE of the
best r's; held-out value reported, removes nothing; (2) the stability guard as before; (3) among band r passing it, the
most stable on facets other than child hyperedges (mean of per-facet Track B over the other facets, per hold-out group)
is chosen if its paired difference to the largest passing r exceeds 2 SE; otherwise the largest r. Code
`pass2_lambda_rule.rule_r2`; `pass3_choice.py --lambda-rule R2` (default; `rule_b` = earlier rule). Applies to λ
calibration and later stages. Re-read of pass 3: r*(K) unchanged in both studies (A: approach 1 0.3 / 0.3 / 0.3 / 1 / 1,
approach 2 0.3 / 0.3 / 1 / 1 / 1; B: 0.3 / 0.3 / 0.3 / 1 / 0 and 0.3 / 0.3 / 1 / 1 / 0 for K 3 / 5 / 8 / 13 / 20): in every
band with several r the most stable on the other facets is already the largest r; candidates unchanged.

### RL-330 — 2026-11-21 — λ calibration, study A, point 1: K values and r grid (owner)
Owner: "I approve point 1" → λ calibration at all coarse K 3 / 5 / 8 / 13 / 20 (stage 1 needs λ at each), both
approaches; pass-3 fits reused as the grid points r 0 / 0.3 / 1 (same settings: KL, S3 10 %, 5 groups × 10 seeds); new r:
0.45 / 0.6 / 0.8 where pass 3 chose 0.3 (K 3, 5 both approaches; K 8 approach 1), 1.5 / 2 / 3 where it chose 1 (K 8
approach 2, K 13, K 20), extended (4.5, 6, …) if 3 is chosen (highest-grid-value rule); λ rule R2. 1,500 new fits
(≈ 1,100–1,300 CPU-hours). Correction recorded: the text check on W-tied hyperedges is optional (decided 2026-11-06), not
a decided guard as said earlier the same day.

### RL-331 — 2026-11-21 — λ calibration point 2: W-c (owner)
Owner: "I approve W-c" → first the proposed swap measure ("which people group with which ideas", proposed 2026-11-18)
on the existing bare-swap fits (no fits); if it detects the swap, the swap with the term on runs at K 13 at the chosen
r with a λ = 0 reference refitted under S3 10 % (160 fits), read by the decided measurement and the new measure.

### RL-332 — 2026-11-21 — Swap measure "which people group with which ideas" on the bare-swap fits (no fits)
`fit/swap_link_measure.py` (KL, K 13, group 1, seeds 1–10, p 0 = pass-1 fits; medians over seeds;
`results/stage0/swap_link_measure`, study B in `results/stage0/B/`). Article pairs sharing a social entity in the data
the fit saw; (A) data = Jaccard of their child-hyperedge sets minus the all-pairs mean; (B) model = co-membership minus the
all-pairs mean; ratio to p 0 in brackets. **Study A:** approach 1, shared author (1,107 pairs): data +0.0087 → +0.0004 at
p 1 (0.05), model +0.078 → +0.063 (0.81; 0.82 / 0.82 / 0.65 at p 0.25 / 0.5 / 0.75); organisation via authors (18,286):
data +0.0015 → 0.00, model +0.0064 → +0.0117 (1.82, rises); journal (53,571): data +0.0001 (no link even at p 0), model
+0.0105 → +0.0020 (0.19). Approach 2, co-author tie: data +0.0087 → +0.0020 (0.23), model +0.231 → +0.228 (0.98);
organisation: data +0.0015 → 0.0007 (0.45), model 0.042 → 0.037 (0.88); journal: data ≈ 0, model +0.0105 → +0.0066 (0.62).
**Study B:** approach 1 author: data 0.0066 → 0.0002 (0.03), model 0.107 → 0.047 (0.44); organisation model 0.73; journal
0.32; approach 2 co-author tie model 0.92, organisation 0.94, journal 0.40. Interpretation: the data link people to ideas through
authors and co-author ties (A clear), not through journals; the model keeps articles that share a person together at p 1
(A approach 1: 81 % of the p-0 co-membership excess remains, approach 2: 98 %; B: 44 % / 92 %) — mostly through the
social ties themselves; the part that follows shared ideas is ≈ 20 % in A approach 1, ≈ 56 % in B approach 1, ≤ 10 % in
approach 2. The measure detects the swap where the decided measurement did not ("no change") → W-c's condition for the
term-on swap (W-a) is met. Seed SEs of the ratios not yet computed.

### RL-333 — 2026-11-21 — W-aware semantic similarity in the swap measure; text check allowed; λ calibration (A) prepared
(1) Owner asked whether the article similarity used W ("better name it as semantic similarity"): it did not (exact
child-hyperedge sets). Added a W-aware version (`swap_link_measure.py`: each article's hyperedge vector extended by its
hyperedges' hyperedges with a non-zero similarity in W, x + x·Wn, cosine): larger excess at p 0 (study A approach 1 author pairs +0.0218 vs +0.0087;
co-author ties +0.0218) and the same pattern — falls to 0.02 / 0.21 of p 0 at p 1; journals ≈ 0 throughout; study B
alike. Conclusions of RL-332 unchanged. (2) Owner: "You can also run the optional test" → the optional text check on
W-tied hyperedges (blind reading of W-tied pairs placed in the same vs different main communities; decided design
2026-11-06) is permitted; it runs at the chosen r once λ calibration is read (readers: Read/Write only, no code).
(3) λ calibration, study A, prepared: `plan.lambda_cal("A")` → `fit/slurm/jobs_lambda_cal.jsonl` (1,500 jobs; settings
checked identical to pass 3 except stage, r, λ; e.g. K 13 approach 1 r 1.5 / 2 / 3 → λ 2,856 / 3,807 / 5,711; K 5 approach
2 r 0.45 / 0.6 / 0.8 → 921 / 1,229 / 1,638); `slurm/lambda_cal.sh` chains `submit_lambda_cal_post.sh` (alignment,
aggregation, measurements, λ rule R2 + K protocol over pass 3's cells and the new ones; `pass3_choice.py --agg` now takes
several aggregations, single-aggregation output unchanged). Smoke test: r 3 at K 13 and r 0.8 at K 5 through 320 epochs
(term on after the 300-epoch warm-up) ran with finite losses.

### RL-334 — 2026-11-21 — Swap measure: effect sizes and significance (owner: "always consider the significance and effect size")
Per-seed values saved (`swap_link_measure.json`, "per_seed"); paired by seed (p 1 − p 0, mean ± SE over 10 seeds; t).
**Semantic link in the data at p 0** (vs random article pairs; SE of a mean over that many random pairs; standardised d =
excess ÷ SD over all pairs 0.0145): pairs sharing an author / co-author tie +0.0087 (z 20, d 0.60); organisation
(approach 2) +0.0015 (z 13, d 0.11); journal +0.0001 (z 1.8, d 0.01 — no link). Its fall at p 1 is large and certain
(−76 to −96 %, t 6–74; journals not interpretable). **Model co-membership**, p 1 − p 0, study A: approach 1 author −0.0126 ±
0.0060 (−16 %, t −2.1), organisation via authors +0.0040 ± 0.0015 (+58 %, t 2.7), journal −0.0086 ± 0.0009 (−78 %, t −9.8);
approach 2 co-author tie −0.012 ± 0.022 (−5 %, t −0.5), organisation −0.0001 ± 0.0031 (0 %, t 0.0), journal −0.0038 ±
0.0017 (−37 %, t −2.3). Study B: approach 1 author −0.0555 ± 0.0061 (−52 %, t −9.1), organisation −23 % (t −1.1), journal
−76 % (t −4.3); approach 2 co-author −14 % (t −1.4), organisation −1 % (t −0.1), journal −69 % (t −3.3). A vs B, approach 1
authors (unpaired, different hold-out draws): −0.013 ± 0.006 vs −0.056 ± 0.006, difference ≈ 5 SE.
Interpretation changes: in study A approach 1 the share of a person's grouping that follows ideas (≈ 16 %) is only
marginally distinguishable from seed noise (2 SE), not a clear "20 %"; in approach 2 it is not detectable at all; the clear
responses are journals (both studies, both approaches: the model's journal grouping follows content) and authors in study
B (−52 %). The approach-1 organisation rise (+58 %, 2.7 SE, small in absolute terms) stays unexplained.

### RL-335 — 2026-11-21 — Influence of one tie on an article's memberships, by relation (owner's question; no fits)
Owner: are a single author's and a single hyperedge's influence on an article's membership the same, given damping,
normalisation and weighting? Under the KL loss a tie's pull on the fit scales with w_r × x (relation weight × its value
after the relation's Frobenius scaling). Study A, hold-out group 1, visible ties: one child×article tie median w·x 0.00051
(p10–p90 0.00031–0.00087); one author×article tie 0.00147 (0.00096–0.00208), ≈ 3×; one article×journal tie 0.00361
(binary), ≈ 7×; approach 2: article×affiliation 0.00163 (0.00040–0.00363), article×article 0.00123 (0.00023–0.00613). Per
article (median share of its loss mass): child hyperedges 65 % (median 24 ties), authors 23 %, journal 11 % (approach 1);
child hyperedges 67 %, organisations 15 %, journal 11 %, co-author ties 0 (median; most articles have none) (approach 2).
Owner's caution recorded (memory): SEs over seeds / hold-out groups are noise yardsticks, not sample-to-population p-values.

### RL-336 — 2026-11-21 — λ calibration (study A) submitted (owner, CSF3; job id not given)

### RL-337 — 2026-11-21 — λ calibration job ids; owner's note on representation invariance
Fit array 25112302 (1,500 fits, 188 tasks), post-processing 25112303 (afterany). Owner raised representation invariance
(author×journal or author×semantic ties, three-way tensors article × author × semantics / article × author × journal) as a
limitation and direction for future research, not to test now; recorded in the design doc.

### RL-338 — 2026-11-21 — Swap measurement (owner)
Owner: "record the swap measure as the swap reading" → the swap's measurement is the measure "which people group with which
ideas" (`fit/swap_link_measure.py`: for article pairs sharing a social entity, the semantic similarity of the articles —
exact and W-aware — and their co-membership, each in excess of all article pairs, against p, paired by seed); the earlier
decided measurement (mixed share, mono-domain counts) is reported beside it. Closes the open item "run the proposed measure
or close it". Owner then asked whether all entities had the same weight under squared error and whether KL should.

### RL-339 — 2026-11-22 — Relation and tie weight under squared error vs KL (no fits); L2.1/L2.2 recheck under KL not done
Each relation is divided by its Frobenius norm over visible ties (L2.1, decided 2026-11-02 under squared error) and
weighted w_r = 0.5 / n_d (L2.2). Squared error is homogeneous of degree 2 (‖cX − cX̂‖² = c²‖X − X̂‖²), so a relation's
total pull = w_r × Σx² = w_r exactly; generalised KL is of degree 1 (KL(cX‖cX̂) = c·KL), so its pull = w_r × Σx, which
grows with the number of ties (≤ √ties). Study A, hold-out group 1: Σx after scaling — parent×child 434, child×article 375,
author×article 100, author×affiliation 107, article×journal 46 (approach 2: article×affiliation 63, article×article 32).
Domain shares of the total data pull: **squared error 0.50 / 0.50 (semantic / social) as decided; KL 0.83 / 0.17
(approach 1), 0.90 / 0.10 (approach 2).** One tie relative to one child×article tie: squared error (w·x²) author×article
12×, author×affiliation 17×, article×journal 74×; KL (w·x) 2.9×, 3.3×, 7.0×. Per article, share of its pull (median):
squared error child hyperedges / authors / journal 0.33 / 0.33 / 0.33; KL 0.65 / 0.23 / 0.11 (RL-335). **The record
(2026-11-02, L2.2) says: "The weights assume squared error; if the β = 1 vs 2 comparison leads to KL, L2.1 and L2.2 are to be
rechecked." KL was chosen on 2026-11-18; the recheck was not carried out — an omission, now raised with the owner.** Every
KL result since (stage 0 passes, start tests, pass 3, both studies) was fitted with the effective 83 / 17 (90 / 10) split.

### RL-340 — 2026-11-22 — W3 check prepared (owner: "I approve W3, prepare the check")
`data.fit_data(mass_weights=True)` (arm key `mass_weights`): w_r × T / Σx_r per relation (Σx_r visible, after Frobenius
scaling; T = Σ_r w_r Σx_r), so each relation's KL pull is w_r × T — semantic share 0.500 in both approaches, total pull
unchanged (A approach 1 244.7, approach 2 226.0); resulting weights approach 1 parent×child 0.141, child×article 0.163,
author×article 0.407, author×affiliation 0.381, article×journal 0.883; approach 2 0.130 / 0.151 / article×affiliation 0.596
/ article×article 1.177 / article×journal 0.816. `run_fit` and `align.fit_rds` pass it (align now also passes log_damping;
earlier alignment of the damping-test fits used undamped values — numbering only, recorded). `plan.weight_check` →
`jobs_weight_check.jsonl`: 240 jobs (200 twins of pass-3 jobs at K 5 r 0.3 and K 13 r 1, identical except stage and arm;
40 swap fits at p 1, K 13, r 1, group 1, under both scalings); λ_child = r × study A's pass-1 basis (not recomputed).
`fit/weight_check_analysis.py`: paired with pass-3 twins — existence, value, T1, mixed share, lower domain presence,
relation loss shares, membership spread, stability; swap measurement at p 0 / p 1 under each scaling. `slurm/weight_check.sh`
(30 tasks × 8, 12 h; ≈ 150–200 CPU-hours) chains the post-processing. Smoke test (8 fits, 30 epochs, scratch) ran
through fits, alignment, aggregation and the analysis.

### RL-341 — 2026-11-22 — W3 check submitted (owner, CSF3; job id not given)

### RL-342 — 2026-11-22 — Log-damping arm wording final (owner)
Owner: "I confirm the wording with your added clause" → final: "The arm holds each relation's total visible mass fixed,
so its overall scale in the KL loss is unchanged; how the mass is spread across entities, and the relation's realised
loss, may change — relative to the same relation undamped, under whichever relation scaling the main setting uses."

### RL-343 — 2026-11-22 — Item (l): placed vs unplaced entities (no fits)
`fit/placed_vs_unplaced.py` (study A pass 3, both approaches, K 5 r 0.3 and K 13 r 1, group 1, 10 seeds; placed rule of
2026-11-07). Unplaced entities have the SAME number of ties as placed ones for parents (median 5) and child hyperedges
(2), authors (2); fewer for articles (16 vs 37.5 at K 5, 25 vs 31.5 at K 13; approach 2 alike). They are much more SPREAD:
child hyperedges 1.39 vs 0.40 bits (K 5), 1.99 vs 1.63 (K 13); articles 0.26 vs 0.10, 0.56 vs 0.29; authors 0.83 vs 0.20;
journals 1.05 vs 0.20, 2.2 vs 0.59. They carry a large share of tie weight: parents 38–54 %, articles 27–44 %, child
hyperedges 21–26 %, social facets 2–23 %. Held-out existence of child×article hidden ties by the article (AP / chance,
mean over seeds): K 5 placed 0.172 / 0.100, unplaced 0.164 / 0.091 (lift 1.72 vs 1.81); K 13 placed 0.160 / 0.085,
unplaced 0.201 / 0.132 (lift 1.88 vs 1.53); approach 2 alike. No entity has a near-floor factor row (row maximum < 1e-6:
0 % in every facet, one fit K 13), so the feared case of item (l) (near-floor rows read as confident) does not occur
under KL. → "Unplaced" marks entities the model spreads across communities so that their reconstruction does not beat the
degree-only (independence) reference — mixed or average-like positions — not data-poor or dead entities.

### RL-344 — 2026-11-22 — Item (l) reopened by the owner; coverage of entities under KL (no fits)
Owner questioned whether the placed rule fits item (l)'s task (near-floor rows read as confident memberships; RL-343:
no such rows under KL, unplaced = spread / independence-like entities) and asked for options that target the original
problem. Correction recorded: l1–l3 were decided on 2026-11-13 (placed rule = item (l)'s criterion; exclusion where an
entity's membership is an equal vote; members for q / m among placed entities); only q, m values were open — the
assistant had presented the criterion as open. Coverage per entity = reconstructed ÷ observed tie mass over its fitted
cells, weighted over relations (w_r; one fit, approach 1, group 1, seed 1): median 0.98–1.00 in every facet; share below
0.5 at K 13 r 1: authors 0.054, organisations 0.019, journals 0.005, articles 0.003, child 0.0001, parents 0; K 5 r 0.3:
authors 0.008, organisations 0.025, others ≈ 0; K 13 r 0: authors 0.053, organisations 0.017, journals 0.010.

### RL-345 — 2026-11-22 — Item (l): coverage rule replaces the placed rule as the entity criterion (owner)
Owner: "I approve B with c = 0.5" → an entity counts (is "covered") if its coverage — reconstructed ÷ observed tie mass
over its fitted cells, weighted over its relations — is at least c = 0.5; sensitivity at c = 0.25 and 0.75. Replaces the
placed rule (l1, 2026-11-13) as item (l)'s criterion in the same uses (l2): Track A, ghost veto, alignment veto,
sufficient members, membership-mean view (A), excess-spread diagnostic; members for q / m counted among covered entities
(l3). The placed rule stays a reported measurement (share of entities whose reconstruction beats the degree-only reference).
Remeasurement of the affected measurements on saved fits proposed (RL-344 list), not started.

### RL-346 — 2026-11-23 — λ calibration (A) and W3 check finished incomplete
λ calibration: 1,452 / 1,500 fits finished, 0 errors; array tasks 28, 32, 36, 39, 41, 42 of 25112302 left no log (never
ran); missing: approach 1 K 8 r 0.45 (24 fits), K 5 r 0.8 (16), K 5 r 0.6 (8) — these cells feed r*(5) and r*(8) of
approach 1. The post-processing (25112303) ran on the incomplete set (`lambda_cal_choice_A`, provisional). W3 check:
238 / 240; task 27 of 25115915 logged Slurm errors ("Unable to resolve infra01"); 2 approach-2 swap fits (K 13, r 1,
p 1) unfinished. Both launchers skip finished fits; resubmission needed before the results are read.

### RL-347 — 2026-11-23 — Resubmission of the missing fits (owner, CSF3)
λ calibration: fit array 25132000 (1,500 jobs; finished fits are skipped), post-processing 25132001. W3 check: fit array
25132002 (240 jobs), post-processing 25132003.

### RL-348 — 2026-11-23 — Item (l): remeasurement under the coverage rule prepared (owner: go-ahead)
Owner: "I propose you start with the task of remeasuring the readings that used the placed rule, now under the coverage
rule." Code (no fits): `measures.entity_coverage` (RL-344's computation: reconstructed ÷ observed tie mass over the
entity's fitted cells, relations weighted by the fit's w_r) and `measures.covered_entities` (group-level, as the placed
rule: mean coverage over the group's seeds ≥ c). `aggregate.py`: entity set for Track A, the ghost veto and the alignment
veto = coverage rule c = 0.5 by default (`M1_ENTITY_RULE=placed` reproduces the earlier aggregation); reported beside it:
placed share, covered shares at c 0.25 / 0.5 / 0.75, median coverage, and a per-fit measurement (each fit's own covered set:
per seed for the vetoes, both fits' sets for a Track A pair; reported only) — added because on one cell (study A,
approach 1, K 13, r 1, group 1) low coverage is seed-specific: authors below 0.5 are ≈ 5 % in each seed, 23 % in some
seed, 0 % in all ten, 0.9 % by the seed mean; organisations 1.4–4.1 % / 15 % / 0 % / 0 %. Aggregation parallel over
(cell, K, group) (`--workers`); `_status.entity_rule` records the rule; `pass3_choice` refuses to merge aggregations
made under different rules; `weight_check_analysis` compares stability only under one rule. `stability_genre_tests`,
`s3_gate1` use the same entity set; start tests use it through `aggregate.group_checks`. Same cell, both rules:
entity set share placed → covered: parents 0.64 → 1.00, articles 0.66 → 1.00, child 0.87 → 1.00, authors 0.96 → 0.99;
Track A chance-adjusted 0.42 → 0.39 (Track B unchanged 0.52, it uses all entities); gate, ghost, alignment: 0 failures
under both. Job `fit/slurm/remeasure_coverage.sh` (5 tasks × 8 cores: pass-3 aggregation + J1 choice A and B; start tests
1–2 A and B; stability tests 1–3; S3 gate 1); earlier outputs kept as `*_placed.*`. Not remeasured: the stage-0 loss
comparison's placed-share flag (`stage0_compare`; generalised KL satisfies coverage by construction, so the flag cannot
compare the losses fairly under it), pass 2 (superseded by pass 3), the membership-mean view and sufficient members (no
measurement has used them yet; sufficient members waits for q / m). The queued λ-calibration and W3 post-processing jobs
(25132001, 25132003) read the code at run time and will aggregate under the coverage rule.

### RL-349 — 2026-11-23 — Remeasurement (25134381), λ calibration (25132000/1) and W3 check (25132002/3) finished
Completeness: λ calibration 1,500 / 1,500 fits, 0 errors; W3 check 240 / 240, 0 errors. Both post-processing jobs ran
after the pass-3 remeasurement, so all aggregations they read use the coverage rule (c = 0.5); no rule mix. Remeasurement
array 25134381: tasks 0–3 done (pass-3 aggregation + J1 choice A and B; start tests 1–2 A and B; stability tests 1–3).
Task 4 (S3 gate 1) did not run: the backup helper in `submit_remeasure_coverage.sh` overwrote the loop variable `b`
(the loss), so the four commands got an invalid path; the original outputs are intact (copies `*_placed.*` identical).
Fixed (local variables); task 4 alone to be resubmitted. Results not yet reported.

### RL-350 — 2026-11-23 — Remeasurement under the coverage rule: results (tasks 0–3; S3 gate 1 rerunning)
Entity set (group-level, mean coverage over seeds ≥ 0.5), pass 3, mean over cells: ≥ 99.7 % of every facet in both
studies (placed rule: parents 0.55–0.69, articles 0.60–0.71, child 0.86–0.87, journals 0.85–0.90, organisations
0.77–0.98, authors 0.91); at c 0.75: authors 0.94–0.95, organisations 0.96–0.98, others ≥ 0.996. **Pass 3, A and B:
r*(K), K band, candidates, V1 would-be, gate / ghost / alignment outcomes identical to the placed-rule measurement.** Track A
chance-adjusted lower in every cell by 0.007–0.066 (A) / 0.005–0.072 (B), larger at small K (K 3: 0.04–0.07; K 20:
0.005–0.02) and at larger r; the shift is systematic (same fits; paired SE over groups ≈ 0.001) and 2–15 × Track A's SE
over groups in study A (≈ 0.005). λ-rule stability guard passes everywhere under both rules; lowest margin (Track A at r
minus at λ = 0, in λ = 0's SE; guard fails below −1): A +1.4 → +0.7 (approach 2 K 8 r 0.3), B +0.5 → +0.5. Per-fit
coverage interpretation: Track A within 0.006 of the group-level measurement, no seed-level check result differs. Start tests 1–2
(A, B): only Track A levels change, by 0.008–0.031 per arm and nearly uniformly within a test, so every ordering of arms
and every verdict stands (diagonal > reference; S2 / S3 levels as before). Stability tests 1–3: test 1 A–B gaps
0.086 / 0.050 / 0.025 / 0.048 → 0.082 / 0.046 / 0.026 / 0.044 (genre-free child facet changes A by ≤ 0.001 as before);
test 2 does not use the entity set (unchanged); test 3: splits remain outlying seeds or flat cuts (study B approach 1 K 5
group 2 now 5/5, within 0.553 vs between 0.488, loss gap 0.43 SD; before 2/8, 0.545 / 0.485, 1.01 SD) → "a flatter set
of solutions, not several clean ones" stands. **Correction to RL-306:** the placed-rule output already had 3/7 and 4/6
splits (study A approach 2, K 5 groups 3–5, K 13 group 5), not only 1/9 and 2/8. λ-calibration choice is under the
coverage rule only (the provisional placed-rule aggregation was overwritten when the complete set was processed).

### RL-351 — 2026-11-23 — S3 gate 1 under the coverage rule; item (l) option (a) decided, membership measurements prepared
**S3 gate 1 rerun** (remeasurement task 4, `--array=4`): every gate verdict is the same under both rules (passes only in
approach 1 β 1 author, as before). Parts that changed without changing a verdict: approach 2 β 1 organisation and
journal prevalence now pass (journal difference −0.016 ± 0.003 → +0.055 ± 0.004), harm fails, so the gate fails;
approach 2 β 2 article and organisation harm now pass, prevalence fails, so the gate fails. The coverage set is larger
where the placed rule had excluded many (β 2 approach 1 authors 737 → 4,209; organisations 166 → 1,254).
**Item (l), option (a) DECIDED** (owner: "I approve option a, prepare the readings to avoid this self-circularity
problem you raised"; design doc 2026-11-23). Coverage stays the only filter; membership stability and placement are
reported per entity, for interpretation. Literature checked (web, 2026-11-23): consensus matrix (Monti et al. 2003,
Mach. Learn. 52:91–118; Lancichinetti & Fortunato 2012, Sci. Rep. 2:336), node-level support from resampled networks
(Rosvall & Bergstrom 2010, PLoS ONE 5:e8694), distributions over partitions and per-node marginals (Peixoto 2021, PRX
11:021003; Riolo & Newman 2020, PRE 101:052306; Calatayud et al. 2019, PRE 100:052308), matching runs of mixed-membership
models (CLUMPP, Jakobsson & Rosenberg 2007, Bioinformatics 23:1801; pong, Behr et al. 2016), NMF stability over runs
(Wu et al. 2016 PNAS 113:4290; Kotliar et al. 2019 eLife), circular analysis (Kriegeskorte et al. 2009, Nat. Neurosci.
12:535) and data splitting (Cox 1975, Biometrika 62:441). **Measurements** (`fit/membership_readings.py`): R1 membership
agreement per entity (1 − JS distance after Track A/B matching, mean over the group's seed pairs; chance by shuffled
rows); R2 co-membership agreement per entity, alignment-free (Pearson correlation of its co-memberships Σ_k P_ik P_jk
with every live entity, each facet one equal vote, self excluded; exact through K × K sums, checked against brute force:
max difference 6e-15); R3 placement without a seed-variability term (mean over seeds of reproduced share − degree-only
reference; "placed" = mean > 0; share of seeds > 0); R4 circularity check: seeds split in halves, placement from one
half, agreement from pairs in the other, both directions — beside "same seeds, no margin" and "placed rule"; R5 flags
(R1 / R2 within the 95th percentile of the chance means of the same facet and tie band). **Test** (study A approach 1
K 5 r 0.3, group 0; 3 min, 1.1 GB): the placed rule's gap in chance-adjusted Track A between placed and unplaced
entities shrinks when the selection is independent of the seeds' agreement — parents 0.169 → 0.070, authors 0.179 →
0.083, articles 0.157 → 0.123, child +0.037 → −0.011; "same seeds, no margin" gives the cross-fitted values within
0.01 except authors' unplaced (106 entities), so the circularity sat in the seed-SD margin. One group only; full run
(15 cells × 5 groups, `fit/slurm/membership_readings.sh`) awaits the owner's permission.

### RL-352 — 2026-11-23 — W3 check read (report 2 to the owner); scoring-weight confound found and corrected
240 / 240 fits (RL-349). **Confound:** a fit's combined held-out score (`run_fit` → `measures.combined_two_part`) weights
relations by the fit's own w_r, so mass-weight fits were scored with the affiliation relation at about twice its usual
weight; its within-class AP is tiny, so the logged existence drop (−0.038 to −0.047, about −40 %) is mostly the change of
scoring weights. Rescored with the same (current) weights (`fit/weight_check_rescore.py`, saved measures only; mass −
current, mean ± SE over 5 groups): existence −0.0050 ± 0.0009 / −0.0065 ± 0.0009 (approach 1 K 5 r 0.3 / K 13 r 1),
−0.0090 ± 0.0011 / −0.0084 ± 0.0012 (approach 2), i.e. −5 to −9 %; semantic-equal existence −5 / −7 / −12 / −11 %;
semantic-equal value −7 / −15 / −16 / −22 %. Per relation against the degree-only reference (within-class AP, same
groups): child×article 0.146 reference — current 0.175–0.181, mass 0.150–0.170: the fit's gain over the reference falls
by 32 / 43 % (approach 1) and 81 / 85 % (approach 2); parent×child gain −5 to −21 %; article×affiliation (approach 2,
reference 0.0098) gain ×3.4 / ×2.4 (0.013 → 0.021, 0.016 → 0.024); author×affiliation (approach 1) unchanged. Not
affected by the confound: Track A chance-adjusted −0.026 / −0.032 / −0.056 / −0.027 (SE ≈ 0.002); T1 no failures in
either; every community present in both domains in both; organisations' membership spread −0.05 to −0.14 bits, authors'
−0.02 to −0.06, articles' +0.06 to +0.11 except approach 2 K 13 (−0.04). Swap (K 13, r 1, group 1; model co-membership of
articles sharing a social entity above the all-pair mean, p 0 → 1): current — author 0.148 → 0.118 (−0.030 ± 0.005),
journal 0.046 → 0.030; mass — author 0.157 → 0.143 (−0.014 ± 0.005), journal 0.336 → 0.342 (+0.006 ± 0.007): under mass
weights articles of one journal are grouped strongly and regardless of shared ideas. Approach 2: co-author 0.446 → 0.425
(current) vs 0.624 → 0.595 (mass); journal 0.037 → 0.029 vs 0.276 → 0.271. Decision W1 / W2 with the owner. Note for
later arms that change relation weights: the decision score should use the main setting's weights (to the owner).

### RL-353 — 2026-11-23 — Intermediate weighting check prepared (owner: "I approve option (a), prepare the intermediate weighting check")
Effect sizes of the W3 differences (paired twins, same weights): every W2 − W1 difference in existence, semantic-equal
existence and value has the same sign in all 5 hold-out groups; mean difference = 1.9–4.1 seed SDs of the W1 fits, 4–13
SE over groups; existence loss 0.005–0.009 vs the K band's tolerance ≈ 0.002. Gain over the degree-only reference
(semantic-equal existence, reference 0.098): W1 0.026–0.031, W2 −22 to −30 % (approach 1), −50 to −53 % (approach 2).
**Code:** `data.fit_data(semantic_pull=s)` (needs `mass_weights`): after the mass weighting (0.5 / 0.5), semantic
relations × 2s, social × 2(1 − s) — the semantic share of the KL pull is s, the split between relations inside a domain
(L2.2) and the total pull T are unchanged (checked: approach 1 T 244.69, approach 2 226.02 at every s; shares exact).
Arm key `semantic_pull`, passed by `run_fit`, `align.fit_rds`, `aggregate._rds_of`. `plan.weight_curve` →
`slurm/jobs_weight_curve.jsonl`: stage `weight_curve`, study A, both approaches, K 5, r 0.3 (λ_child = r × pass-1 basis,
as the W3 check), s 0.65 / 0.75 × 5 groups × 10 seeds (200) + swap p = 1, K 5, r 0.3, group 1, seeds 1–10 at s 0.65,
0.75, W2, W1 (80; the W3 check's swap was at K 13 only); 280 fits. Points read: W2 0.50 (weight_check), 0.65, 0.75,
W1 0.827 / 0.896 (pass 3). `fit/weight_curve_analysis.py`: per point paired with W1 twins — per-relation within-class AP,
its degree-only reference and gain, value; combined existence with the main setting's weights; semantic-equal existence,
gain and value; semantic gain as a share of W1's, affiliation gain as a share of W2's; Track A / B (aggregations, one
entity rule); T1, lower domain presence, spreads; swap p 0 → p 1 per point. `slurm/weight_curve.sh` (35 tasks × 8,
12 h; ≈ 100–150 CPU-h) chains `submit_weight_curve_post.sh` (align, aggregate, analysis → `fit/results/stage0/weight_curve.
{json,log}`). Smoke test (3 fits, 30 epochs, scratch): fits carry the intended weights; alignment and aggregation run;
the analysis on the existing points reproduces the W3 values (stability W2 − W1: −0.026 / −0.056). **Deferred (owner):**
(b) cross-domain hold-out, (c) shared + domain-specific memberships — added to "NOT YET DESIGNED" in
`plans/ticket107_layer2/test_architecture.{py,txt}`.

### RL-354 — 2026-11-23 — Weighting rule R-b decided; weight curve and membership measurements submitted
Owner: "I approve R-b with the guards" — rule fixed before the results (design doc 2026-11-23): per approach, the point
maximising min(semantic gain share of W1's, affiliation gain share of W2's); fallback R-a if the affiliation relation
gains nothing at W2 beyond one SE; guards: no T1 failures, author / co-author grouping still falls in the swap.
Submitted (owner): intermediate weighting check, fits 25199610 (35 tasks, 280 fits), post-processing 25199611
(dependency). Membership measurements (item (l) option (a)) job 25190974: finished 19:38, 75 / 75 tasks, no errors
(`fit/results/stage0/membership_readings.json`, per-entity arrays on RDS `m1_fits/membership_readings/`); not yet read.

### RL-355 — 2026-11-23 — Membership measurements (item (l) option (a)) read: 15 pass-3 candidate cells × 5 groups
Job 25190974 (RL-354). Covered entities with ≥ 1 visible tie; chance-adjusted = (real − chance)/(1 − chance).
**R4 circularity, all cells** (gap = chance-adjusted Track A of placed − unplaced entities; mean over cells [range]; SE
over groups of the cross-fitted gap): child placed rule +0.033 [−0.019, +0.093] → cross-fitted −0.010 [−0.052, +0.022]
(SE ≈ 0.004; < −2 SE in 6/13 cells); parent +0.139 → +0.095 (> 2 SE in 15/15); article +0.161 → +0.131 (15/15);
author +0.164 → +0.124 (6/6 cells with unplaced authors); organisation +0.165 → +0.129 (7/7); journal +0.124 → +0.004
(SE ≈ 0.032; noisy, few unplaced). Share of the placed rule's gap due to the selection: child 0.72, parent 0.33, article
0.18, author / organisation 0.25. "Same seeds, no margin" ≈ cross-fitted (parent +0.094, article +0.136). R2
(co-membership) gaps: same pattern (parent +0.096 → +0.074, article +0.111 → +0.087). **Correction to RL-351 / the
report of the one-group test:** "roughly half to all of the old gap came from the selection" held for that cell (A
approach 1 K 5); over all cells it is a fifth to a third, except child hyperedges (most) — a real link remains: entities
whose memberships reproduce their own ties are more stable (gap ≈ 0.09–0.13, every cell beyond 2 SE).
**R1 levels** (chance-adjusted, per facet): fall with K (A approach 1 child 0.68 / 0.54 / 0.42 / 0.30 at K 5 / 8 / 13 /
20; articles 0.62 / 0.50 / 0.38 / 0.31); study B lower than A at the same K (K 5: child 0.57 vs 0.68, articles 0.47 vs
0.62); persons / organisations / journals lowest (K 5: 0.41–0.57). Medians of raw agreement 0.35–0.83. Little dependence
on the entity's tie count within a facet (chance-adjusted R1 across tie bands within ±0.05, except articles with 3–5
ties, n ≈ 10–36).
**R5 flags:** share of entities whose R1 is within the chance range (≤ 95th percentile of chance means, same facet and
tie band): ≤ 5 % in most facets and cells at K 5 / 8 with r 0.3; child hyperedges 10–27 % at r = 1 (A approach 1 K 13
0.20, K 20 0.27; approach 2 K 8 0.10, K 13 0.17; B similar), against 3 % at K 5 r 0.3 and 8 % at B K 20 r 0 — larger at
r = 1 than at r 0 / 0.3 (hypothesis: the word-similarity term; untested, the measurements cover one r per K). **Correction
to the R5 design / RL-351:** the R2 chance range is too narrow to discriminate (95th percentile of chance means 0.002–
0.015; ≥ 99 % of entities pass), so "R1 within, R2 beyond" does not identify matching artefacts: entities with R1 at
chance also have low R2 (child median 0.08–0.16 vs 0.24–0.58 for the rest) — they are unstable, not mismatched.
**R3 placement:** share with mean excess > 0: child 0.92–1.00, parent 0.67–0.96, article 0.68–0.98, authors /
organisations / journals 0.86–1.00 (placed rule 0.49–1.00).

### RL-356 — 2026-11-23 — Membership measurements: effect sizes and SEs added (owner asked); one correction
SE = over the 5 hold-out groups (hold-out-draw noise; 4 degrees of freedom; seed noise already averaged inside each group);
a yardstick, not a test. R1 chance-adjusted per cell: SE 0.003–0.019 (study A), 0.003–0.036 (study B; B varies more
between groups). K steps (paired by group): −0.06 to −0.18 per step, 2.4–24 SE (smallest: B K 5 → 8, −0.085 ± 0.035
child, −0.057 ± 0.038 article). B − A (unpaired, different hold-out draws): −0.04 to −0.14; approach 1 K 5 −0.10 to −0.14
(≈ 3–4 SE), K 13 −0.045 to −0.073 (3–4 SE), approach 2 K 5 / 8 −0.04 to −0.06 (1.5–2 SE). Child share at chance level:
r = 1 cells 0.10–0.27 (SE ≤ 0.015) vs r 0 / 0.3 cells 0.02–0.08 (SE ≤ 0.007); at equal K 8: approach 1 r 0.3 0.030 ±
0.002 vs approach 2 r 1 0.101 ± 0.009; B K 20 r 0 0.076 ± 0.005 < B K 13 r 1 0.21 ± 0.01 (higher K, lower share) — points to
r, not K; confounded with approach / K, to be tested on the λ-calibration fits. **Correction to RL-355 ("little
dependence on tie count, within ±0.05"):** tie-band differences are small but real and not all within 0.05: child 6+ vs
2 ties +0.04 to +0.08 (SE ≤ 0.004); authors with 1 tie more stable than with 3–5 / 6+ by +0.04 to +0.08; journals 6+
vs 2 +0.14 ± 0.007 (B approach 1 K 5); parents and organisations ≤ +0.04. Direction differs by facet; size below one K
step.

### RL-357 — 2026-11-23 — Membership measurements r sweep prepared (owner: "I approve makiong this short test")
Purpose: the child hyperedges' share at chance-level agreement is 0.10–0.27 in the r = 1 candidate cells and 0.02–0.08
at r 0 / 0.3, but r is confounded with K and approach there (RL-356); the sweep separates them. `fit/membership_readings.py
--set r_sweep`: every (approach, K, r) of study A — pass 3 (r 0 / 0.3 / 1) and the λ calibration (r 0.45 / 0.6 / 0.8 at
K 3 / 5 / 8 and approach 2 K ≤ 5, r 1.5 / 2 / 3 above) — 60 cells × 5 groups = 300 tasks, 10 seeds each, saved fits only;
same measurements R1–R5 plus membership spread (bits, mean over seeds) per entity and per tie band (to check whether the
tie-count differences in agreement follow from how concentrated memberships are). `slurm/membership_readings_r_sweep.sh`
(1 job × 8 cores, 6 h limit, ≈ 1 h) → `fit/results/stage0/membership_readings_r_sweep.json`; per-entity arrays on RDS
(the 7 study-A candidate cells are rewritten with the spread added; other values identical).

### RL-358 — 2026-11-24 — Held-out decision score with the main-setting weights (owner decision); fallback recorded
Owner: "I agree with your proposal for main-setting weights + keeping the altenrative option … as a fall back option"
(design doc 2026-11-24). Code: `aggregate.main_weights(approach)` (L2.2 weights, no arm); `aggregate.load_fit` replaces
`heldout_two_part_combined` by the score with the main weights at read time and keeps the saved one as
`heldout_two_part_combined_own_weights`, so every reader (aggregation, K band, λ rule, start / swap / weight analyses)
uses it; `run_fit` saves both for new fits. Check: pass-3 and λ-calibration fits identical (max difference 0 over the
fits checked; they train with the main weights); W3-check W2 fits change by up to 0.040 (existence). Nothing previously
decided changes (no decision used an arm with other weights). `fit/results/stage0/weight_check.{json,log}` rerun under
the rule (own-weight version kept as `weight_check_own_weights.*`); the weight curve's analysis already scored this way.
Not changed: `w_form_diagnostics` reads measures directly (W-form test fits train with the main weights, so unaffected).
Fallback (owner): gain over the degree-only reference per relation, combined with the same weights — listed in the staged
plan's "NOT YET DESIGNED".

### RL-359 — 2026-11-24 — Item (l): coverage at the group level confirmed (owner decision); no code change
Owner: "I approve keeping the group level, with per-fit reported" (design doc 2026-11-24). Measured on the pass-3
aggregations (A and B, 300 groups × 10 seeds): group-level entity set ≥ 0.988 of every facet; per-fit set authors
0.93–0.97, organisations 0.96–0.98, others ≥ 0.98; per-fit chance-adjusted Track A − group-level +0.0018 on average
(range −0.0001 to +0.006); gate / ghost / alignment results identical in all 3,000 fits. Code already acts at the group
level and reports the per-fit measurement (`aggregate.group_checks`, RL-348).

### RL-360 — 2026-11-24 — Weight curve and membership-measurements r sweep finished
Weight curve: fits 25199610 280 / 280, all converged, no error files; post-processing 25199611 done (alignment,
aggregation 13 cells, `fit/results/stage0/weight_curve.{json,log}`; its held-out measurements already used the main-setting
weights, RL-358). Membership measurements r sweep: job 25206589, 300 / 300 tasks (`fit/results/stage0/
membership_readings_r_sweep.json`). Neither yet read.

### RL-361 — 2026-11-24 — Weight curve read under rule R-b; share definition corrected in the analysis
**Correction:** `weight_curve_analysis` first computed the affiliation share as (point − W1) ÷ (W2 − W1) of the
affiliation gain; the decided rule (RL-354) divides the point's gain over the degree-only reference by W2's. Fixed
(per hold-out group, with SE and paired differences of the criterion); output regenerated.
**R-b** (criterion = min(semantic gain ÷ W1's, affiliation gain ÷ W2's), mean ± SE over 5 groups; K 5, r 0.3):
approach 1 — fallback not triggered (W2 − W1 affiliation gain +0.0004 ± 0.0002, beyond one SE but tiny: gain 0.0021 →
0.0025 over a reference of 0.0015); criterion W2 0.783 ± 0.021, 0.65 0.857 ± 0.027, 0.75 0.866 ± 0.053, W1 0.814 ± 0.062;
paired: 0.75 − W1 +0.053 ± 0.051, 0.65 − W1 +0.043 ± 0.046, 0.65 − 0.75 −0.009 ± 0.034 → 0.65 / 0.75 / W1 not separable;
highest mean 0.75. Approach 2 — W2 0.492 ± 0.036, 0.65 0.701 ± 0.014, 0.75 0.711 ± 0.035, W1 0.331 ± 0.080; 0.65 − W1
+0.370 ± 0.081, 0.65 − 0.75 −0.010 ± 0.047. **Guards:** T1 no failures anywhere; swap at K 5 (p 0 → 1, group 1): author
grouping falls at every approach-1 point (W1 −0.064 ± 0.007, 0.75 −0.057 ± 0.008, 0.65 −0.048 ± 0.009, W2 −0.032 ±
0.007); approach 2 co-author grouping: W1 −0.020 ± 0.011, 0.65 −0.027 ± 0.010, W2 −0.041 ± 0.011, **0.75 −0.009 ± 0.012
(fails: not beyond its SE)**. → By the rule: approach 2 = 0.65; approach 1 = 0.75 by the mean, statistically tied with
0.65 and W1 (rule has no tie handling — to the owner). Costs at 0.65 vs W1: approach 1 semantic-equal existence gain −9 %
(−0.0028 ± 0.0008), value −2 %, Track A −0.018 ± 0.002, Track B −0.035 ± 0.003; approach 2 semantic gain −29 % (child×
article gain 0.0345 → 0.0175), value −9 % (−0.0089 ± 0.0017), Track A −0.050 ± 0.003, Track B −0.062 ± 0.003; article×
affiliation gain ×2.9 (0.0034 → 0.0099); lower domain presence (median over communities) +0.076 ± 0.015 (approach 2: more
balanced communities), approach 1 −0.006 ± 0.006. Journal grouping in the swap at K 5 falls at every point (it did not
under W2 at K 13, RL-352).

### RL-362 — 2026-11-24 — Community-quality measurements across the weighting points prepared (owner: "Yes, please prepare the job")
Owner's concern: the child×article prediction loss at 0.65 (approach 2: gain over the degree-only reference −49 %) may
make communities more biased. Training reconstruction (final relation loss, 0.65 vs W1, paired by group): child×article
+2.8 % (approach 1) / +5.1 % (approach 2), parent×child +0.6 / +0.9 %, social relations −1.0 to −15.9 % — far beyond
hold-out-draw noise (≥ 79 SE) but modest in size. `fit/weight_curve_community.py`: on W1 / 0.75 / 0.65 / W2 (K 5, r 0.3,
study A, both approaches, 400 saved fits, relation data with each fit's own weights): pass-3 measurements (within-community
share of child×article tie weight, crossing ties, article coherence "mosaic vs blend", closure ratio, flattening,
off-diagonal shares, domain presence); new idea coherence (Pearson correlation over article pairs between co-membership
and W-aware cosine of child-hyperedge sets; co-membership excess of pairs sharing ≥ 1 child hyperedge); people coherence
(swap measure at p 0 — co-membership excess of pairs sharing a social entity; correlation with shared authors / co-author
tie). Summary: point − W1 paired by (group, seed), mean ± SE over groups, relative, in W1 seed SDs. Test (2 fits, approach 2
group 1 seed 1): 6–9 s per fit; runs. `slurm/weight_curve_community.sh` (1 job × 8 cores, ≈ 15–30 min).

### RL-363 — 2026-11-24 — Membership-measurements r sweep read; R5 flag corrected; two findings of RL-355/356 withdrawn
r sweep (RL-357/360), study A, all (approach, K, r). **R5 flag was an artefact:** it compared each entity's agreement with
the 95th percentile of the chance means of its facet and tie band; an entity's chance level depends on how spread its
membership is (W-tied child hyperedges flattened by the word-similarity term have chance means 0.47–0.55 vs 0.25–0.35 for
concentrated ones), so the pooled threshold flagged concentrated entities that agree far above their own chance (e.g. A
approach 1 K 13 r 2, untied child hyperedges: agreement 0.52 vs own chance 0.25, 69 % flagged). Per entity (agreement ≤
own chance), shares are ≤ 1 % at K ≤ 13 and 1–3 % at K 20 in every facet (child at A approach 1 K 13 r 1: 0.003 vs 0.196
flagged before). Code corrected (`membership_readings.py`, R5 per entity). **Withdrawn:** RL-355/356 "child hyperedges
at chance level 10–27 % at r = 1" and the hypothesis that the word-similarity term destabilises child hyperedges; and the
RL-355 flag shares for all facets (≤ 5 % → ≤ 1–3 %). **What r does** (per-entity chance-adjusted agreement (real − own
chance)/(1 − own chance), median; spread = membership entropy in bits, mean; mean ± SE over 5 groups): W-tied child
hyperedges (70.3 % of the facet) flatten — spread at K 13 0.33 (r 0) → 2.17 (r 1) → 2.87 (r 2) → 3.02 (r 3) of a maximum
3.70; at K 20 0.34 → 3.19 (r 2) of 4.32; at K 5 0.24 → 1.78 (r 1) of 2.32 — and their agreement rises (K 13: 0.30 → 0.48 →
0.69 → 0.75); untied hyperedges keep spread 0.16–0.19 and agreement 0.28–0.30 (K 13), and lose some at K 5 (0.66 at r 0.3
→ 0.58 at r 1) and K 20 (0.20 → 0.16). Facet-level Track A for child hyperedges therefore rises with r mostly through
flattened memberships (relevant to the λ rule's stability guard; report 3). **Tie count, spread controlled** (per-entity
chance-adjusted agreement, highest − lowest tie band within spread quintiles; mean ± SE over groups): parents +0.14 to
+0.15, authors +0.09 / +0.13, organisations −0.02 / +0.07 (approach 1) and +0.18 (approach 2), journals +0.10 to +0.29,
child +0.03 (K 5) / −0.004 (K 13 r 1); raw (uncontrolled) differences were small or negative (authors −0.06 / −0.07)
because entities with more ties have more spread memberships (gap +0.3 to +1.7 bits).

### RL-364 — 2026-11-24 — Does flattening by the word-similarity term cost anything? Measurements across r (saved fits only)
Owner asked whether the flattening of W-tied child hyperedges at higher r brings instability, lower community quality or
worse held-out prediction. Study A, both approaches, K 5 / 8 / 13 / 20, every r of pass 3 and the λ calibration; each
measurement as r − r 0, paired by hold-out group, mean ± SE over 5 groups (pass-3 / λ-calibration measurements, held-out per
relation from measures, stability from the r sweep). **Held-out per relation (gain of within-class AP over the
degree-only reference):** child×article rises at moderate r and falls back beyond — approach 1 K 5: r 0.3 +0.012 ± 0.003
(+52 %), r 1 +0.001 ± 0.003; K 13: r 1 +0.004 ± 0.002, r 2 −0.006 ± 0.003, r 3 −0.009 ± 0.002 (−38 %); K 20: r 1
+0.005 ± 0.002, r 2 −0.000 ± 0.001, r 3 −0.004 ± 0.002; approach 2 alike (K 8: r 0.3 +0.007 ± 0.001, r 2 −0.005 ±
0.001). parent×child falls at high r (approach 1 K 5 r 1 −0.014 ± 0.003, −54 %; approach 2 K 8 r 2 −0.010 ± 0.004).
Value (partial Spearman): parent×child gains +0.04 to +0.09 at every r > 0 (the term's main benefit); child×article value
+0.01 to +0.02 at moderate r, back to 0 or below at high r (approach 2 K 20 r 3 −0.021 ± 0.002). **Community measurements:**
child×article tie weight between different main communities 0.27–0.38 (r 0) → 0.42–0.54 (r 0.3) → 0.58–0.59 (r 2–3);
co-membership of an article with its child hyperedges on within ties 0.82–0.86 → 0.48–0.53 (r 2–3; chance 0.07–0.21);
article membership spread +0.10 to +0.34 bits; largest membership of W-tied hyperedges 0.88–0.91 → 0.23–0.29 (r 2–3),
untied unchanged (+0.01); T1 holds, no mono-domain community at any r; lower domain presence +0.06 to +0.12 (approach 1
K 5) / −0.01 to −0.03 (K 13 / 20). **Stability** (facet chance-adjusted Track A): articles +0.02 to +0.05 at moderate r,
back to r 0 at high r (approach 1 K 5 r 1 +0.003; approach 2 K 8 r 3 −0.015 ± 0.002); parents rise with r (+0.05 to
+0.16, through their flattened child hyperedges); persons, organisations, journals within ±0.01, journals −0.009 to
−0.014 at K 20 r 2–3. **Rule R2:** combined existence is flat across r 1–2 at K 13 / 20 (within ±0.001), so the
tie-break "else the largest r" moves r* to the flattening range (provisional r* 2 at K 20) — to report 3.

### RL-365 — 2026-11-24 — R2 tie-break change approved (variant with report 3); child×child relation deferred
Owner: "I approve option 1 and recording option 2 as deferred" (design doc 2026-11-24). Option 1: R2's tie-break stops
defaulting to the largest r; variant ("smallest r in the band" or a child×article-gain guard) chosen with the
λ-calibration report, on saved fits. Option 2 (child×child similarity as a relation) added to the staged plan's "NOT YET
DESIGNED".

### RL-366 — 2026-11-24 — Community-quality measurements across weighting points finished
`weight_curve_community` (RL-362): 400 / 400 fits, 0 errors → `fit/results/stage0/weight_curve_community.{json,log}`.
Not yet read.

### RL-367 — 2026-11-24 — Community-quality measurements across weighting points read (report to the owner)
Point − W1, paired by (group, seed), mean ± SE over 5 groups; K 5, r 0.3, study A. **Idea vs people coherence of article
groupings:** correlation over article pairs between co-membership and W-aware idea overlap — approach 1 W1 0.171: 0.75
−0.051 ± 0.001 (−30 %), 0.65 −0.069 ± 0.001 (−40 %), W2 −0.088 (−51 %); approach 2 W1 0.136: 0.75 −0.037 ± 0.001 (−27 %),
0.65 −0.055 ± 0.001 (−41 %), W2 −0.073 (−54 %). Co-membership excess of article pairs sharing ≥ 1 child hyperedge:
approach 1 −46 / −56 / −64 %, approach 2 −44 / −64 / −78 % (all > 40 SE). People: approach 2 co-author-tie excess W1 0.415:
+0.135 / +0.173 / +0.210 (+32 / +42 / +51 %, ≥ 16 SE); organisation +24 / +39 / +52 %; journal +108 / +199 / +317 %;
correlation with shared co-author ties +40 / +52 / +61 %. Approach 1: author excess −3 % / +2 % / +7 %, journal +275 /
+386 / +521 %. **Article–idea ties:** child×article weight crossing main communities W1 0.42–0.43: +2 to +12 %;
co-membership on within ties −2 to −11 %; article membership spread +19 to +31 %; share of shared child hyperedges below
their articles' mix (ω 0) −12 to −36 %; T1 holds and no mono-domain community at every point. **Social ties:**
article×article crossing weight −52 / −65 / −74 %, closure ratio 0.93 → 2.0 / 2.7 / 3.5; article×journal crossing −10 to
−47 %. Lower domain presence approach 2 +0.056 / +0.076 / +0.053 (≥ 4.6 SE), approach 1 within noise except W2 (−0.027,
3.5 SE).

### RL-368 — 2026-11-24 — Weighting decided: W1 in both approaches; finding recorded (FINDINGS §33)
Owner: "I approve option (c), keeping W1 for both approaches" (design doc 2026-11-24): no stage-0 refits; an arm at
0.65 (approach 2) to be carried into stage 1 / 3. Owner: the finding "is worth being documented" — FINDINGS §33
(measurements, method, scope; interpretation pending, owner to compare with the assistant's before it is written).

### RL-369 — 2026-11-24 — FINDINGS §33 interpretation recorded (owner's ideas and the assistant's interpretation)
Owner: "I think you can record your interpretation as mine was less elaborate"; owner's ideas recorded as theirs
(sociosemantic vs social / semantic communities; different logics of social and semantic interactions; contingency on
the data representation). References web-checked (Breiger 1974; Basov, Breiger & Hellsten 2020; Roth & Cointet 2010).

### RL-370 — 2026-11-24 — Weighting arm in both approaches; idea- vs people-led text check deferred
Owner decisions (design doc 2026-11-24): arm at semantic share 0.65 in both approaches for stage 1 / 3 (dropped for an
approach disqualified before it is planned); text check of idea-led vs people-led communities deferred until stages 1
and 2 are done. Both listed in the staged plan's "NOT YET DESIGNED".

### RL-371 — 2026-11-24 — Sufficient members: tiers (core ≥ 0.5, member ≥ 0.3) and facet requirement decided
Owner: "I approve option B. I also think that we should specify that some domains must be represented (at least children
and articles)" (design doc 2026-11-24). m rule under discussion (robust median − k × scaled-MAD on log counts).

### RL-372 — 2026-11-24 — Sufficient members: m rule decided (k 2.5 main); measurement job prepared
Owner: "Yes, your reading is correct; use 2.5 as main" (design doc 2026-11-24). `fit/sufficient_members.py`: per fit
(pass-3 candidate cells, W1, studies A and B, 750 saved fits) member counts per community, facet and q (0.2 / 0.3 / 0.4 /
0.5) among covered entities, presence; analysis per cell: robust threshold (log counts, median − k × scaled MAD, k 2.5 /
2), share of communities lacking sufficient members per domain / required facet and in any (majority of seeds),
diffuse (presence ≥ 0.5, insufficient members) and narrow (sufficient members, presence < 0.1) shares, articles counted
as social and not counted. Test (3 fits): 3 s per fit. At K 5 every community has hundreds to thousands of members per
domain (approach 1 group 1 seed 1: articles 397–673, child 13,073–34,606 at q 0.3). `slurm/sufficient_members.sh`
(1 job × 8 cores, ≈ 10–20 min).

### RL-373 — 2026-11-24 — λ rule variant C implemented; λ-calibration choice re-read
Owner: "I agree with option C" (design doc 2026-11-24). `pass2_lambda_rule.rule_r2c`; `pass3_choice` default rule R2C,
child×article gains per (approach, K, r, group) read from the fits' measures; R2's choice and the amended choice reported
beside. Re-run on the saved aggregations (pass 3 + λ calibration, study A): approach 1 r* {3: 0.3, 5: 0.3, 8: 0.45, 13:
0.3, 20: 1.0} (tied with the peak: K 8 {0.45, 0.6}, K 13 {0.3, 1.0}), approach 2 {3: 0.3, 5: 0.3, 8: 0.3, 13: 0, 20: 1.0}
(K 13 tied {0, 1.0}; amended choice 1.0 — correcting the report's "0.3"). K protocol unchanged. Earlier R2 output kept
as `lambda_cal_choice_A_R2.{json,log}`.

### RL-374 — 2026-11-24 — λ rule C with amendment decided; r* per K for stage 1 (study A)
Owner: "I approve option (ii), C with the amendment". `rule_r2c` now applies the amendment (C without it reported as
`chosen_r_C_without_amendment`). Re-run: approach 1 r* {3: 0.3, 5: 0.3, 8: 0.45, 13: 0.3, 20: 1.0}; approach 2 {3: 0.3,
5: 0.3, 8: 0.3, 13: 1.0, 20: 1.0}; K candidates unchanged.

### RL-375 — 2026-11-24 — Stability compared only at equal r (owner decision A); flatness distributions
Owner: "I agree with your proposal A" (design doc 2026-11-24). Measured for the owner (saved r-sweep arrays): effective
number of communities of a child hyperedge (2^spread), quantiles 10 / 25 / 50 / 75 / 90 %, approach 1 — r 0: W-tied
1.0 / 1.0 / 1.0–1.07 / 1.23–1.32 / 1.8–1.9 at K 5–20 (near hard assignment), untied similar; K 5 r 0.3: tied 1.0 /
1.45 / 2.33 / 3.26 / 3.9; K 13 r 0.3: 1.07 / 1.64 / 2.91 / 4.76 / 6.33; K 13 r 1: 1.18 / 2.8 / 5.84 / 8.23 / 9.58; K 20
r 1: 1.18 / 2.49 / 6.57 / 10.26 / 12.64; untied stay at median 1.0–1.07; share of tied hyperedges near even (> 90 % of
maximum spread) ≤ 0.058; articles' median effective number 1.0–1.22 (r 0) → 1.11–1.42 (r*). Approach 2 alike.

### RL-376 — 2026-11-24 — child×child relation: focused test before stage 1 approved
Owner: "I approve the focused test before stage 1". W (psych_trial_v3): 97,850 × 97,850, 312,582 symmetric ties, values
0.40–1.00 (median 0.49; idf-weighted Jaccard, τ 0.4, ≥ 5 similar hyperedges each). Design round next.

### RL-377 — 2026-11-24 — child×child focused test: design decided (owner); implementation starts
Owner: "For the rest I agree"; "Include the combined arm; your strength matching is fine" (design doc 2026-11-24):
full / ties-only relation × strengths matched to r 0.3 / 1, plus full (r 0.3) + regulariser r 0.3; approach 1, K 5 and
13, 5 groups × 10 seeds — 500 fits; decision rule fixed before results.

### RL-378 — 2026-11-24 — child×child focused test implemented; job prepared
Code: `data.RELATIONS["child_child"]` (W_child_child, semantic, diagonal masked) and `fit_data(child_child={"mode":
"full"|"ties", "weight": w})` — Frobenius-scaled, no hidden cells, own weight on top of the decided weights, not combined
with mass weights; `loss.relation_loss` ties-only form (only tie cells: KL Σ_ties [x log x − x − x log x̂ + x̂], squared
error Σ_ties (x − x̂)²) — both forms checked against a dense brute force (difference ≤ 1e-12); `init.initialise` draws the
new core from its own generator so the other relations' starts equal those of runs without it; `measures.domain_presence`
keeps the decided semantic summary (child×article, child×parent); coverage and per-entity sums use tie cells only for
the ties-only relation; `run_fit`, `align.fit_rds`, `aggregate._rds_of` pass the arm key `child_child`. **Strength
matching** (`fit/cc_strength.py`, pass-1 λ = 0 fits, approach 1, group 1, seeds 1–3, core fitted with memberships held
fixed): data loss K 5 1,552.8 / K 13 1,382.8; relation loss full 5,648.8 / 5,621.5, ties-only 1,065.6 / 1,047.5 (seed spread
≤ 0.2 % / 0.9 %); weights full 0.082 (r 0.3) / 0.275 (r 1) at K 5, 0.074 / 0.246 at K 13; ties-only 0.437 / 1.457 and 0.396
/ 1.320. `plan.cc_test` → `slurm/jobs_cc_test.jsonl` (500 jobs, stage cc_test). `fit/cc_test_analysis.py`: measurements and the
decision rule fixed before results (RL-377), against the regulariser at r* 0.3 (pass 3); companion stability measurements
(centred agreement; information-weighted Track A), chance-adjusted. Smoke test (3 fits, 30 epochs): weights as intended,
alignment and aggregation run, all measurements run on relation fits; reference task (regulariser r 0.3, K 5, group 1): 61 s,
centred agreement 0.648 vs Track A 0.584. `slurm/cc_test.sh` (63 tasks × 8, ≈ 400 CPU-h) + chained post-processing.

### RL-379 — 2026-11-24 — Sufficient members read (job finished); rule kept as decided (owner); item (l) closed
`fit/results/stage0/sufficient_members.{json,log}` (750 fits). Main setting (articles not counted, q 0.3, k 2.5):
communities lacking sufficient members per cell (mean ± SE over groups) 0 to 0.24 (study B approach 1 K 5: articles 0.200
± 0, semantic / child 0.04); study A: child 0.077–0.125 at K 8–20, approach 1 K 8 also semantic 0.125 (diffuse);
social never. No community-fit has zero members (0 of 7,600); flagged ones have hundreds to thousands of members (~40 % of
the cell median). Sensitivity: k 2 raises shares by ≤ 0.1; q 0.2 / 0.4 / 0.5 by ≤ 0.1; articles counted as social: no
change. Owner: "I approve option (a), keep the rule as decided".

### RL-380 — 2026-11-24 — Membership-weighted tie mass added as a reported measurement (owner)
Owner: "Yes, please add it as a reported reading". `fit/sufficient_members.py`: per community and domain / facet, the share
of the observed tie weight carried by its members, Σ_i p_ik w_i ÷ Σ_i w_i (w_i = the covered entity's visible tie weight,
Σ_r w_r × tie value after Frobenius scaling), × K (1 = fair share); per cell: quantiles, shares below 0.5 and 0.1,
Spearman correlation with relative presence and mean absolute gap (mean ± SE over groups). No threshold, no role in any
check. Test (study A approach 1 K 8 r 0.3, group 1, 3 seeds): relative member mass 0.71–1.30 (semantic), 0.52–1.35
(social); Spearman with presence 0.94 / 0.87, articles 0.63. Full re-read: rerun `slurm/sufficient_members.sh` (earlier
log kept as `sufficient_members_v1.log`).

### RL-381 — 2026-11-24 — Stage-1 counting fraction 0.2 decided; stricter fractions for discrimination
Owner (design doc 2026-11-24). Stage-0 distribution as in the report (T1 the only failing check; scattered vs systematic
clusters). `aggregate.FRACTIONS` now (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.5); the acting fraction stays 0.2.

### RL-382 — 2026-11-24 — Stage 1 in both studies, B after A (owner)
Owner: "I agree with your recomendation" (option b; design doc 2026-11-24). Cost estimate from measured pass-3 fit times
(median hours per fit, approach 1 / 2: K 3 0.10 / 0.08, K 5 0.15 / 0.12, K 8 0.29 / 0.21, K 13 0.78 / 0.52, K 20 1.53 /
1.08 in A; B slightly higher): 6 journal arms × 2 approaches × 5 K at 10 groups × 10 seeds ≈ 2,900 CPU-h (A), 3,200 (B).

### RL-383 — 2026-11-24 — Stage 1: 10 hold-out groups × 5 seeds (owner)
Owner: "I approve 10 groups * 5 seeds as you proposed" (design doc 2026-11-24). ≈ 1,450 CPU-h (A) + 1,600 (B) for the
journal arms at 5 coarse K. δ to be redefined with the restated D1-M1 (stage-1 point 4).

### RL-384 — 2026-11-25 — δ of D1-M1 to come from between-group variation (owner agreed); exact form at point 4

### RL-385 — 2026-11-25 — Stage 1 K grid: all five coarse K, both approaches and studies (owner)

### RL-386 — 2026-11-25 — D1-M1: score (semantic-equal existence) and value (reported) decided (owner); Δ and δ under discussion

### RL-387 — 2026-11-25 — D1-M1: Δ convention decided; δ definition left open for the owner

### RL-388 — 2026-11-25 — Sufficient-members rerun with member-mass measurement finished (job 25292163); earlier measurements reproduced identically; child×child test 390 / 500 fits done

### RL-389 — 2026-11-25 — D1-M1 δ decided: 10 % of J1's semantic gain, hold-out half-split margin reported (owner); D1 pre-registration §8 added

### RL-390 — 2026-11-25 — child×child focused test finished: 500 / 500 fits converged, 0 errors; post-processing done (cc_test.{json,log}); not yet read

### RL-391 — 2026-11-25 — child×child focused test read: the regulariser stays (decision rule fixed before results)
Approach 1, K 5 and 13, 5 groups × 10 seeds; differences = arm − regulariser at r* 0.3, paired by group, mean ± SE over
groups. **Decision rule (RL-377): no arm replaces the regulariser at either K** — every arm is less flat (criterion ii
met) but fails (i) child×article gain and, except the combined arm at K 5, (iii) centred stability. child×article gain
over the degree-only reference (regulariser r 0.3: 0.0348 K 5, 0.0274 K 13; r 0: 0.0228 / 0.0243): full relation m0.3
0.0242 / 0.0253 (−0.0106 ± 0.0034 / −0.0021 ± 0.0015), m1 0.0126 / 0.0144; ties-only −0.004 (below the degree-only
reference) / 0.0210–0.0225; combined 0.0264 / 0.0249 (−0.0084 ± 0.0032 / −0.0025 ± 0.0018). Flatness (median effective
communities of W-tied child hyperedges; regulariser 2.35 / 2.94): full 1.24–1.38 / 1.74–1.76, ties-only 1.00 / 1.06–1.08,
combined 1.67 / 1.89. Centred stability (regulariser 0.658 / 0.416): full −0.029 ± 0.003 / −0.069 ± 0.004; combined
+0.012 ± 0.003 (K 5) / −0.045 ± 0.005 (K 13); ties-only −0.07 to −0.11. **child×article requirement T1 at K 13: fails in
72–92 % of relation-arm fits** (0 % for the regulariser); ties-only at K 13 also 0.6–0.7 mono-domain communities per fit.
Idea coherence of article groupings at K 13 −0.04 to −0.06 (≈ −30 %). Semantic pull share +0.025 to +0.13.

### RL-392 — 2026-11-25 — Terminology fix: "neighbour" (banned in GLOSSARY) replaced in records since RL-339 (owner)
Owner: "neighbour may be misleading, given this matrix represents the similarity of child hyperedges rather than their
coexistence/neighbourhood under the same parental hyperedge". Replaced by "hyperedges with a non-zero similarity in W" /
"W-tie cells" (design doc, RUN_LOG, FINDINGS §33, data.py comment); FINDINGS §33 article "neighbourhood" rephrased.

### RL-393 — 2026-11-25 — Regulariser kept over the child×child relation (owner); FINDINGS §34 written

### RL-394 — 2026-11-25 — D1-M2 restated (articles primary; co-membership reported; permutation test) — owner

### RL-395 — 2026-11-25 — D1-M2: minimum size 5 % (10 % reported), Track A on articles decides (owner)

### RL-396 — 2026-11-25 — D1-M3 restated for KL: c_r = deviance explained vs degree-only; realised share = share of weighted loss reduction; flag unchanged (owner)
Owner: "I approve i, ii and iii; record the finding too". (i) c_r = 1 − L_r(fit) ÷ L_r(ref), L = generalised KL on the
fitted cells (unweighted), ref = degree-only reference (tie weights, row total × column total ÷ grand total of visible tie
values); form of the KL-based R² (Cameron & Windmeijer 1997, J. Econometrics 77:329–342; they use an intercept-only null,
the degree-only reference is our substitution). (ii) realised share s_r = w_r ΔL_r ÷ Σ_q w_q ΔL_q, ΔL = L(ref) − L(fit) —
the direct translation of the pre-registered w_r c_r ÷ Σ w c (identical under squared error with ‖X‖² = 1 and a zero
reference); the mass-free w_r c_r form rejected (ignores each matrix's loss size; breaks with negative c). (iii) flag
"journal-dominated" unchanged (journal s ≥ semantic-domain s); reported beside: c_r per matrix, pull share p_r = w_r
L_r(ref) ÷ Σ w L(ref), journal ratio s/p (= c_journal ÷ pull-weighted mean c). Illustration on saved stage-0 pass-3
fits (main setting = arm J2), study A, groups 1–5 × seeds 1–3 (`fit/d1m3_kl_check.py` →
`fit/results/stage0/d1m3_kl_check.json`; reference converged; closed form within 0.1 % of the exact masked rank-1 KL
optimum); SE over groups ≤ 0.002. c (child×parent / child×article / social 1 / social 2 / journal): approach 1 K 5
0.091 / 0.110 / 0.111 / 0.158 / 0.044, K 13 0.160 / 0.210 / 0.216 / 0.269 / 0.121; approach 2 K 5 0.092 / 0.109 / 0.091
/ −0.150 / 0.044, K 13 (r 1) 0.138 / 0.164 / 0.186 / −0.027 / 0.115 (social = author×article, author×affiliation |
article×affiliation, article×article). Journal s 0.9 / 1.3 % (approach 1 K 5 / 13), 1.0 / 1.7 % (approach 2) vs semantic
s 80.8 / 80.6 % and 98.0 / 93.4 %; journal p 2.0 / 2.2 %, semantic p 84.1 / 91.9 %; journal s/p 0.45–0.77 (harder than
average to fit). The pre-registered concern (journals 64–70 % of the pull under squared error) does not hold under KL;
the flag is ≈ 50–100× from firing in J2 and the other arms weaken the journal matrix further. Finding (FINDINGS §35): in
approach 2 the shared communities reproduce article×article worse than its degree-only reference.

### RL-397 — 2026-11-26 — D1-M4 arm comparison: within-group permutation test; Holm across the five arms (also D1-M2); 10 groups × 5 seeds confirmed (owner)
Owner: "I approve the within group permitation test" (2026-11-25); "I approve using the holm's method"; "I approve having
5 seeds 10 hold out groups as you proposed". D1-M4 "Jx has more journal-shaped communities than J1": per hold-out group
the 10 fits (5 J1, 5 Jx); Δ̄ = mean over the 10 groups of (mean C over Jx's fits − mean C over J1's fits), C = journal-
shaped communities per fit (community-level test unchanged: 999 shuffles, p_k < 0.05 and j_k ≥ 0.25); null by
reshuffling arm labels within groups, one-sided. Multiplicity across the five arms (J2, J3a, J3b, J4, J5 vs J1, per
approach and K): Holm on the pairwise permutation p-values, as proposed for both D1-M4 and D1-M2, with 9,999 label
shuffles for these arm tests (p near 0.01 needs it; no refitting); uncorrected verdicts reported. No correction across
M2 and M4 (the journal problem needs both; intersection-union, Berger 1982 — reference to verify). Minimum size of Δ̄:
open (owner questioned 0.5 as lenient). Stage-0 measurement (J2 setting, study A, groups 1–5 × seeds 1–5): journal-shaped C
= 0 in every fit at K 5 and 13 (largest j_k 0.185–0.249); journal-associated 1.68–4.44 per fit (seed SD 0.4–1.4).

### RL-398 — 2026-11-26 — D1-M4 noise check at K 20 on saved stage-0 fits (owner: "Yes, please run the K 20 check first")
Journal-shaped communities per fit (community test as decided: covered articles with a journal, journals ≥ 2 articles,
999 shuffles, p_k < 0.05 and j_k ≥ 0.25), stage-0 pass-3 fits, main setting (= J2), study A, K 20, r 1.0, groups 1–5 ×
seeds 1–10 (`fit/d1m4_check.py --k20` → `fit/results/stage0/d1m4_check_K20.json`; K 5/13 run of RL-397 →
`d1m4_check_K5_K13.json`). Approach 1: counts 0/1/2/3 in 10/30/9/1 of 50 fits, mean 1.02 (80 % of fits ≥ 1), seed SD
0.69, group means 0.8–1.2, between-group variance ≈ 0 (estimate −0.016); largest j_k 0.533. Approach 2: 0/1/2 in 29/17/4,
mean 0.50 (42 % ≥ 1), seed SD 0.64, group means 0.2–0.8, between-group variance ≈ 0.009; largest j_k 0.352. No singleton-
journal communities. Journal-associated 3.9 / 6.1 per fit. Interpretation: the count's noise is seed noise (the hold-out draw adds
little), variance ≈ 0.5–0.8 × mean. Detection limit of Δ̄ (90 % power, one-sided, 10 groups × 5 seeds) with this noise:
≈ 0.2 (Holm 0.01) / 0.14 (0.05) if J1 has no journal-shaped communities; ≈ 0.6 / 0.45 if J1 has 0.5 per fit; ≈ 0.75 /
0.6 if J1 has 1 per fit (J1's own count unknown).

### RL-399 — 2026-11-26 — D1-M4 minimum size DECIDED: 0.2 extra journal-shaped communities per fit (owner)
Owner: "I approve A at 0.2 with the readings you proposed". "Jx has more journal-shaped communities than J1" = the
within-group permutation test (Holm across the five arms, 9,999 label shuffles; RL-397) **and** observed Δ̄ ≥ 0.2 (extra
journal-shaped communities per fit, mean over 10 groups × 5 seeds). Reported beside: the verdict at 0.5; the mass measurement
(share of article membership in journal-shaped communities, Jx − J1); per K and arm, the detection limit of Δ̄ computed
from the stage-1 noise observed in J1 and Jx (so a "not more" at K 20 reads as "nothing large enough to detect"). Basis:
RL-398 (detection limit ≈ 0.2 if J1 has none; 0.45–0.8 if J1 has 0.5–1 per fit).

### RL-400 — 2026-11-26 — Why journal-shaped communities appear only at K 20 (J2, saved fits); journal-membership measurements added (free reporting)
Owner questioned the median community size (skew; a journal's membership is itself a distribution of article
distributions). Stage-0 pass-3, main setting (J2), study A, both approaches, groups 1–5 × seeds 1–3, K 5 / 13 / 20
(r* 0.3 / 0.3|1.0 / 1.0). Community size s_k = Σ_i m_ik ÷ N (covered articles with a journal): quantiles 0/10/50/90/100 %
K 5 0.11 / 0.14 / 0.19 / 0.30 / 0.32; K 13 0.02 / 0.04 / 0.06 / 0.14 / 0.19; K 20 0.01 / 0.02 / 0.035 / 0.11 / 0.16
(right-skewed; effective number of articles (Σ m)² ÷ Σ m² and member counts (m ≥ 0.3) ≈ s_k × N). Feasibility (a journal
with n_j ≥ 0.25 × the community's mass exists): every community at every K; feasible journals per community median 2 /
12 / 25. The 21 communities with j_k ≥ 0.25 (all K 20; Frontiers in Psychology 184, Scientific Reports 146, one 58-article
journal) are in the large tail (s_k median 0.12) and are mosaic, not blend: of the journal's articles, median 60 % are
members of the community (m ≥ 0.3), 34 % core (≥ 0.5), 17 % below 0.1; 87 % of the journal's contribution comes from its
member articles. **Accepted as free reporting (standing rule)** for D1-M4: community size as quantiles (not a median);
per journal-shaped community the distribution of its journal's articles' memberships in it (shares ≥ 0.3 / ≥ 0.5 / < 0.1;
share of the contribution from member articles — mosaic vs blend).
*[2026-11-26, correction to RL-400 after plotting the distributions (provisional figures, not in git): the 21 communities
are not clean "mosaics". In the large ones (Frontiers in Psychology 184 articles, Scientific Reports 146) the journal's
articles spread over the whole range of membership (medians 0.24–0.51, from ≈ 0 to 1): a graded concentration, not a block
plus the rest. Two small Scientific Reports communities (s_k 0.019 / 0.039, approach 1) are mosaics (most articles ≈ 0, a
few ≈ 1). Other journals involved (approach 2): Frontiers in Robotics and AI (58), PLoS One (77). The summary shares
(60 % members, 87 % contribution from members) stand; "mosaic vs blend" is a continuum, read from the distribution.]*

### RL-401 — 2026-11-26 — D1 decision rule: update U4 approved (owner); U1–U3 under discussion
Owner: "U4 approve" — Holm per approach and candidate K across the five arms; no further correction across K (the K are
pooled by the across-K rule). U1 (references to restated M1–M4) explanation asked; U2 (journal problem across K) owner
prefers to measure separately the share of candidate K with a problem and the exact K, and to specify what makes a single
K problematic; U3 (attribution of the realised share to article×journal) explanation asked. Rule to be decided after
these (U5).

### RL-402 — 2026-11-26 — D1 decision rule DECIDED (owner: "U1 confirmed; U2 report both readings, at least half; U3 clear")
Per approach: (1) exclude arms classified misleads (restated D1-M1); (2) journal problem = at a candidate K, D1-M4 "more"
(permutation test + Holm + Δ̄ ≥ 0.2) and D1-M2 "changed" (permutation test + Holm + drop ≥ 5 %, Track A articles); an
arm is excluded if it has a journal problem at **at least half** of its candidate K; reported: the share of candidate K
with a problem and the exact K, and within each K the share of Jx fits with more journal-shaped communities than J1's
mean in the same group and the number of the 10 hold-out groups showing the problem (Δ_g ≥ 0.2 and drop ≥ 5 %), reported
only; D1-M3 flag reported beside, never acting alone; (3) among the remaining arms: if any adds information, the best
held-out score (arms within δ of the best tied → J2 if among them, else the highest s_journal averaged over the
candidate K); if none, J2 if it remains, else the remaining arm with the highest s_journal; (4) only J1 left → J* = J1,
journals profiled after the fit; (5) owner decides after the text check. U1: references point to the restated M1–M4.
U3: realised share = where the fit is achieved (exact additive split of the weighted loss reduction by matrix), not
which matrix shaped the communities (that is D1-M2). U4 (RL-401): Holm per approach and candidate K. Re-check after
stage 2 (J1, J*, runner-up at the final K₁, K₂) unchanged.

### RL-403 — 2026-11-26 — Stage-1 point 6: robustness arms placed and sized (owner)
Owner: "P1, P2, P3, P4, P6 approve; p5 approve unless prior studies to not compell us that 0.65 is strictly
inferior/superior". P1: both arms in study A; study B only if A's arm changes a conclusion. P2: social log-damping arm at
J2 only (not at J*: J4/J5 already down-weight large journals). P3: 0.65 arm (semantic share of the KL pull, mass weights
+ semantic_pull 0.65) at J1 and J2. P4: all five coarse K. P6: λ_child in the 0.65 arm = W1's absolute value (r* × W1
basis, as the weight-curve fits behind FINDINGS §33); the term's share of the total loss reported. P5 (conditional): the
0.65 arm in stage 3 at J*, K₁, K₂, both approaches (matched approach comparison), reusing stage-1 cells where possible —
runs unless stage 1 shows 0.65 strictly inferior or superior to W1 (operational definition to confirm). Measurements (as
proposed): vs the same approach / journal arm / K at W1 undamped — held-out semantic existence class (D1-M1 machinery),
memberships changed (D1-M2 test, 5 % / 10 %), one-SE K band, D1 contrast J2 vs J1 at 0.65, community measurements (idea /
people coherence, journal-shaped communities, entity-total diagnostic for damping); reported, never automatic; an arm
moving the K band or memberships (≥ 5 %) at a candidate K goes to the owner before stage 2 and triggers study B. Size,
study A: damping 500 fits (≈ 240 CPU-h), 0.65 1,000 (≈ 480), stage 3 ≤ 200 (≤ ≈ 100); stage 1 study A 4,500 fits.
`plans/ticket107_layer2/test_architecture.py/.txt` updated (stage 1 now counted at 10 groups × 5 seeds, study A).

### RL-404 — 2026-11-26 — Stage-3 0.65 arm: "strictly inferior / superior" = dominance (owner)
Owner: "I agree with the dominance definition of strictly". 0.65 is strictly inferior if J2 at 0.65 vs J2 at W1 is
classed "misleads" (D1-M1 machinery, semantic held-out existence) at the majority of candidate K **and** no social
measurement improves beyond 1 SE over hold-out groups (the approach's affiliation relation: within-class AP minus the
degree-only reference; people coherence, FINDINGS §33); strictly superior is the mirror (adds information and no social
measurement worse beyond 1 SE). Otherwise the stage-3 0.65 arm runs (expected from stage 0: semantic worse, social better).

### RL-405 — 2026-11-26 — Check W4 (swap with the word-similarity term on): design approved, job ready (owner)
Owner: "I approve the 70 fits and the paired criterion". Difference-in-differences per cell (approach, K, chosen r):
[excess p 1 − p 0] term on − [same] term off, paired by seed (same seed = same swap permutation and same start; the term
switches on after the 300-epoch warm-up, so twins are identical for 300 epochs). Swap measurement = model co-membership
excess of article pairs sharing a social entity (RL-338). Cells: (1, 5, 0.3), (2, 5, 0.3), (1, 13, 0.3), (2, 13, 1.0),
(1, 20, 1.0); study A, W1, settings as pass 3, hold-out group 1, seeds 1–10. Existing corners reused: p 0 = pass 3 (r 0,
r*); term-on p 1 from the weight curve (K 5 r 0.3) and the weight check (approach 2 K 13 r 1.0). The bare swap of RL-248
(older start, older code) is not used for W4 (settings compared: start without diagonal social cores / off-diagonal 0.1;
data, init and swap code older; swap permutation identical). Criterion: flatness f_s = −sign(R̄_off)(R_on,s − R_off,s);
W4 flag if mean f > 2 SE over seeds on the people entity (approach 1 author, approach 2 co-author tie); "not testable" if
|R̄_off| ≤ 2 SE; journals, organisations and the data excess at p 1 (swap check) reported. Job: `plan.w4_swap` →
`fit/slurm/jobs_w4_swap.jsonl` (70 fits; settings identical to the pass-3 twins except stage and swap), `slurm/w4_swap.sh`
(9 tasks × 8 fits, 12 h) + `submit_w4_swap_post.sh` → `fit/w4_swap_analysis.py` → `fit/results/stage0/w4_swap.{json,log}`.
Checks: inventory of existing corners matches the design (missing exactly the 70); smoke fit (approach 1 K 13 r 0.3,
330 epochs) ran with the swap applied (99.86 % moved) and the term on; analysis code path run on one cell with stand-in
fits, which caught and fixed a sign error in the flatness (unit-checked on four cases). ≈ 55 CPU-h. Not yet submitted.

### RL-406 — 2026-11-26 — Check W4 swap submitted (owner; job id not given)
Owner: "I have submitted w4". 70 fits in 9 tasks; expected ≈ 2 h wall once tasks start (K 20 fits ≈ 1.5–1.8 h, swap fits ≈ 10 % slower than their twins), then the analysis (≈ 0.5 h).

### RL-407 — 2026-11-26 — λ text check deferred (owner); stage-1 jobs (study A) built and smoke-tested; J4 / J5 under KL open
Owner: "I agree to defer the text check; start building stage-1 jobs". (1) The optional text check on W-tied hyperedges
is deferred to after stage 2, together with the idea- vs people-led text check (RL-370); exception: if W4 flags a K, it
runs at that K. (2) `plan.stage1("A")` → `fit/slurm/jobs_stage1.jsonl`: 9 arms (J1, J2, J3a, J3b, J4, J5, J2 + log-damping,
J1 / J2 at semantic share 0.65) × 2 approaches × K 3, 5, 8, 13, 20 × hold-out groups 1–10 × seeds 1–5 = 4,500 fits;
λ_child = r*(approach, K) × study A's pass-1 basis (approach 1 r* 0.3 / 0.3 / 0.45 / 0.3 / 1.0, approach 2 0.3 / 0.3 /
0.3 / 1.0 / 1.0), shared by every arm at a K; settings as pass 3 (J2 jobs identical to their pass-3 twins except stage and
the arm label "j"). `slurm/stage1.sh` (563 tasks × 8 fits, 12 h) + `submit_stage1_post.sh` (alignment, aggregation);
≈ 2,200 CPU-h of fitting. (3) J4 / J5 were not implemented: `data.journal_values` (fit_data journal_form "idf" /
"sqrt_n" / "inv_n", journal_mass "restore" / "frobenius"; plumbed through run_fit, align, aggregate; test
`fit/tests/test_journal_forms.py` passes, damping test passes). Under KL a journal's pull is the sum of its tie values:
J2 binary 46.17 (visible mass after Frobenius scaling); Frobenius only: J4 idf 44.66 (−3 %), J5 1/√n_j 35.00 (−24 %),
1/n_j 24.51 (−47 %); per-journal totals (largest journal, 184 articles, vs a 2-article journal) J2 3.99 vs 0.043, J5
1/√n_j 1.38 vs 0.14 (restored), 1/n_j equal (0.273 each, restored). Job list currently uses mass "restore" and J5 =
1/n_j — **owner's choice pending**; regenerated if chosen otherwise. Smoke test (K 3, 330 epochs, hold-out group 8):
J1, J3b, J4, J5, J2 + log-damping, J1 at 0.65 — correct relations and weights, finite losses, held-out scores computed.
Not submitted; D1 analysis code to be written before results are read.

### RL-408 — 2026-11-26 — J4 / J5 under KL decided (owner): journal mass restored, J5 = 1/n_j

Owner: "I approve mass restoration and J5 as 1/n_j". (i) J4 (idf ln(N/(n_j+1))+1) and J5 rescale the article×journal
matrix so its total visible tie value equals J2's (46.17), as decided for the log-damping arm: the arms vary only the
spread of journal weight across journals, not its total (J3a/J3b vary the total). (ii) J5 per-tie value 1/n_j, one-article
journals' ties missing: each journal of ≥ 2 articles carries total 0.273 (largest journal, 184 articles, vs a 2-article
journal: J2 3.99 vs 0.043; J4 2.49 vs 0.060; J5 0.273 vs 0.273). `plan.J45` already used these forms, so
`fit/slurm/jobs_stage1.jsonl` (4,500 fits, study A) stands unchanged. Submission still waits for the W4 result (a W4 flag
would change λ at the flagged K). Design doc 2026-11-26 entry; M1_PROGRESS; ROLLING_NOTES.

### RL-409 — 2026-11-26 — D1 analysis code written and tested (owner: "Yes, please start writing the D1 analysis code"); no stage-1 result read

`fit/d1_analysis.py` implements the decided D1 analysis of stage 1 (pre-registration §8; RL-394–404): candidate K (union
of the six journal arms' one-SE bands of the decided held-out score); D1-M1 (semantic-equal existence, Δ_g = Jx − J1, δ =
10 % of J1's gain over the degree-only reference; Dunnett-type simultaneous intervals with each comparison's own SE and the
estimated correlation of the arms' Δ_g, multivariate t, 200,000 draws; uncorrected intervals, classes at 5 % / 20 %,
half-split margin and value classes reported; majority over candidate K); D1-M2 (Track A on covered articles, chance-
adjusted, within-group label permutation enumerated per group, 9,999 combinations, Holm over the five arms, drop ≥ 5 %,
10 % reported; Track B, model-level tracks and co-membership R2 reported); D1-M3 (c_r, s_r, p_r against the tie-weight
reference, flag); D1-M4 (999 journal-label shuffles per fit; Δ̄ permutation test, Holm, Δ̄ ≥ 0.2, 0.5 reported; mass
measurement, detection limit, community size quantiles, journal-membership measurements of journal-shaped communities); decision
rule (RL-402); robustness measurements (RL-403/404: log-damping vs J2, 0.65 vs W1 at J1 / J2, the J2-vs-J1 contrast at 0.65,
social measurements, dominance of 0.65, flags to the owner). Tests: `fit/tests/test_d1_analysis.py` (12 known-answer tests:
Holm, Dunnett critical value 3.06 at 9 df and correlation 0.5 as in pre-registration §6, classes, majority, half-splits,
both permutation tests, band, loss shares, journal-shaped test, decision rule incl. "at least half") — all pass. Code-path
test on saved stage-0 pass-3 fits with stand-in labels (r 0 / 0.3 / 1.0 as J1 / J2 / J3a; approach 1, K 5, groups 1–3 ×
seeds 1–5): runs end to end in 254 s; journal realised share 0.9–1.1 % (as RL-396). Profiling a K 20 unit: co-membership
was 54 % of the time → computed for articles only (identical values, max difference 0). `swap_link_measure.one` takes the
caller's relation data and skips the journal measurement when the arm has no journal matrix (W4 analysis unchanged).
Job: `bash fit/slurm/d1_analysis.sh` (STUDY=B for study B) after stage 1, 16 workers, est. ≈ 8–10 CPU-h.
**Implementation choices put to the owner (not decided):** (a) one article set per (approach, K, group) for D1-M2 and
D1-M4 — covered (≥ 0.5) on average over every arm's fits of that unit, so all arms are compared on the same articles;
(b) Track matching on the facets both arms share (the journal facet excluded throughout, since J1 lacks it); (c) step 3
"best held-out score" = mean Δ over the candidate K, "tied" = within the mean δ over the candidate K; (d) robustness
measurements use single comparisons (no Dunnett / Holm), δ = 10 % of the reference arm's gain. Not yet in the script: idea
coherence and the entity-total diagnostic of the damping arm (RL-403 community measurements), the stage-2 re-check, the
text-check material.


### RL-410 — 2026-11-26 — D1 analysis: article set per comparison; journal excluded from matching (owner: "a) i think per cpmparision is a more principled approach b) ok")
(a) D1-M2 and D1-M4 use one article set **per comparison** (A, B) and (approach, K, hold-out group): articles covered
(coverage ≥ 0.5, RL-345) on average over the 10 fits of A and B only (5 seeds each). Consequence: J1's journal-shaped count
is computed afresh on each comparison's set, so J1's count can differ between J1-vs-J2 and J1-vs-J4; each M4 result now
reports both arms' measurements on its own set and the covered-article count per group. Applies to the robustness pairs too
(reference arm + robustness arm). (b) Communities of two fits are matched on the facets all arms share, with the journal
facet excluded in every comparison, including those where both arms have it (J2 vs J2 log-damping, the 0.65 pairs) — now
explicit in the code (`common` minus "journal"), not a by-product of J1 lacking the facet. Code: `fit/d1_analysis.py`
(`FAMILIES`, per-comparison block in `unit`, `m2_test` / `m4_test` / `m4_arm_summary` read `units[..]["fam"][A|B]`).
Checks: 12 known-answer tests pass; stand-in run (as RL-409) 153 s, measurements unchanged (J2: M1 Δ +0.0040 ± 0.0047
inconclusive; M2 drop 9.5 %, changed; M4 0 vs 0; all 2,136 articles covered in both comparisons at K 5). Cost: per unit
≈ 405 fit pairs (was ≈ 315) and 90 per-fit journal tests (was 45); job estimate ≈ 11–14 CPU-h, still < 1 h on 16 workers.
(c) and (d) still open: owner asked for an explanation of Δ / δ and of averaging over candidate K (c), and whether the
robustness measurements need a multiple-comparison correction and how robustness and reference arms are defined (d).

### RL-411 — 2026-11-26 — D1 robustness measurements: Holm across the three pairs' D1-M2 tests (owner: "I approve your proposal for the robustness section")
Robustness pair = robustness arm vs its reference arm (same approach, K, hold-out groups, seeds; one setting changed):
J2_logdamp vs J2, J1_s065 vs J1, J2_s065 vs J2; the contrast J2_s065 vs J1_s065 is reported only. "Memberships changed"
in the flag to the owner (which triggers study B) = Holm-adjusted p < 0.05 across the three pairs per approach and
candidate K, and drop ≥ 5 % (10 % reported); the uncorrected flag reported beside. Reason: the flag fires if any of
≈ 3 pairs × candidate K tests fires; uncorrected, independent and with no real change, P(≥ 1 false flag) at 9 tests =
1 − 0.95⁹ = 37 %. Unchanged and uncorrected: D1-M1 class per pair (single comparison, t interval, δ = 10 % of the
reference arm's gain), dominance (RL-404; one comparison per K, the 1-SE social measurements err towards running the 0.65 arm),
the contrast pair, "band moved" (not a test). Code: `fit/d1_analysis.py` (`summarise`: Holm over the pairs' M2 p;
`robustness_summary` reports corrected and uncorrected per K). 12 known-answer tests pass.
Step 3 (c) still open: owner asked whether C3 is strictly better than C2 and whether the selection bias of C3 can be removed;
simulation (scratch, not committed) compares C2 / C3 / C4 (all-pairs, sign-flip max-|t|).

### RL-412 — 2026-11-26 — D1 decision rule step 3: C4 (owner: "I approve C4")
Step 3 when two or more remaining arms add information: no "best" arm is picked first. Per candidate K, every pair of
those arms is compared, paired by hold-out group (difference of the per-group semantic held-out scores, each the mean over
5 seeds); intervals are simultaneous over all pairs, critical value = 95th percentile of the largest |t| over pairs under
sign flips of the centred per-group differences (all 1,024 patterns at 10 groups; Westfall & Young 1993 max-T). An arm is
out at that K if some arm is clearly better (interval > 0 and mean gap ≥ δ_K, δ_K = 10 % of J1's gain at that K); out
overall if out at the majority (> half) of the candidate K. One arm left → J*; several → J2 if among them, else the
highest s_journal averaged over the candidate K; all out → all tied. One arm adds information → that arm. Replaces the
implemented C1 (mean Δ over candidate K, ties within the mean δ). Reasons (simulation, one K, 10 groups, δ = 1 SE,
2,000 runs per row; `plans/ticket107_layer2/d1_step3_rules_sim.{py,txt}`): with all arms equal, P(some arm wrongly
dropped) — point-estimate rule C2 0.57 (3 arms) / 0.86 (5 arms); pick-the-best-then-Dunnett C3 0.07 / 0.11 (selection
bias); C4 0.045 / 0.045. Price: with one arm truly better by 4 SE, P(only it left) C4 0.73 / 0.30 vs C3 0.81 / 0.57;
2 arms: C3 = C4. Hsu's multiple comparisons with the best (Hsu 1981, Ann. Statist. 9:1026–1034) noted as the sharper
alternative, not used (assumes a common variance). Code: `fit/d1_analysis.py` (`clearly_worse_all_pairs`; summarise
stores per-group Δ_g as `M1_groups`; `decide` reports `step3_C4`). Tests: 13 known-answer tests pass (new: C4 cases;
decide picks the clearly better arm over a higher-s_journal one). Stand-in run (as RL-409/410) 290 s, measurements unchanged.

### RL-413 — 2026-11-26 — Check W4 finished: no flag in any cell; stage-1 λ unchanged
All 70 fits converged and were analysed (`fit/results/stage0/w4_swap.{json,log}`). Deciding entity (approach 1 author,
approach 2 co-author tie), flatness f = −sign(R̄_off)(R_on − R_off), mean ± SE over 10 paired seeds:
A1 K5 r 0.3 −0.041 ± 0.005 (testable; term-on response stronger, relative fall 33 % vs 16 %); A2 K5 r 0.3 −0.002 ± 0.007
(testable; no difference); A1 K13 r 0.3 −0.013 ± 0.006 (testable); A2 K13 r 1 −0.004 ± 0.008 (not testable: |R̄_off|
≤ 2 SE); A1 K20 r 1 −0.023 ± 0.007 (not testable; term-on response −0.024 ± 0.009, relative fall 17 % vs 2 % off).
W4 flag (f > 2 SE) in no cell: the term does not flatten the response to the swap anywhere it can be tested; where
negative, the term-on model responds more. Swap check: data excess author / co-author pairs 0.0087 at p 0 → 0.0004 /
0.0021 at p 1. Observation, reported: in approach 2 the model's co-author excess falls only 5 % after the swap with and
without the term. Journals: flatness negative (−13 to −15 SE at K5), not deciding. Consequence (RL-405): no r limit,
stage-1 job list stands; next: owner submits `bash fit/slurm/stage1.sh`.

### RL-414 — 2026-11-26 — Stage 1 (study A) submitted (owner: "I submitted stage 1"; job id not given)
`bash fit/slurm/stage1.sh`: 4,500 fits (journal arms 3,000, log-damping 500, semantic share 0.65 at J1 / J2 1,000; 10
hold-out groups × 5 seeds; coarse K 3 / 5 / 8 / 13 / 20; λ as RL-330, unchanged after W4, RL-413). Next: when finished,
`bash fit/slurm/d1_analysis.sh`.

### RL-415 — 2026-11-26 — W4 corner levels (reporting extra; saved fits only, no new fits)
Owner asked for a fuller measurement of W4 and of the two not-testable cells. `fit/w4_corner_levels.py` →
`fit/results/stage0/w4_corner_levels.json`: per cell and entity the mean ± SE over the 10 paired seeds of the model's
co-membership excess (pairs sharing the entity minus all pairs) at term off / on × p 0 / 1, on − off at p 0 and p 1, the
share surviving the swap, the excess ÷ all-pairs mean co-membership, and the W-aware data link. Deciding entity:
share of the model excess surviving the swap, term off / on — A1 K5 0.84 / 0.67, A1 K13 0.86 / 0.80, A1 K20 0.98 / 0.83,
A2 K5 0.95 / 0.95, A2 K13 0.95 / 0.95, while the data link (Jaccard of child-hyperedge sets, excess over all pairs
0.0087 = 1.9× the all-pairs mean 0.0097; W-aware 0.0218) falls 96 % (authors) / 76 % (co-author ties). Term on − off
at p 1 (after the swap): A1 +0.018 ± 0.005 / +0.021 ± 0.005 / +0.021 ± 0.007 (K 5 / 13 / 20), A2 +0.045 ± 0.007 /
+0.050 ± 0.006; scale-free (÷ all-pairs mean) A1 +0.062 ± 0.024 / +0.094 ± 0.055 / +0.143 ± 0.082, A2 +0.112 ± 0.033 /
−0.115 ± 0.049. Interpretation given to the owner: the model's grouping of a person's articles is mostly reproduction of the
social ties, a minority content-led; the term increases the content-led part in approach 1 (opposite of the W4 concern)
and adds a content-independent amount in both approaches (approach 2 entirely), not caught by the flatness criterion.
Not a decision; options put to the owner.

### RL-416 — 2026-11-27 — W4 follow-up: same-author pairs also share journals and organisations (data only)
Owner asked whether journals or organisations could contribute to the term's content-independent addition (RL-415).
`m1/fit/w4_cochannel.py` (K 13, seed 1; the swap permutes each article's whole social bundle, so p 0 and p 1 give the
same shares): of the 1,107 same-author pairs, 15.4 % also share a journal (all article pairs 2.35 %) and 98.6 % share an
organisation through their authors in approach 1 (all pairs 0.80 %), 87.3 % share an article×organisation tie in
approach 2 (all pairs 0.63 %). So after the swap a same-author pair still shares, beyond chance, its journal and
organisations; the excess at p 1 includes reproducing those ties. From RL-415's file, term on − off at p 1, scale-free,
for pairs sharing a journal: A1 K13 +0.128 ± 0.036, A2 K13 +0.124 ± 0.012, A2 K5 +0.020 ± 0.005; sharing an
organisation: +0.025 to +0.093, all ≥ 4 SE; A1 K20 journal −0.33 ± 0.09. Interpretation given to the owner: valid channel; a
check separating concentration (H1) from rearrangement (H2, by channel) proposed, not run.

### RL-417 — 2026-11-27 — W4 follow-up: H1/H2 check, parts A–C (owner: "yes, build and run parts A–C"; saved fits only)
`m1/fit/w4_h1h2_check.py` → `m1/fit/results/stage0/w4_h1h2_check.{json,log}`; 5 W4 cells × 10 paired seeds × 4 fits,
12 processes, about 8 min. λ_child = word-similarity regulariser weight (child×child W), off = r 0. Deviation from the
proposal, reported to the owner: the first test showed λ_child RAISES per-article membership entropy (all cells, +0.07
to +0.15 nats; off 0.07–0.26) while the all-pairs mean co-membership rises, so a community-size counterfactual
("size": each community's mean membership set to the other fit's, matched by size rank) and both together ("both") were
added beside the decided entropy one ("conc"); the common-γ robustness measurement found no γ in any fit (all-pairs mean not
reachable by a power transform). Results after the swap (p 1), deciding entity, share of λ_child's addition, mean of
the two orders [95 % seed bootstrap]: conc A1 K5 −0.21, A1 K13 −0.12, A1 K20 −0.19, A2 K5 +0.12, A2 K13 −0.01; size
−0.13 [−0.66, 0.19] / 0.69 [0.44, 0.96] / 0.61 [0.40, 0.86] / 0.77 [0.43, 1.27] / 1.73 [1.38, 2.15]; both −0.29 /
0.51 [0.31, 0.71] / 0.43 [0.15, 0.57] / 0.45 [0.19, 0.79] / 1.22 [0.97, 1.49]; Σ_k (mean membership)² on − off
+0.006 to +0.015. Part B: content-side profiles' distinctiveness (mean total variation from the mean profile) falls
0.16–0.23 (−27 to −38 %, SE ≤ 0.0013) in every cell; article–content-side overlap falls 0.15–0.24 beyond the conc
counterfactual; author side (A1) −0.005 to −0.037, journal side +0.025 to +0.036 (A1), A2 co-author side +0.033 to
+0.042, organisation +0.008 to +0.012, journal +0.029 to +0.051. Part C (A1): the 15 % of author pairs also sharing a
journal hold 27 % [16, 59] / 31 % [21, 41] / 37 % [13, 54] of the addition (K 5/13/20; per pair 0.032–0.051 vs
0.015–0.017); A2: 7–18 %, per-pair addition similar in all subgroups (0.026–0.067). Same pattern at p 0. Interpretation given
to the owner; not a decision.

### RL-418 — 2026-11-27 — W4 follow-up: corrections to RL-417's reporting (no new results)
(1) RL-417's entropies are in nats (natural log); the project convention is bits: per-article entropy λ_child off
0.095–0.374 bits, on − off +0.10 to +0.22 bits. Shares in Part A are unit-free (entropies matched in either unit).
`fit/w4_h1h2_check.py` now reports bits. (2) "Community size" in RL-417 is renamed, owner 2026-11-27 ("I'd name it mean
or average article membership for community k"): m_k = Σ_i p_ik ÷ n, inequality Σ_k m_k²; GLOSSARY entry added. The
"size" counterfactual = the mean-article-membership counterfactual. (3) Owner agreed to a tie-weighted measurement
(weights = co-author tie values), with doubts about article pairs as the unit; unit to be settled before running.

### RL-419 — 2026-11-27 — Representation question (owner's point 2): data measurements, no fits
Owner: a direct author×semantics tie is "a huge assumption" (co-authored wording is negotiated; editors and reviewers
are latent); parent hyperedges are almost unique, and W exists to reduce child granularity. Data the W4 fits saw
(hold-out group 1, visible ties): 5.5 % of articles single-author, 19.4 % with ≤ 2 authors; of the 1,107 same-person
article pairs only 2 are both single-author (34 with both teams ≤ 2). 91.4 % of child hyperedges occur in one article;
median 24 child hyperedges per article. Same-person pairs share on average 4.3 child hyperedges vs 1.8 for all pairs
(68 % vs 51 % share at least one); exact Jaccard 0.0184 vs 0.0097 (1.89×); W-aware cosine 0.0458 vs 0.0240 (1.91×) —
W raises levels but not the relative same-person link. Interpretation given: the article-mediated representation is a
defensible choice (ideas as properties of collectively produced articles), an individual person–idea link is hardly
identifiable in this corpus; the author×child counterfactual fits are not recommended; parent-level check dropped.

### RL-420 — 2026-11-27 — W4 in three units, tie-weighted (owner: "making analysis with all 3 units")
`m1/fit/w4_units.py` → `fit/results/stage0/w4_units.{json,log}` (saved fits; rebuilt ties and person sets checked equal
to each fit's own data). Weights = co-author tie values, same in both approaches. Units: unweighted pairs (RL-415),
(a) tie-weighted pairs, (b) article level (each article's tie-weighted mean co-membership with its tied articles; 739
articles), (c) person level (mean co-membership among a person's articles; 793 persons with ≥ 2 articles). Decided W4
criterion: no flag in any cell or unit (flatness negative everywhere: λ_child on responds more to the swap). Testable:
tie-weighted and article level in all 5 cells (A1 K20 R_off −0.025 ± 0.006 / −0.024 ± 0.005; A2 K13 −0.009 ± 0.003 /
−0.011 ± 0.004); person level all but A1 K5 (−0.022 ± 0.013). λ_child's addition after the swap, as % of the λ_child-off
level: unweighted 13–22 %; tie-weighted A1 6 / 8 / 18 %, A2 3 / 3 %; article 6 / 7 / 21 %, 3 / 2 %; person 2 / 4 / 21 %,
2 / 2 % (K 5 / 13 / 20; K 5 / 13). Counterfactual shares (RL-417) unstable under weighting (wide intervals).

### RL-421 — 2026-11-27 — W4 follow-up: within-fit content dependence (owner: "then run the check")
`m1/fit/w4_content_dependence.py` → `fit/results/stage0/w4_content_dependence.{json,log}` (saved fits). Changed after a
one-seed test: raw co-membership falls with content overlap even for random pairs (Spearman ≈ −0.4) because articles
with more child hyperedges have more concentrated memberships (Spearman(size, entropy) −0.46 to −0.60 at λ_child off);
main similarity = cosine of membership vectors, every ρ partials out log size_i + log size_j (same-person ρ also the tie
value). W-aware cosine overlap, before the swap, λ_child off: ρ_same (sizes + tie partialled) A1 K5 / K13 / K20
0.181 / 0.148 / 0.129, A2 K5 / K13 0.227 / 0.190; ρ_random (50,000 untied pairs) 0.109 / 0.116 / 0.111 / 0.097 / 0.066;
gap same − random +0.091 / +0.049 / +0.035 / +0.166 / +0.162 (SE ≤ 0.010). After the swap the gap falls to −0.030…+0.013
(validity check). λ_child on − off before the swap: ρ_random +0.018…+0.038; gap A1 +0.043 ± 0.007 / +0.050 ± 0.006 /
+0.060 ± 0.009, A2 +0.005 ± 0.008 / −0.023 ± 0.008. Count and Jaccard overlaps agree. Interpretation given: the level of
same-person grouping is mostly social (RL-415/420), but its variation follows content more than for random pairs, and
λ_child strengthens this in approach 1; restates RL-419's wording.

### RL-422 — 2026-11-27 — W4 follow-up: cue competition after the swap; restated wording (owner: "ok", "you can run c")
**Wording agreed (owner: "ok but I'd also add information on how many people in the corpus have a coauthored
article"):** "In this representation, where people reach content only through the articles they co-produce, 84–98 %
of the model's extra co-membership for article pairs that share a person remains when the swap breaks the link between
the articles' social ties and their content; it is reproduced from the articles' social ties (authors, organisations,
journal, co-author ties — moved together by the swap and entangled in the data), not from shared content. Among these
pairs, those sharing more content are placed more alike than random pairs are." Persons in the data the W4 fits saw
(2,136 articles; persons from bylines kept after author linking, AUTHOR_IDENTITY.md §10): 10,052; 9,947 (99.0 %) on at
least one article with ≥ 2 authors, 105 only on single-author articles; 793 (7.9 %) on ≥ 2 articles, 158 on ≥ 3.
**Cue competition** `m1/fit/w4_cue_competition.py` → `fit/results/stage0/w4_cue_competition.{json,log}` (saved fits).
Excess of membership cosine (group mean − all-pairs mean) for exclusive social groups (person; organisation without a
person; journal without person or organisation) vs the same number of untied pairs with the highest W-aware content
overlap. After the swap (p 1; social groups' content overlap 0.024–0.029 = all-pairs 0.024), λ_child off, social vs
content: person A1 K5 / K13 / K20 0.128 / 0.115 / 0.118 vs 0.363 / 0.413 / 0.287 (ratio 0.35 / 0.28 / 0.41), A2 K5 /
K13 0.411 / 0.467 vs 0.272 / 0.310 (1.51 / 1.51); organisation A1 ≤ 0.014 vs 0.21–0.30, A2 0.05 vs 0.24; journal ≤ 0.013
vs 0.15–0.25 except A1 K20 0.247 ± 0.031 vs 0.153. λ_child on − off: person cue +0.026 to +0.078 (≥ 4 SE) in every
cell, content cue −0.039 to +0.065; social ÷ content rises at every cell. Co-membership gives the same ratios. Interpretation
given to the owner; not a decision.

### RL-423 — 2026-11-27 — W4 follow-up, owner's point 3: is the mean-article-membership explanation observed or theory?
Status of the RL-417 "size" share: an arithmetic counterfactual on fitted memberships (λ_child-off arrangement with the
λ_child-on mean article memberships, rank-matched, columns rescaled), not an intervention on the fit; observed part:
Σ_k m_k² rises with λ_child in every cell (1/Σ m_k² A1 K5 4.77 → 4.60, K13 11.6 → 10.4, K20 13.2 → 12.1; A2 K5 4.76 →
4.50, K13 10.8 → 9.3). New natural-variation measurement `m1/fit/w4_inequality_seeds.py` → `fit/results/stage0/
w4_inequality_seeds.json`: across the 10 seeds per cell, Spearman between Δ Σ m_k² (on − off, p 1) and λ_child's
addition is −0.49 … +0.56 per cell (all p ≥ 0.09), pooled (standardised within cell, n 50) +0.10 / +0.05 / −0.05
(pairs / article / tie-weighted; p ≥ 0.47); low power (Δ Σ m_k² CV across seeds 0.16–0.28, A1 K20 0.90). No
manipulation of the inequality inside a fit has been run. Interpretation given: the inequality is a descriptive decomposition,
not an established mechanism; an intervention (a term holding m_k at the λ_child-off values) proposed only as an
option, not recommended now.

### RL-424 — 2026-11-27 — Check W4 documented (owner: "go ahead and write the W4 documentation")
Design doc entry 2026-11-27 (purpose; decided measurement and result; limit of the criterion; measurements RL-415–RL-423;
interpretation; agreed wording; limits; proposals not decided), GLOSSARY E7, M1_PROGRESS W4 row. No new results.

### RL-425 — 2026-11-27 — W4 main unit = article level (owner: "I approve the article level as the main W4 unit")
Recorded in the design doc. GLOSSARY E6 and E7 rewritten as definitions and concepts only (owner: "glossary should
contain definitions and concepts. results should be reported in other sections"); E6's results are in RL-248 / RL-261 /
RL-268, E7's in RL-413, RL-415–RL-423 and the design doc entry of 2026-11-27.

### RL-426 — 2026-11-28 — W4: no extra-seed fits (owner: "I agree, no extra-seed fits needed")
The 20 extra-seed fits proposed to make A2 K13 testable are not run: A2 K13 is testable under the article unit (RL-420,
RL-425). Check W4 closed.

### RL-427 — 2026-11-28 — Stage 1 (study A) finished
`m1_fits/stage1`: 4,500 result files, all converged; last fit written 2026-11-27 09:06. Next: the owner runs
`bash fit/slurm/d1_analysis.sh` (≈ 8–10 CPU-hours, ≈ 40 min wall on 16 workers); then D1 is read.

### RL-428 — 2026-11-28 — D1 analysis (study A) submitted (owner: "I submitted the D1 analysis"; job id not given)
`bash fit/slurm/d1_analysis.sh` → `fit/results/stage1/d1_analysis.json`. Runs alongside the stage-1 post-processing job
25400363 (alignment done; as-fitted aggregate written, 46 cells; aligned aggregate running), which D1 does not read.

### RL-429 — 2026-11-28 — The four D1 measurements not in d1_analysis written (owner: "yes, write the four missing D1 readings")
`m1/fit/d1_extra.py` (written before any D1 result is read; measurements only), tests `fit/tests/test_d1_extra.py` (3 pass;
test_d1_analysis still passes). (1) **idea** — idea coherence per stage-1 fit (FINDINGS §33 definition: Pearson of
co-membership with the W-aware cosine of child-hyperedge sets, and the excess of pairs sharing a child hyperedge), with
cosine-based and size-partialled versions beside (RL-421 confound); summary per approach and K as group-mean differences
(J arms − J1, robustness pairs, J2_s065 − J1_s065) ± SE over groups, relative and in seed SDs. People coherence is
already in d1_analysis. One fit tested (≈ 1.5 s per fit). Job: `bash fit/slurm/d1_extra_idea.sh` (≈ 2–3 CPU-h, 16
workers) — not submitted. (2) **entity-totals** — damping arm's entity-total diagnostic over the 10 hold-out groups (data
only) → `fit/results/stage1/d1_entity_totals.{json,log}`: band shares of visible mass undamped → damped, mean over groups:
journals with ≥ 32 articles 0.468 → 0.119 (1 article 0.101 → 0.320); organisations (author×affiliation) ≥ 32 ties 0.167
→ 0.048, (article×affiliation) 16–31 0.096 → 0.032; author×article little changed (single-article authors 0.831 → 0.872;
team-size shares unchanged); q 1.007–1.404; ranges over groups ≤ 0.02. (3) **recheck** — stage-2 re-check (pre-registration
§5) with d1_analysis's own code restricted to J1, J* and the runner-up at the final K (runner-up = the rule's pick
without J*); proposed "contradiction" definition (rule at the final K does not return J*, or J* misleads / has a journal
problem there) — for the owner; `recheck-jobs` builds fits for a non-coarse K (stage-1 settings, explicit λ_child). Unit
tested; the full path runs once K₁, K₂ are known. (4) **text** — text-check material: journal-shaped communities (D1-M4
test) of J* and J1 at the candidate K, hold-out group 1, seeds 1–5: top articles (title, journal, share), the journal's
own top articles, top child hyperedges → Markdown + JSON; tested on one fit (A1 K20 J2: 2 journal-shaped communities).

### RL-430 — 2026-11-28 — D1 stage-2 re-check decided: "second-best J*", contradiction definition, J* = J1 edge case
Owner: "I think instead of runner up we name it as second best J*"; "I approve the definition of contradiction"; "I
approve your proposal on the edge case". Recorded in the design doc and the D1 pre-registration (§9). `fit/d1_extra.py`:
`second_best()` (J* = J1 → J2), output keys `second_best_J_star` and `contradiction`; tests pass (3).

### RL-431 — 2026-11-28 — D1 analysis (study A) finished; idea-coherence job not yet submitted
Job 25474034 (started 00:19, log ends 00:53, empty error log) wrote `fit/results/stage1/d1_analysis.json`; not yet read.
No log or output of the idea-coherence job (`fit/slurm/d1_extra_idea.sh`) exists, so it has not been submitted.

### RL-432 — 2026-11-28 — D1 re-reads: gain vs J1's gain, value classes with δ_value, social held-out gain with SE
Owner: "I agree with using δ_value = 10 % of J1's value score"; "Please compute the se results". **Code fix**
(`fit/d1_analysis.py`): the reported value measurement had used the existence δ (average-precision units) for the partial
Spearman; now δ_value = 10 % of J1's value score (the saved study-A JSON keeps the old classes; study B will use the fix).
`fit/d1_reread.py` → `fit/results/stage1/d1_reread.json` (from the saved JSON, no fits). (1) Δ vs J1's gain: across K
r 0.18–0.40 per arm (5 points each); across hold-out groups r −0.12 (approach 1) / −0.37 (approach 2), expected negative
from J1's noise entering both; Bland–Altman form (difference vs mean of the two gains) pooled r +0.09 / −0.20 (250
group-arm pairs, not independent). (2) Value with δ_value (J1 value 0.077–0.122, δ_value 0.008–0.012): every arm
redundant at every K except approach 2 K 13 J5 (inconclusive); with the existence δ several were "adds information".
(3) Affiliation-relation held-out gain, arm − J1 per group, mean ± SE over 10 groups: approach 1 K 5 −0.00026 to
−0.00050 (−11 to −21 % of J1's 0.00241; 2.2–2.4 SE) for every journal arm; K 8 / 13 within 1 SE; approach 2 candidate K
within 1.3 SE; approach 2 K 20 J2 −0.00093 ± 0.00041, J4 −0.00076 ± 0.00038, J5 −0.00115 ± 0.00044 (−9 to −14 %,
2.0–2.6 SE). Reported measurements, no correction for multiple comparisons.

### RL-433 — 2026-11-28 — D1-M3 follow-up: article×article below its degree-only reference (stage 1, approach 2)
From the saved `d1_analysis.json` (per-fit M3), mean over 10 hold-out groups ± SE over groups. c_article_article
(= 1 − L_fit ÷ L_ref): J1 K 3 / 5 / 8 / 13 / 20 −0.178 / −0.103 / −0.033 / +0.031 / +0.096; J2 −0.224 / −0.150 / −0.086 /
−0.026 / +0.040; SE ≤ 0.001, seed SD 0.002–0.007; negative in all 50 fits wherever the mean is negative. Realised share
s_article_article (J2) −0.085 / −0.031 / −0.013 / −0.003 / +0.004 against a pull share of 0.019; s_semantic > 1 exactly
when s_article_article + s_article_affiliation + s_article_journal < 0 (K 3 only). The journal matrix (J2 vs J1) lowers
c_article_article by 0.05–0.06 at every K. Approach 1 relations all positive (0.04–0.33). c computed with the training
loss's own masked generalised KL for fit and reference (same cells: visible ties and empty cells of observed rows,
hidden cells and the masked diagonal excluded); product-formula reference within 0.1 % of the exact masked rank-1 KL
optimum (RL-396).

### RL-434 — 2026-11-28 — D1 robustness measurements: D1-M2 inflated for arm pairs that share a start (found while reading)
In `d1_analysis.json`, the two fits of a robustness pair with the same seed start from (nearly) the same point: Track A
(chance-adjusted, articles) of same-seed cross-arm pairs 0.80–0.86 (J2_logdamp vs J2; J1_s065 vs J1 in approach 1;
0.64–0.65 in approach 2) against 0.30–0.60 for different-seed pairs and within-arm pairs. The decided M2 statistic pools
all cross-arm pairs (50 of 250 same-seed), so for these pairs it is inflated and the "drop" turns negative (−0.03 to
−0.30); the permutation null does not remove it. J arms vs J1 are not affected (same-seed ≈ different-seed cross
agreement, e.g. 0.559 vs 0.563), so the D1 decision is unaffected. Different-seed pairs only (descriptive, no test):
drop J2_logdamp vs J2 3.0–5.0 %, J1_s065 vs J1 2.5–5.2 % (approach 1) and 13–18 % (approach 2) at K 5 / 13. One-SE band
flags are fragile: approach 1 J2's K 13 misses its cutoff by 0.0001 (0.0961 vs 0.0962), J2_logdamp's K 13 is inside by
0.0005. Proposed (owner to decide): for pairs sharing starts, M2 uses only pairs of fits with different seeds, in the
observed statistic and in every relabelling.

### RL-435 — 2026-11-28 — D1-M2 shared-start correction implemented and re-read (owner: "I approve the M2 correction")
`fit/d1_analysis.py`: `SHARED_START`, `label_stats_agreement_paired`, `m2_test(paired_seeds=…)` (default on for the three
robustness pairs); test `test_m2_paired_seeds` (passes; all D1 tests pass). Re-read from the saved JSON
(`fit/d1_robust_m2.py` → `fit/results/stage1/d1_robust_m2.json`), Holm across the three pairs per approach and K. Drop at
the candidate K 5 / 8 / 13: J2_logdamp vs J2 approach 1 3.9 / 3.0 / 3.1 %, approach 2 5.0 / 3.7 / 4.3 % (not changed;
K 20: 11.6 / 5.9 %, changed); J1_s065 vs J1 approach 1 5.2 / 4.0 / 2.7 % (changed at K 5), approach 2 17.7 / 13.2 / 13.3 %
(changed at all); J2_s065 vs J2 approach 1 23.0 / 22.5 / 21.5 %, approach 2 23.5 / 22.0 / 20.0 % (changed at all; before
the correction 3.5–19 % and not changed at K 13). Every Holm p = 0.0003 (null tight under shared starts): the 5 %
minimum decides. Flags to the owner: J2_logdamp approach 1 (band only), J1_s065 and J2_s065 in both approaches. Owner:
damping arm planned for study B; study A first.

### RL-436 — 2026-11-28 — D1 part 4b read: 0.65 semantic-share arms; check of the corrected M2
Corrected M2 (RL-435) does not inflate: splitting the binary-journal arm's 5 seeds into two pseudo-arms (all 2-vs-3
splits, different-seed pairs only) gives mean drop −0.001 to −0.002 (approach × K 1/5, 1/13, 2/5, 2/13); the paired
null is centred on 0 (5th–95th percentile ±0.01–0.02). 0.65 arms (binary journals at 0.65 vs at W1) at the candidate K:
semantic held-out −5 to −8 % of the reference's gain (approach 1, inconclusive) / −20 to −36 % (approach 2, misleads);
memberships changed 20–24 %; journal-shaped communities +1.0 / +1.5 / +2.8 per fit (approach 1) and +0.8 / +1.2 / +1.6
(approach 2), 17–28 % of article membership in them (Frontiers in Psychology in almost every fit); affiliation held-out
gain approach 2 +0.0062 to +0.0077 (×2.4–3.0), people coherence approach 2 +0.16 to +0.19. Without journals at 0.65 vs
W1: approach 1 −8 to −11 % (misleads), approach 2 −29 to −42 % (misleads). Journals vs none at 0.65: approach 2 adds
information (+13 to +25 %), approach 1 inconclusive; journal problem at every candidate K in both approaches. Dominance
(RL-404): not strictly inferior (social measurements better) → stage-3 0.65 arm runs. Flags to the owner: bands moved and
memberships changed.

### RL-437 — 2026-11-28 — Journals and semantic prediction at the lower semantic share: step 1 read, step 2 job ready
Owner: "do step 1 and prepare step 2 as a job". `fit/d1_journal_semantic.py`. **Step 1** (saved measures) →
`fit/results/stage1/d1_journal_semantic_relations.json`: semantic held-out gain per relation as % of the no-journal
main-weighting gain (approach 2, K 5 / 8 / 13): child×article — no journals at 0.65: 39 / 54 / 39 %, binary journals at
0.65: 56 / 70 / 54 % (journals +17.5 ± 2.8 / +16.0 ± 4.3 / +14.7 ± 3.3 points; at the main weighting +9.0 / +7.1 / +4.3);
child×parent — 92 / 97 / 83 % and 101 / 97 / 87 % (journal effect within 2 SE). Approach 1: child×article 87–92 % → 93–103 %
with journals; child×parent 91–94 % → 96–108 %. The loss from lowering the semantic share, and the journals' partial
recovery, sit in child×article. **Step 2** job `bash fit/slurm/d1_journal_semantic.sh` (child×article gain by article
subset: Frontiers in Psychology + Scientific Reports, 330 articles; journals ≥ 50 trial articles, 11 journals, 927
articles; others; 1,200 saved fits, ≈ 1–2 CPU-h) — tested on 2 fits, not submitted.

### RL-438 — 2026-11-28 — Stages 2–4 design decisions (owner)
Owner: "for the clarity this final refit could be refered as stage 4"; "I approve with your hold out design proposal";
"I approve your proposal on arms and the arm settings for the 0.65 semantics domain weighting arm". Stage 4 = final refit
(+ optional swap); stage 2 at least at K₁, K₂ with 10 hold-out groups × 5 seeds; D1 re-check arms J1 and idf journals
(J4, the second-best J* in both approaches, `d1_extra.second_best`); 3d at J* and without journals. Staged plan
regenerated: always-run fits stage 2 1,000, stage 3 700 (3d up to 400 if K₁, K₂ are not coarse), stage 4 20; total 10,177.
Open: refined K grid at 5 or 10 groups.

### RL-439 — 2026-11-28 — Stage 2: whole grid at 10 × 5 (owner: "yes, set the whole stage-2 grid to 10 × 5")
Staged plan regenerated. Step-2 job of the journal–semantic exploration: no log and no output yet in
`fit/slurm/logs` / `fit/results/stage1` (a queued job writes no log until it starts); the committed script (RL-437) is
the one the job runs. Proposed: paired-seed membership comparisons for every between-arm comparison from stage 2 on.

### RL-440 — 2026-11-28 — Paired-seed rule decided; journal–semantic step-2 job submitted (owner)
Owner: "I approve the general paired-seed rule from stage 2 on"; "journal–semantic job 25493786 submitted" →
`fit/results/stage1/d1_journal_semantic_subsets.json`.

### RL-441 — 2026-11-28 — D1 text-check material prepared (owner: "prepare the D1 text-check material")
`fit/d1_extra.py text --arms J2,J4,J1,J2_s065 --Ks 5,8,13,20` → `fit/results/stage1/d1_text_check.{md,json}` (hold-out
group 1, seeds 1–5, 160 saved fits). Overview table of journal-shaped communities per fit (D1-M4 test on each fit's
covered articles) for binary journals, idf journals and no journals at the main weighting and binary journals at
semantic share 0.65, K 5 / 8 / 13 / 20; for seed 1 of each setting every journal-shaped community with the articles
carrying most of its membership mass (title, journal, share), the journal's own such articles, and the child hyperedges
with membership share ≥ 0.5 carrying most of its child mass. Changed while preparing: ranking by membership mass, not
share (many shares are 1.00), and hyperedges restricted to share ≥ 0.5 (otherwise generic words). Binary journals at the
main weighting: none at K 5–13; at K 20 0–2 per fit; idf journals 0 (K 5–13), 0–1 (K 20); binary journals at 0.65:
1–10 per fit. Titles (OpenAlex) and journal names (NLM) only; no author data.

### RL-442 — 2026-11-29 — Journal-shaped communities assessed quantitatively (owner: "I agree with your proposals")
`fit/d1_journal_community.py` → `fit/results/stage1/d1_journal_community.json` (hold-out group 1, seeds 1–5; binary and
idf journals at the main weighting, binary journals at semantic share 0.65; K 5 / 8 / 13 / 20; counterfactual = the
no-journal fit of the same weighting and seed). Measures per community: (a) j_k, lift, share of clear members (≥ 0.5)
from the leading journal; (b) capture of the journal's mass and articles; (c) content gap (W-aware similarity of the
journal's clear members to the other members − the others among themselves; label-shuffle z); (d) journal effect vs the
matched no-journal community (match quality 0.19–0.51) and vs the largest share any no-journal community draws from the
same journal. Journal-shaped communities (J2 at K 20: 5 in approach 1, 2 in approach 2; J4 at K 20: 2 in approach 1;
J2 at 0.65 everywhere): content gap z −2.0 to −4.9 on average (p < 0.05 in most), against −0.0 to −1.1 for ordinary
communities; j_k exceeds the no-journal maximum for the same journal by +0.11 to +0.29 (no-journal maximum 0.09–0.15).
Interpretation given to the owner; no decision.

### RL-443 — 2026-11-29 — Journal-shaped communities: people check; owner's later-stage proposal recorded
Owner asked "what about author-related similarity in journal based and not-journal based communities?". Added (e) to
`fit/d1_journal_community.py` (re-run, same JSON): among a community's clear members (share ≥ 0.5), the rate of article
pairs sharing a person (approach 1 a common author, approach 2 a co-author tie) or an organisation between the leading
journal's members and the others, against the others among themselves; journal-label shuffle z. Journal-shaped, binary
journals, main weighting, approach 1 K 20 (5 communities): person 0.0002 vs 0.0020 (z −2.9, p < 0.05 in 4/5),
organisation 0.0036 vs 0.0106 (z −3.8, 5/5); journal members among themselves 0.0025 / 0.0066. Approach 2 K 20 (2):
z −0.7 / −0.8. At semantic share 0.65: z −1.7 to −4.5. Ordinary communities: z −0.1 to −1.1. Owner's proposal (career
and scientometric attributes of authors in journal-shaped vs other communities, after stage 3 or 4) recorded in the
design doc and the staged plan (NOT YET DESIGNED).

### RL-444 — 2026-11-29 — Journal–semantic step 2 read; owner proceeds after the D1 text check
Job 25493786 (also 25493570, same output) → `fit/results/stage1/d1_journal_semantic_subsets.json` (1,200 fits; "all"
reproduces step 1). Journal effect on child×article held-out gain at semantic share 0.65, % of each subset's own
no-journal main-weighting gain, approach 2 K 5 / 8 / 13: Frontiers in Psychology + Scientific Reports (330 articles)
+21.7 / +18.3 / +19.1 (SE 5.0–7.8); journals with ≥ 50 articles (927) +21.2 / +16.2 / +13.6; other articles (1,209)
+16.9 / +17.9 / +18.0 — spread over all articles, not concentrated in the large journals. Approach 1: concentrated in the
large journals at K 8 (+15.0 vs other +2.1), similar across subsets at K 5 and K 13. **D1 step 5:** owner, after the
text-check material and the quantitative checks (RL-441–443): "If the final k will be in the area with frequent
journal-shaped communities, we can consider making a mechanism to prevent it or removing journal facet in the worst
case. But now I think we can proceed." Read as: stage 2 proceeds at the rule's default J* = binary journals in both
approaches; the contingency is recorded for the stage-2 re-check.

### RL-445 — 2026-11-29 — Stage-2 job list built (option A), not submitted
Owner: "yes, build the stage-2 job list with option A". `fit/plan.py`: `basis_at` (pass-1 basis at coarse K; log-log
interpolation between coarse K; K > 20 extrapolated from the K 8–20 trend), `stage2_new_K` (integers between consecutive
coarse K both in J*'s stage-1 band, plus 32: approach 1 [6, 7, 32], approach 2 [6, 7, 9, 10, 11, 12, 32]), `stage2`.
`fit/slurm/jobs_stage2.jsonl`: 2,400 jobs (250 per new K ≤ 12, 200 per K 32), sorted by K (296 of 300 tasks single-K);
arm records r, J* and the basis used; r = 0 without the term. `fit/slurm/stage2.sh`: array of 300 tasks × 8 fits, 24 h,
then alignment + aggregation (job name m1_stage2_post). Smoke test: one job (approach 1 K 6 r 0.3, 30 epochs) runs end to
end with λ_child 650.4. Estimated ≈ 2,100 CPU-hours. Not yet written: the stage-2 analysis (rule C at each new K with
the measured basis, then the K protocol over coarse + new K) — to be written before results are read.

### RL-446 — 2026-11-29 — Stage 2 (study A) submitted (owner: "I submitted stage 2"; job id not given)
`bash fit/slurm/stage2.sh`: 2,400 fits + post-processing (m1_stage2_post). Next: the stage-2 analysis, written before
results are read.

### RL-447 — 2026-11-29 — Stage-2 analysis written (owner: "please write the stage-2 analysis"), before any result is read
`fit/stage2_analysis.py`: (1) rule C with its amendment at each new K over its r grid (`rule_r2c`, child×article gains
from the fits); (2) the K protocol D2 (`aggregate.choose_k`, option b) over J*'s coarse K from stage 1 (at r*) and the new
K at their r*; (3) candidates → owner (inspection, text check) → re-checks. Reported: per-K table (existence, value,
Track A/B, checks), K curve, B2 band beside B1, flags (K 32 in the band → decided extension; lowest K), basis check
(basis on each new K's r = 0 fits of group 1 vs the interpolated one; actual r), and with --journal the journal-shaped
communities per fit at each candidate K (owner's contingency, RL-444). Proposed, for the owner: band measurement B1 (every K
at its r*), since stage 1 fitted the coarse K at r* only. Tests (`--test-lambda-cal`): rule C on stage-0 pass 3 + λ
calibration reproduces the decided r* in both approaches; the K protocol on stage 1's J2 cells reproduces D1's bands
(approach 1 [5, 8], approach 2 [5, 8, 13]; candidates the same); the journal check gives 1.02 per fit at approach 1
K 20 (D1-M4: 1.00). Run after stage 2 and its post-processing: `PYTHONPATH=. python -m fit.stage2_analysis --journal
--out fit/results/stage2/stage2_analysis.json`.

### RL-448 — 2026-11-29 — Stage-2 band measurement B1 decided (owner: "I agree with B1")
`fit/stage2_analysis.py` already uses B1 as the primary measurement (B2 reported). Next: run it once stage 2 and
m1_stage2_post have finished.

### RL-449 — 2026-11-30 — Idea coherence of the stage-1 arms read (measurement only; no decision)
Owner: "Please proceed with the idea coherence report". Job `fit/slurm/d1_extra_idea.sh` (submitted by the owner,
finished 2026-11-30 11:47) → `fit/results/stage1/d1_idea_coherence.json`: 4,500 of 4,500 fits, 0 errors. Measurements
(RL-429): reference = Pearson over all article pairs of co-membership Σ_k p_ik p_jk with the W-aware cosine of the two
articles' child-hyperedge sets (FINDINGS §33); size-partialled Spearman of the membership-vector cosine with the W-aware
cosine (both articles' log child-hyperedge counts partialled, RL-421); excess = mean co-membership of pairs sharing ≥ 1
child hyperedge − all-pairs mean. Differences paired by hold-out group (mean over 5 seeds), mean ± SE over 10 groups, as %
of the reference arm and in its seed SD. **Binary journals − no journals** (K 5 / 8 / 13): reference approach 1 −1 / +1 /
−1 %, approach 2 0 / +4 / 0 % (≤ 0.7 seed SD); size-partialled Spearman approach 1 +14 / −2 / −1 %, approach 2 +22 / +27 /
+24 % (1.6–4.1 seed SD); excess approach 1 −10 / −8 / −14 %, approach 2 −11 / −5 / −22 % (0.8–2.4 seed SD). K 20: every
measurement lower (reference −16 % approach 1, 4.5 seed SD; −7 % approach 2; excess −46 / −44 %). All-pairs mean cosine of
membership vectors rises with binary journals (approach 2 K 13 0.118 → 0.137). idf journals (J4) between none and
binary (K 20 excess −27 / −25 %). **Damping − binary journals:** reference +3 to +10 % at K 5–13, +23 / +20 % at K 20
(back to the no-journal level); excess +10 to +40 %, +80 / +99 % at K 20; size-partialled Spearman −3 to −9 %.
**Semantic share 0.65:** no journals − main weighting, reference approach 1 −8 to −13 %, approach 2 −24 to −45 %; binary −
no journals at 0.65, reference approach 1 −22 to −55 %, approach 2 −2 to −63 %; excess at 0.65 with binary journals turns
negative at approach 2 K 13 / 20 (pairs sharing a child hyperedge grouped less than an average pair). Interpretation (proposed,
not tested): binary journals add grouping of articles of one journal that follows graded, broad content overlap and
dilutes grouping by exactly shared child hyperedges; at K ≥ 20 and at 0.65 they displace idea grouping. Consistent with
D1 (no measurement changes the decision; idea coherence is reported only) and with the owner's contingency for K ≥ 20
(RL-444). Not run (offered): excess by band of W-aware content overlap, to test the interpretation.

### RL-450 — 2026-12-01 — Stage 2 (study A) finished, post-processing done
Array 25495256: 2,400 of 2,400 fits finished, 0 failed, 0 convergence failures, every cell 10 hold-out groups scored (48
cells: approach 1 K 6, 7 × r 0 / 0.3 / 0.45 / 0.6 / 1, K 32 × r 0 / 1 / 1.5 / 2; approach 2 K 6, 7, 9–12 and K 32 likewise).
Median epochs 1,014–1,694 at K ≤ 12, 3,199–4,251 at K 32; median time per fit 0.14–0.49 h at K ≤ 12, 2.6–3.7 h at K 32.
m1_stage2_post 25495257 → `m1_fits/stage2/_aggregate.json` (30 Nov 23:09) and `_aggregate_aligned.json` (1 Dec 03:44).
Gap found before the analysis is run: `fit/stage2_analysis.py` flags the K-grid ends but not r* at the top of a new K's r
grid (the λ calibration's highest-grid-value rule); put to the owner. Stage-2 analysis not yet run.

### RL-451 — 2026-12-01 — Stage-2 analysis run; part 1 (λ at each new K) reported
Owner: "I agree with points 1–3, go ahead". `fit/stage2_analysis.py`: (e) flag when rule C picks the highest r fitted at a
new K (highest-grid-value rule; extension fits to the owner); (f) idea coherence (RL-429 measurements) at every candidate K;
fit directories located from `fit/slurm/jobs_<stage>.jsonl` (job_id), not by reading every spec file. `--test-lambda-cal`
still reproduces the decided r* and stage-1 bands. Run → `fit/results/stage2/stage2_analysis.{json,log}` (~35 min, login
node). **No flag fired** (no r* at a grid top; K 32 not in a band; bands do not reach K 3). **Part 1 — rule C r*:**
approach 1 K 6 0.3, K 7 0.45, K 32 1.0; approach 2 K 6 0.3, K 7 0.45, K 9–12 0.6, K 32 1.0. Basis check: measured ÷
interpolated 0.992–1.017 (K 32 extrapolated: 0.994 / 0.992) → actual r* within 1.7 % of nominal. Existence differences
across r inside each band < 1 SE (band = within one SE of the best r); r* set by the child×article held-out gain (peak and
ties by 1 paired SE). Owner's question (approach 1 vs 2 now?) answered: the decision is comparison 3a at K₁, K₂;
a preview at the K both approaches fitted proposed as report part 5.

### RL-452 — 2026-12-01 — Stage-2 part 2 (K curve and band) reported; part 5 (approach preview) added
Owner: "I approve part 1 and part 5, proceed with part 2". Part 5 = approach 1 vs 2 preview (gate status, paired semantic
held-out difference at the K both approaches fitted; 3a's classes for orientation only), after part 4, before the K
choice. **Part 2 (B1; B2 identical):** approach 1 best K 6 (existence 0.0981 ± 0.0022), cutoff 0.0959, band = candidates
[5, 6, 7, 8, 13] (K 13 0.0961, 0.1 SE above the cutoff; out: K 3 0.0922, K 20 0.0936, K 32 0.0924); approach 2 best K 6
(0.0994 ± 0.0022), cutoff 0.0972, band = candidates [5–13] (K 13 / 12 0.0975; out: K 3 0.0938, K 20 0.0941, K 32 0.0935).
No check fails at any K; no flag. Inside the bands existence differs by ≤ 1 SE (flat); value and stability fall with K
(reported only, option b): approach 1 K 5 → 13 value 0.1050 → 0.0845, Track A (chance-adjusted) 0.572 → 0.353; approach 2
0.1037 → 0.0855, 0.607 → 0.380; rule (a) would have removed approach 1 K 8, 13 and approach 2 K 8–13. Change from stage 1:
approach 1 gains K 6, 7 and K 13 (cutoff now set by K 6's larger SE); approach 2 gains K 6, 7, 9–12. Noted from the
design record: K₁ = approach 1's chosen K, K₂ = approach 2's (L2.5, 2026-11-02); 3a needs cross-fits where the other
approach has no fits (approach 1 has none at K 9–12).

### RL-453 — 2026-12-01 — Is K 6 the best? Existence differences paired by hold-out group (measurement only)
Owner: "so do I correctly understand that under both approaches K=6 is the best?". `fit/stage2_paired_K.py` →
`fit/results/stage2/stage2_paired_K.json` (1 min). K 6 minus each K, paired by group, mean ± SE over 10 groups: approach 1
K 5 +0.0004 ± 0.0007, K 7 +0.0011 ± 0.0008, K 8 +0.0001 ± 0.0010, K 13 +0.0020 ± 0.0015; outside: K 3 +0.0059 (7.2 SE),
K 20 +0.0046 (3.0 SE), K 32 +0.0057 (4.0 SE). Approach 2 K 5 +0.0001, K 7 +0.0003, K 9 +0.0005, K 11 +0.0010 (≤ 0.8 SE),
K 10 +0.0015 (1.6 SE), K 12 +0.0019 (1.8 SE), K 8 +0.0016 (2.5 SE), K 13 +0.0019 (2.2 SE); outside: K 3 (8.5 SE), K 20
(3.6 SE), K 32 (5.2 SE). Interpretation: K 6 is the formal best in both approaches but is not distinguishable from K 5, 7, 8
(approach 1) or K 5, 7, 9, 11 (approach 2); the K inside the bands differ by ≤ 2 % of existence.

### RL-454 — 2026-12-01 — Stage-2 part 3 (journal check at the candidates) reported
Owner: "yes, proceed with part 3". D1-M4 community test (p_k < 0.05 over 999 journal-label shuffles and j_k ≥ 0.25) on
every fit of J* (binary journals) at each candidate K at r* (10 groups × 5 seeds): approach 1 K 5 / 6 / 7 / 8: 0 per fit,
K 13: 0.04 (2 of 50 fits); approach 2 K 5–8, 10, 11, 13: 0; K 9: 0.02 (1 fit); K 12: 0.04 (2 fits). Stage 1 for
reference: no journal matrix 0 at every K; binary journals K 20 1.00 (approach 1) / 0.52 (approach 2); D1-M4 "more than
J1" needs Δ̄ ≥ 0.2. Detail (`fit/stage2_journal_detail.py` → `fit/results/stage2/stage2_journal_detail.json`): all five
communities have j_k 0.254–0.269 (threshold 0.25; K 20 largest 0.533 / 0.352); journals Frontiers in Psychology (4) and
Scientific Reports (1), the K-20 journals. Approach 1 K 13 (group 5, seeds 3 and 5, the same community): large (15.6 % of
article mass), 64 % of the journal's 184 articles with membership ≥ 0.3; generic top child hyperedges. Approach 2 K 9 /
12: small (3.7–6.0 % of article mass), 63–83 % of the journal's articles < 0.1 (a subset of the journal's articles).
Interpretation: the owner's contingency (RL-444, K in the zone with frequent journal-shaped communities) is not triggered at
any candidate K.

### RL-455 — 2026-12-01 — Stage-2 part 4 (idea coherence at the candidate K) reported
Owner: "yes, proceed with part 4". J* at each candidate K's r*, 10 groups × 5 seeds (`stage2_analysis` (f); table
`fit/stage2_idea_table.py` → `fit/results/stage2/stage2_idea_table.json`; paired by group against the band's lowest K, 5).
Reference measurement (Pearson co-membership × W-aware overlap): flat — approach 1 0.158–0.177 (−7 to +4 % of K 5),
approach 2 0.131–0.148 (−4 to +9 %). Size-partialled Spearman: highest at K 5 — approach 1 −17 to −27 % at K 6–8, −4 % at
K 13; approach 2 −21 to −35 % at K 6–13 (15–19 SE). Absolute excess falls with K (all-pairs co-membership 0.21 → 0.09–0.10);
relative excess (÷ all-pairs mean) rises: approach 1 +7 to +35 %, approach 2 +12 to +36 %. Across K the measurements mix K
with r* (0.3–1.0; the word-similarity term flattens memberships, RL-364). Interpretation: idea coherence singles out no K in
the band; K 5 is highest on the size-partialled measurement in both approaches; approach 1 above approach 2 on every measurement
(for part 5).

### RL-456 — 2026-12-01 — Stage-2 part 5: approach 1 vs approach 2 preview (measurement only, not 3a)
Owner: "yes, proceed with part 5". `fit/stage2_approach_preview.py` → `fit/results/stage2/stage2_approach_preview.json`.
Gate: both approaches pass every check at every K (part 2). Semantic held-out existence gain (semantic-equal within-class
AP − degree-only reference; reference identical per group in both approaches — shared hold-out cells confirmed),
Δ = approach 2 − approach 1, 10 groups, 95 % t-interval, δ = 10 % of approach 1's gain (D1-M1 convention; 3a's δ not
fixed): K 3 −0.0013 [−0.0024, −0.0003] inconclusive; K 5 −0.0012 equivalent; K 6 −0.0018 inconclusive; K 7 −0.0006
equivalent; K 8 −0.0029 [−0.0049, −0.0010] inconclusive (δ 0.0030); K 13 −0.0007 equivalent; K 20 −0.0016, K 32
−0.0007 inconclusive. Approach 1 marginally ahead at every K (2–10 % of a gain of ≈ 0.03; approach 2 higher in 1–5 of 10
groups), never by δ. Semantic value: approach 1 ahead at K 6, 8, 20, 32 (−0.004 to −0.009). Interpretation: no superiority
evident on 3a's primary measure; idea coherence (part 4) higher in approach 1, expected from approach 2's larger social
pull (L2.5 Part 1). Both approaches go forward to the K choice and 3a. Cross-fits for 3a: none if K₁ ∈ {5–8, 13}
(approach 2 has every such K); if K₂ ∈ {9–12}, approach 1 needs fits there (50 at an interpolated r*, or 250 with rule C).

### RL-457 — 2026-12-01 — Stage-2 inspection material prepared (approach 1 K 5 / 8 / 13, approach 2 K 5 / 9 / 13)
Owner: "yes, prepare the inspection material for those K". `fit/stage2_inspection.py` →
`fit/results/stage2/inspection/inspection_approach{1,2}.md` + `inspection.json` (12 s; saved fits; titles and journal names
only, authors and organisations as counts). Per K the lowest-loss seed of hold-out group 1; per community size (mean
article membership), members per facet (≥ 0.3 / ≥ 0.5), reproducibility (best article-column cosine in the group's other
4 seeds) with its chance level (articles shuffled), origin in the previous inspected K, leading journals, top 8
articles, 12 characteristic child hyperedges. Summary: K 5 gives the same five themes in both approaches (BERT /
transformer applications 0.29–0.30; LLM chatbots and tools 0.19–0.22; GPT models vs humans 0.17–0.19; ChatGPT users'
perceptions 0.17–0.21; benchmarking recent LLMs 0.12–0.14), reproducibility 0.68–0.83 (chance 0.23–0.34). K 8 / 9: the
large themes persist (75–80 % of their mass from one K-5 community; reproducibility 0.65–0.78); new smaller communities
(mental-health chatbots, LLM vs human ratings, psycholinguistic norms / surprisal) are mixtures of 2–3 K-5 communities,
reproducibility 0.44–0.62 (chance 0.13–0.24). K 13: the 5 largest persist (0.53–0.74); the 8 smallest (sizes 0.03–0.07)
are mixtures with reproducibility 0.23–0.47 (chance 0.11–0.21), 3–4 per approach within 0.2 of chance, characteristic
child hyperedges partly generic.

### RL-458 — 2026-12-01 — K 4 (band edge below K 5): jobs and code prepared, not submitted
Owner's choice rule within the band (owner: "the most parsimonious model in this case with fewer communities should be
selected if it is not worse"); before concluding on K 5 the owner asked which unapplied checks could matter. Found: K 4
was never fitted (coarse grid 3, 5, 8, 13, 20; stage 2 filled only integers inside stage 1's bands, K 3 outside), so the
smallest K in the band is 4 or 5. Owner: "plese prepare the code for calibrating and fitting at k=4". Built:
`fit/plan.py stage2_K4` → `fit/slurm/jobs_stage2_K4.jsonl` (500 fits: both approaches × r 0 / 0.3 / 0.45 / 0.6 / 1.0 × 10
groups × 5 seeds; J* = binary journals; λ_child = r × basis interpolated on log K between the measured K 3 and K 5 bases —
approach 1 2342.68, approach 2 2153.75; every other setting identical to stage 2's jobs, checked key by key);
`fit/slurm/stage2_K4.sh` chains fits (63 tasks × 8) → alignment + aggregation → `stage2_K4_analysis.sh`
(`fit.stage2_analysis --extra-stage stage2_K4 --journal` → `fit/results/stage2/stage2_analysis_K4.{json,log}`: rule C at
K 4, the K protocol over every K including K 4, journal check and idea coherence at the candidates). The rule-C fits ARE
the K-4 fits (no second fitting round). `stage2_analysis.py`: `--extra-stage`; `measured_basis` reads the job list instead
of globbing RDS (re-read of approach 1 K 6 reproduces the recorded basis exactly, 2187.3416, 5 fits). Rough cost ≈ 150
CPU-hours (stage 2's K 6–12 averaged ≈ 0.35 CPU-h per fit; K 4 fits are smaller). Not submitted: owner runs
`bash fit/slurm/stage2_K4.sh`. Other unapplied checks listed to the owner (mono-domain counts — veto from stage 2 still
open since RL-300; sufficient members / member-mass; membership measurements; text check; neighbouring-K check), not decided.

### RL-459 — 2026-12-01 — K 4 SUBMITTED by the owner
`bash fit/slurm/stage2_K4.sh`: fit array 25642946 (500 fits, 63 tasks), post-processing 25642947 (afterany), analysis
25642948 (afterok) → `fit/results/stage2/stage2_analysis_K4.{json,log}`.

### RL-460 — 2026-12-01 — Mono-domain veto from stage 2 on: DECIDED (option a), implemented, measured at the saved K
Owner: "I approve option a for the mono-domain veto" (open since RL-300). Rule (2026-11-07): community mono-domain if
presence < 0.1 in one domain and ≥ 0.5 in the other; a converged fit fails if it has ≥ 1 such community (aligned per-fit
flags); a K fails by the ghost/alignment counting rule at fraction 0.2. Decided before the K-4 results are read (veto
before the decision it can veto, 2026-11-06). Code: `stage2_analysis.mono_veto` (every K at its r*), `aggregate.choose_k`
accepts an optional `mono_fails` (absent = no veto; other callers unchanged; `removed_by_mono` reported); an exclusion
raises a flag to check the rule's exception (low domain's relations all at chance), which the per-fit flags do not
evaluate. Picked up by the queued analysis job 25642948. Test: toy cells (veto removes the flagged K; no key → unchanged);
saved fits, J* binary journals at r*, 50 fits each: approach 1 K 5 / 6 / 13 / 20 and approach 2 K 5 / 13 → 0 fits with a
mono-domain community, no K fails. Reader check on the child×child ties-only arm (cc_test, first 200 fits): K 5 0 of 43
fits, K 13 25 of 40 fits with ≥ 1 mono-domain community (matches RL-388's 0.6–0.7 per fit).

### RL-461 — 2026-12-02 — Text check for the K choice: abstract-similarity check DECIDED; reader-based checks dropped
Owner's critique of the reader designs (intruder tests assume prototype core items and short word sets carry little of
LLM perceptions; entities whose community lies outside the subsample confound misattribution; pair judgements impose a
topic dimension and titles may not mention the LLM; coherence ratings / labels unsuited to heterogeneous communities) →
reader-based checks not used for the K choice. Decided: abstract-similarity check — does co-membership at the finer K
explain the text similarity of article pairs beyond co-membership at the smaller K (chance reference, SE over hold-out
groups, covered articles). Text (owner: "I agree with i; no exclusion"): (i) the model's own rule applied to abstracts —
P2 windows ± 1 for pronoun resolution (P6 v2: spaCy en_coreference_web_trf + LingMess agreement), then only sentences
holding a focal term, directly or by replacement (P7 v2 / D14); no exclusion of sentences sharing 8-word phrases with
the body (overlap share reported; sensitivity measurement without them). Variant with focal terms masked; whole abstracts
beside it; share of articles without an abstract focal sentence per community. Scope (owner): only the Psychology-trial
articles that entered the model. Rough lexical version first; graphbrain version later if informative. OpenAlex key given
in the dialogue: environment variable only, never written to files or git.

### RL-462 — 2026-12-02 — Abstract-similarity check: look-ups (no fits)
Scope: the 2,136 articles of the Psychology-trial build (`psych_trial_v3` index). Raw full text for all of them: 1,431 in
`LCS/pure_text_corpus/`, 705 in `LCS/pure_text_corpus_gap/` (October gap fetch). No API needed. Content regions
(`PP/content_regions_v2.csv` + `gap_stage/.../content_regions_v2.csv`): 1,916 (90 %) start at the Introduction heading —
the block between the `=====` divider and that heading is the abstract (with Key Points / Significance where the journal
has them), outside the model's input; 100–500 words in 1,868, < 100 in 23, > 500 in 25. 220 (10 %) start at the divider
(no Introduction heading): the abstract opens the content region, so it is part of the model's input and its end cannot
be delimited → these cannot enter the check. Focal terms (pipeline matcher `focal_terms_v3_1`, anchoring from the whole
text; rough sentence split): 599 of the 1,916 abstracts (31 %; 28 % of all 2,136 model articles) hold ≥ 1 focal sentence;
per abstract 0: 1,317, 1: 229, 2: 108, 3: 67, 4: 67, ≥ 5: 128; median 10 sentences per abstract, median 2 focal among
those with any. Coreference cannot add articles (a replacement needs a focal antecedent inside the abstract), only
sentences within the 599.

### RL-463 — 2026-12-02 — Abstract-similarity check: coverage handling DECIDED (option c); Key Points included
Owner: "I approve option c, include Key Points". Given RL-462 (text (i) — focal sentences of abstracts after the model's own
rule — exists for 599 of the 2,136 model articles, 28 %; whole abstracts for 1,916, 90 %), both measurements are main and read
together: a split counts as visible in the text where both agree, or where text (i) covers the split's communities; where it
does not, whole abstracts are the only text evidence (discipline / style caveat stated). Coverage of each measurement reported
per community at each K. The abstract block (divider → Introduction heading) keeps Key Points / Significance statements.
Design doc entries added for RL-461 (missing there) and RL-463. K-4 chain: fits 25642946 and post-processing 25642947
finished (500 / 500; `m1_fits/stage2_K4/_aggregate*.json`, 11 cells); analysis 25642948 running since 02:10.

### RL-464 — 2026-12-02 — K 4 analysed (job 25642948): K 4 is in the band in both approaches, the smallest K there
`fit/results/stage2/stage2_analysis_K4.{json,log}`; J* = binary journals, measurement B1 (every K at its own r*), 50 fits per
K (10 hold-out groups × 5 seeds), existence ± SE over hold-out groups.
* Rule C at K 4: r* = 0.3 in both approaches (inside the r grid, no edge flag); basis check measured / interpolated 0.988
  (approach 1), 0.998 (approach 2). Existence at K 4 by r (approach 1 / 2): r 0 0.0916 / 0.0933, r 0.3 0.0962 / 0.0976,
  r 0.45 0.0954 / 0.0967, r 0.6 0.0941 / 0.0955, r 1.0 0.0874 / 0.0903.
* Band (best K 6 in both): approach 1 best 0.0981 ± 0.0022, cutoff 0.0959, band [4, 5, 6, 7, 8, 13]; approach 2 best
  0.0994 ± 0.0022, cutoff 0.0972, band [4, 5, …, 13]. K 4 clears the cutoff by 0.0003 / 0.0004 (0.14 / 0.18 SE); it lies
  0.0019 / 0.0018 below the best (0.86 / 0.82 SE) and 0.0015 / 0.0017 below K 5. K 3 (0.0922 / 0.0938) stays outside,
  so the band does not reach K 3 and the edge rule (add K 2) does not apply. B2 gives the same bands.
* Vetoes: no K in either band fails gate, ghost, alignment, convergence or mono-domain. Mono-domain (first use, RL-460):
  0 of 50 fits at every K from 3 to 13 in both approaches; K 20 approach 2 1 of 50; K 32 fails in both (approach 1 9 of
  50 fits, 0.18 mono-domain communities per fit; approach 2 14 of 50, 0.30) — outside the band anyway. The rule's
  exception (low domain's relations all at chance) is not evaluated in the per-fit flags; it would only matter at K 32.
* Track A / Track B at r* (raw, both fall with K partly by construction; gate only): K 4 0.651 / 0.752 (approach 1),
  0.687 / 0.803 (approach 2); K 6 0.557 / 0.655 and 0.556 / 0.671.
* Idea coherence (excess over the size-matched expectation, mean ± SE over 50 fits), approach 1: K 4 0.0313 ± 0.0003, K 5
  0.0327 ± 0.0003, K 6 0.0284 ± 0.0002, K 7 0.0267, K 8 0.0272, K 13 0.0193; approach 2: K 4 0.0190 ± 0.0005, K 5
  0.0219 ± 0.0002, K 6 0.0201, K 7 0.0185, … K 13 0.0113. Journal-shaped communities: 0 per fit at K 4–8 (both).
* Under the owner's parsimony rule (smallest K not worse) K 4 is now the smallest K in the band. Not decided: the
  abstract-similarity check (RL-461/463) is to inform the choice within the band first. K₁, K₂ not recorded.
Abstract check, build step run (`textcheck/abstracts.py build`, 7 min): 1,916 abstracts written, 192 boilerplate
sections dropped (Supplementary Information, trial / systematic-review registration, IRRID, graphical-abstract
captions); P2 (v3.1 matcher, anchoring from content regions + abstract) 599 ok, 1,317 no focal sentence — 1,014 blocks,
3,395 sentences. P6 run script `textcheck/run_abstract_coref.sh` written, not run (owner's permission needed).

### RL-465 — 2026-12-02 — Abstract check: coreference run (owner: "yes, run the coreference step"), text features, test
`textcheck/run_abstract_coref.sh` on incline (6 shards × 3 threads, ≈ 20 min): P6 self-test 10 / 10; 599 articles, all
merged once, 0 errors; 408 pronoun replacements. P7 keep rule (`textcheck/abstracts.py p7`): 1,857 sentences kept (35 focal
through a replacement only), the other P2 sentences were ± 1 context. Text features (`textcheck/abstract_similarity.py
text`, 16 s; R/m1_textcheck/abstracts/textsim/): TF-IDF (stop words out, sublinear tf, df ≥ 2 and ≤ 50 %) per measurement
and variant — whole abstracts 1,916 articles, 9,427 terms; focal text 599 articles, 2,612 terms; masked (focal-term
matches blanked) 9,374 / 2,563 terms. 8-word overlap with the article's own G3 units (the model's input sentences): 298 of
25,502 whole-abstract sentences (1.2 %), 249 of 1,857 focal sentences (13 %); without them 41 of the 599 focal texts are
empty. Analysis code (`run`): per approach × hold-out group, J* at each band K's r*, co-membership Σ_k p_ik p_jk averaged
over the group's 5 seeds, covered articles (≥ 0.5); level Spearman(T, C_K); increment = partial Spearman(T, C_Kl | C_Ks,
size); reverse; chance reference = a second estimate of the smaller K from a seed split (replicate: seeds 4–5 given 1–3)
against the finer K from the same split (excess = split increment − replicate); coverage of each measurement per community.
Test, approach 1, group 1, K 4 vs 5 only (one group, no SE — not a result): runs in 13 s; all 1,916 / 599 articles
covered; excess −0.007 (whole, plain) / −0.010 (focal, plain). Full run (≈ 800 fits, ≈ 2–3 CPU-h, ≈ 20 min with 10
workers) awaits the owner's permission.

### RL-466 — 2026-12-02 — Abstract-similarity check: full run (owner: "yes, run the full analysis")
`textcheck/abstract_similarity.py run --workers 10` (≈ 20 min, incline) → `fit/results/stage2/abstract_similarity.{json,log}`,
tables `abstract_similarity_tables.md`. Bug found and fixed: the run iterated hold-out groups 1–10 instead of 0–9 (group 10
has no fits and dropped out of every summary); group 0 run separately (1.5 min) and merged; summary recomputed over all 10
groups, 50 fits per K. Excess = (finer K's co-membership added to text similarity beyond K_s, seeds 4–5 given 1–3) −
(a second estimate of K_s added, same split); ×10⁻³, (excess ÷ SE over groups):
* approach 1, K 4 vs finer K, plain: whole 5 −2.7 (−0.8), 6 −1.2 (−0.5), 7 −0.8 (−0.4), 8 +1.8 (+0.8), 13 −24.5 (−8.4);
  focal 5 +2.6 (+0.6), 6 +4.6 (+1.2), 7 +3.7 (+1.1), 8 +7.5 (+2.0), 13 −8.5 (−1.9). Masked: whole 6–8 +2.8 to +6.4 (1.2–2.8
  SE); focal 5–8 +6.4 to +18.8 (2.4–7.1 SE). No-overlap: whole 8 +4.9 (2.3), focal 5 +8.1 (2.1), others < 2 SE.
* approach 2, plain: whole 5 −0.4, 6 +3.0 (0.9), 7 +1.8 (0.5), 8 −4.3 (−2.0), 9 +9.7 (+5.3), 10 +0.2, 11 −0.5, 12 −9.8
  (−4.7), 13 −5.5 (−1.4); focal 5 +0.4 (0.2), 6 +10.8 (4.8), 7 +9.4 (4.2), 8 +4.3 (1.7), 9 +17.7 (8.0), 10 +6.1 (2.6),
  11 +8.0 (2.5), 12 +5.6 (3.1), 13 +11.5 (5.9). K 9 holds in every variant (whole masked 8.1, no-overlap 7.2; focal masked
  15.6, no-overlap 7.7 SE); consecutive 8→9 +16.6 (8.3 SE) whole, +20.9 (8.0) focal; 9→10 −10.3 (−4.2) / −13.7 (−6.6).
* K 5 vs K 4: no plain measurement in either approach shows an excess (|excess| ≤ 0.8 SE).
* Level Spearman(T, C_K) is highest at K 4 in every measurement and approach (e.g. whole plain approach 1 0.090 → 0.054 at
  K 13; focal plain approach 2 0.173 → 0.115). Reverse (K_s added beyond K_l) exceeds the increment in every comparison
  from K 4 (e.g. approach 2 whole 4→9 increment 0.046, reverse 0.062); no seed-split yardstick computed for the reverse.
* Coverage per community: whole abstracts carry ≥ 0.82 of every community's article mass at every K. Focal text (overall
  0.28): minimum community share 0.23 (K 4) → 0.20 (K 6) → 0.16–0.17 (K 8–9) → 0.12–0.13 (K 13); communities below half the
  overall share per fit: 0 at K 4–5, 0.02 at K 6–7, 0.07–0.18 at K 8, 0.11 at K 9 (approach 2), 0.36–0.76 at K 10–13
  (approach 2), 0.98 at K 13 (approach 1).
* Confound to state: band K are compared at their own r* (measurement B1), so r differs across K (approach 2: K 4–8 r 0.3
  except K 7 0.45; K 9–12 0.6; K 13 1.0); K 10–12 share K 9's r without its excess.
No rule for reading the excess (threshold, which measurements) was fixed before the run; interpretation and the K choice are
the owner's.

### RL-467 — 2026-12-02 — Abstract check: approach 2, K 6 vs K 9 (owner: "yes, run the K 6 vs K 9 comparison")
`abstract_similarity.py run --approach 2 --K 6,9` (16 s) → `fit/results/stage2/abstract_similarity_A2_K6_K9.{json,log}`;
10 groups, 50 fits per K, 1,916 / 599 articles. Excess of K 9 over K 6 (×10⁻³, mean ± SE over groups; ÷ SE): whole plain
+7.0 ± 2.8 (2.5), masked +7.5 ± 2.8 (2.7), no-overlap +8.1 ± 2.8 (2.9); focal plain +7.4 ± 3.4 (2.2), masked +10.7 ± 3.0
(3.6), no-overlap +5.8 ± 3.0 (1.9). Relative to the replicate (a second estimate of K 6): whole 0.0368 vs 0.0298 (+23 %),
focal 0.0728 vs 0.0653 (+11 %). Reverse (K 6 beyond K 9): whole 0.0412 vs increment 0.0436; focal 0.1006 vs 0.0768.
Smaller than K 9 over K 4 (whole +9.7, 5.3 SE; focal +17.7, 8.0 SE). Focal text covers K 9's communities (0.11 per fit
under half the overall share).

### RL-468 — 2026-12-02 — Measurements (a)–(e) at the candidate K (owner: "run a, b, c, d and e"); saved fits only
Cells: J* at each K's r* (B1); approach 1 K 4, 5, 6; approach 2 K 4, 5, 6, 9 (K 5 = bridge to the earlier inspection);
10 groups × 5 seeds. Code: `fit/stage2_readings.py` (new: (b) reproducibility within groups across seeds and across groups
(seed 1 vs seed 1 of the other 9 groups), chance by shuffled articles; (c) people vs idea coherence per fit, d1_extra /
swap_link_measure measurements), `--sets` in `fit/stage2_inspection.py`, `--set stage2` in `fit/membership_readings.py`
(label A_s2), `--stage2` in `fit/sufficient_members.py`. Outputs `fit/results/stage2/{inspection_K4/, stage2_readings.json,
membership_readings_stage2.json, sufficient_members_stage2.json}` (≈ 15 min, incline, 10 workers).
* (a) Inspection (group 1, lowest-loss seed). Both approaches, K 4: BERT / transformer applications (0.34–0.36 of article
  mass), LLM deployment / mental-health applications (0.23–0.26), ChatGPT users' experiences (0.22–0.24), LLM performance
  vs humans on tests (0.16–0.20); reproducibility 0.75–0.89 (chance 0.29–0.41). K 6: three persist (≥ 73 % of mass from one
  K-4 community); K 4's "LLM performance" theme divides into fine-tuned LLMs for detection / therapy (0.12–0.15) and LLMs
  as subjects of cognitive tests (theory of mind, personality, GPT-4 / Claude / Gemini; 0.12–0.13), plus a new mixed
  community (psycholinguistics, surprisal, word frequency; from 3 K-4 communities; 0.17–0.21, reproducibility 0.64–0.68,
  chance 0.22–0.26). Approach 2 K 9: the six K-6 themes persist (44–73 % from one); three small new communities — reviews
  of LLMs in mental health (0.065, 0.52 / 0.15), a mixture of AI-mentality / theory-of-mind / psycholinguistics (0.054,
  0.47 / 0.14), LLM-generated norms and human ratings (0.040, 0.44 / 0.13).
* (b) Reproducibility, chance-adjusted (mean − chance) ÷ (1 − chance), mean over communities, groups: within groups
  approach 1 K 4 0.70, K 5 0.63, K 6 0.61; approach 2 K 4 0.71, K 5 0.64, K 6 0.60, K 9 0.50. Across groups approach 1
  0.64 / 0.56 / 0.54; approach 2 0.65 / 0.57 / 0.51 / 0.42. Communities within 0.2 of chance across groups: 0 at K 4–5;
  approach 2 K 6 0.017 ± 0.017 (≈ 0.1 per fit), K 9 0.089 ± 0.022 (≈ 0.8 per fit, 5.5 % of article mass); smallest
  community across groups approach 2 K 4 0.69, K 6 0.50, K 9 0.33 (chance 0.18).
* (c) Coherence (co-membership excess of pairs sharing an entity, ÷ all-pairs mean = relative): idea relative excess
  rises with K (approach 1 0.118 / 0.153 / 0.164; approach 2 0.069 / 0.100 / 0.114 / 0.137) as all-pairs co-membership
  falls. People ÷ idea (relative): approach 1 author 6.15 ± 0.08 / 5.98 ± 0.10 / 6.75 ± 0.08; approach 2 co-author tie
  21.4 ± 0.5 / 19.1 ± 0.3 / 21.8 ± 0.3 / 25.1 ± 0.6, organisation 3.46 / 3.04 / 3.42 / 3.84, journal 3.41 / 2.62 / 2.42 /
  2.31. Interpretation: K 5 is the least people-led; K 9 separates co-author ties most relative to ideas (+17 % over K 4 / K 6).
* (d) Membership measurements: R1 chance-adjusted agreement falls with K in every facet (approach 2 child 0.77 / 0.67 / 0.62 /
  0.53, article 0.68 / 0.60 / 0.54 / 0.46; approach 1 child 0.77 / 0.66 / 0.64); entities within the chance range small
  and flat (R1 1–6 %, R2 0.4–4 %); placed share 0.59–0.99 by facet, rising slightly with K.
* (e) Sufficient members: no community without members (failure check passes everywhere). "Relatively small" (k 2.5,
  q 0.3): 0 at K 4–5; approach 1 K 6 0.133 of communities (semantic, diffuse 0.067); approach 2 K 6 0.067 (child), K 9
  0.256 (social 0.144, child 0.111; social diffuse 0.067). Member mass: smallest relative social member mass approach 2
  K 9 0.34 (0.056 of communities below 0.5); elsewhere ≥ 0.5.

### RL-469 — 2026-12-03 — Measurements (i)–(iii) at the candidate K (owner: "Please run i ii and iii"); saved fits only
`fit/stage2_k_readings.py` → `fit/results/stage2/stage2_k_readings.{json,log}` (16 s, 10 workers). Cells as RL-468.
* (i) Split vs rearrangement (articles; mean ± SE over groups, all 25 seed pairs per group). Nesting = mass-weighted share
  of a finer community's article membership in its largest coarser community; replicate = another seed of the coarser K
  in place of the finer fit; mixed = main origin < 0.6. Approach 1: 4→5 0.679 vs replicate 0.725 (−0.047 ± 0.003), mixed
  0.32 of communities / 0.26 of mass (replicate 0.05); 4→6 0.626 (−0.100 ± 0.004), mixed 0.50 / 0.44; 5→6 −0.045, mixed
  0.48 (replicate 5→5 0.29). Approach 2: 4→5 −0.055, mixed 0.35 / 0.28 (replicate 0.09); 4→6 −0.108, mixed 0.49 / 0.42;
  4→9 −0.145, mixed 0.65 / 0.53; 6→9 −0.060, mixed 0.68 (replicate 6→6 0.46). Chance (shuffled articles) 0.24–0.37.
  Across groups (seed 1 per group, chance-adjusted cross-group reproducibility): mixed communities 0.43–0.48 at K 5 / 6,
  0.34–0.35 at K 9; single-parent 0.57–0.65. Child hyperedges: same direction, smaller excess (−0.02 to −0.10), high
  replicate mixed shares (0.28–0.80; diffuse child memberships). Interpretation: K 5 and K 6 partly rearrange K 4 (about a third
  of K-5 and half of K-6 communities draw on several K-4 communities), consistently across groups (mixed communities
  reproduce well above chance, below single-parent ones); K 5's own seeds disagree more than K 4's (replicate mixed 0.29–
  0.32 vs 0.05–0.09).
* (ii) Held-out gain over the degree-only reference, K − K 4 paired by group (×10⁻³): semantic existence approach 1 K 5
  +2.0 ± 1.5, K 6 +2.4 ± 1.2 (K 4 0.029); approach 2 K 5 +2.0 ± 1.1, K 6 +1.9 ± 1.3, K 9 +1.0 ± 1.6 (K 4 0.027). Social
  (affiliation) existence approach 1 +0.2 / +0.4 (≤ 1.6 SE; K 4 0.002); approach 2 K 5 +0.5 ± 0.5, K 6 +1.4 ± 0.4, K 9
  +2.4 ± 0.5 (K 4 0.003). Semantic value approach 1 −10.7 ± 1.0 / −12.9 ± 1.5 (K 4 0.115); approach 2 −9.8 / −14.6 /
  −20.8 (K 4 0.113). The affiliation relation is binary (no value score).
* (iii) Domain presence per community: every community present (≥ 0.5) in both domains at K 4–6 in both approaches; none
  below 0.25. Smallest semantic presence 0.91 (K 4) → 0.79 (K 5) → 0.67–0.69 (K 6); smallest social approach 1 0.84 /
  0.83 / 0.80, approach 2 0.65 / 0.64 / 0.71; approach 2 K 9 smallest social 0.42, 0.13 of communities below 0.5 social.

### RL-470 — 2026-12-03 — Measurement (i) corrected by a noise-matched check: the "rearrangement" is mostly the finer K's own seed noise
While writing the explanation of (i) (owner: "Please elaborate more on point i. A propper expl;anation is needed"): the
replicate yardstick of RL-469 measures K 4's seed noise only, while finer fits are noisier themselves (approach 2: two
K-6 fits nest 0.60 into each other). Check (`fit/stage2_merged_check.py` → `fit/results/stage2/stage2_merged_check.{json,log}`,
3 s): a finer fit a mapped onto a K-4 fit c and onto another finer fit b merged into c's communities (same number of
targets), chance-adjusted per target (merging makes target sizes more unequal: chance 0.41–0.50 vs 0.35–0.37). Merged
minus K 4, chance-adjusted, mean ± SE over groups: approach 1 K 5 +0.000 ± 0.010, K 6 +0.037 ± 0.008; approach 2 K 5
−0.011 ± 0.007, K 6 +0.003 ± 0.010. Raw (unadjusted) differences were +0.028 to +0.080. **Correction of RL-469's measurement
and of the message to the owner of 2026-12-03 ("rearrangement is real and consistent"):** for K 5 (both approaches) and
approach 2 K 6, a finer fit agrees with another finer fit's cut no better than with K 4, so their lower nesting into
K 4 is mostly their own seed-to-seed variability, not a consistent alternative cut; approach 1 K 6 has a modest
systematic part (4.6 SE). RL-469's measured numbers stand. GLOSSARY E8 extended (noise-matched yardstick).

### RL-471 — 2026-12-03 — Measurement (iii) re-read with the aligned numbering: identical
While writing the explanation of (iii) (owner: "Could you please also elaborate on iii?"): presence by domain pairs
community k across facets, so it needs the aligned numbering (GLOSSARY E2); RL-469 read the fitted numbering
(measures.json). `fit/stage2_k_readings.py` now reads aligned.json's domain_presence as the main measurement, fitted beside it;
rerun (16 s): every value identical to RL-469 — these fits start the social core diagonal (social_link_start
"diagonal"), alignment moved no community (moved share 0 in every facet; match strength aligned ≈ 1.00). Domains:
semantic = child×article, parent×child (child×child excluded, RL-377); social = approach 1 author×article,
author×affiliation, article×journal; approach 2 article×affiliation, article×article (co-author ties), article×journal.

### RL-472 — 2026-12-03 — Correction: affiliation held-out gain is not small relative to its reference
Message to the owner of 2026-12-03 on measurement (ii) said affiliation ties are "barely predictable beyond degree at any
K"; that read absolute AP only. Against the degree-only reference (within-class AP, tie weights; all fits of J* at r*,
stage-2 cells): approach 1 author×affiliation AP 0.0034 vs 0.0016 (+109 %) at K 4, 0.0038 (+136 %) at K 6; approach 2
article×affiliation 0.0129 vs 0.0104 (+24 %) at K 4, 0.0144 (+38 %) at K 6; semantic for comparison child×article +24 to
+26 %, parent×child +38 to +48 %. Absolute AP is low because affiliation ties are rare among the cells (chance AP 0.0013 /
0.0059). Corrected in the next message to the owner (which also wrongly said the correction was already recorded).

### RL-473 — 2026-12-03 — Does approach 2's people grouping cost idea representation? Paired approach differences (measurement only)
Owner's question. From saved results (stage2_readings, stage2_k_readings, abstract_similarity), approach 2 − approach 1
paired by hold-out group (shared hidden cells), mean ± SE over 10 groups, K 4 / 5 / 6:
* idea coherence (relative co-membership excess of article pairs sharing ≥ 1 child hyperedge): −0.049 ± 0.002 (−41 %),
  −0.053 (−34 %), −0.050 (−30 %); absolute −39 % / −33 % / −29 %.
* semantic held-out existence gain (child×article, parent×child; over the degree-only reference): −0.0013 ± 0.0004 (−4 %),
  −0.0012 ± 0.0007 (−4 %), −0.0018 ± 0.0009 (−6 %); value gain −2 % / −1 % / −4 % (−0.0039 ± 0.0008 at K 6).
* abstract agreement level (Spearman of text similarity with co-membership): whole plain +0.0094 ± 0.0013 (+10 %), +0.0081
  (+10 %), +0.0072 (+9 %); focal plain +6 % / +4 % / +11 %; masked variants +8 to +18 %.
Interpretation: approach 2 groups articles that share hyperedges markedly less, predicts hidden semantic ties slightly less
(within D1-M1's δ = 10 %), and its groupings agree more with abstract text similarity — which may itself carry shared
authorship (co-authors' abstracts resemble each other); not separated here.
Also: "two K-5 fits disagree on 29–32 % of communities" (RL-469 replicate mixed share) reformulated for the owner — mean
share, over all ordered seed pairs and groups, of one fit's communities with < 60 % of their article mass in any single
community of the other fit (≈ 1.5 of 5 per fit pair; K 4: 0.05–0.09, ≈ 0.2–0.35 of 4).

### RL-474 — 2026-12-03 — Abstract agreement without co-authored pairs (owner: "yes, run the comparison without co-author ties")
`textcheck/abstract_agreement_coauthor.py` → `fit/results/stage2/abstract_agreement_coauthor.{json,log}` (34 s, rerun once to
add the length-only partial). Co-authored pair = shares ≥ 1 person (author×article, or a co-author tie; all ties incl.
hidden): 848 of 1,834,570 whole-abstract pairs (0.05 %), 175 of 179,101 focal pairs. Approach 2 − approach 1, paired by
group, K 4 / 5 / 6, plain variant:
* all pairs (reproduces RL-473): whole +0.0094 / +0.0081 / +0.0072; focal +0.0099 / +0.0065 / +0.0141.
* without co-authored pairs: whole +0.0092 / +0.0078 / +0.0069; focal +0.0097 / +0.0062 / +0.0138 — unchanged.
* partial given text length (rank of log words_i + log words_j): whole +0.0067 ± 0.0013 / +0.0055 ± 0.0018 / +0.0052 ±
  0.0020; focal +0.0032 ± 0.0015 / −0.0013 ± 0.0021 / +0.0027 ± 0.0019. Adding the co-author indicator changes these by
  ≤ 0.0005. Masked variants the same pattern (focal +0.0036 / +0.0005 / +0.0036).
* co-authored pairs only (few pairs; descriptive): whole approach 2 slightly higher (0.32 vs 0.30 at K 4); focal approach 2
  lower (0.19 vs 0.25 at K 4, 0.10 vs 0.27 at K 6) — among co-authored articles approach 2's co-membership follows the
  focal text less.
Interpretation: approach 2's higher abstract agreement is not a co-authorship effect (too few co-authored pairs; the indicator
adds nothing). In the focal text it is mostly a text-length effect — after length control the approaches differ by ≤ 2 SE;
in whole abstracts about a third goes with length and +0.005–0.007 (3–5 SE, ≈ 6 % of the level) remains for approach 2.
The K-choice interpretations of RL-466 / 467 already control length, so they are unaffected. Shared journals or organisations
(other routes for a people / venue effect) not tested.

### RL-475 — 2026-12-03 — Abstract agreement: shared journal and shared organisation (owner: "yes, run the journal and organisation check")
`textcheck/abstract_agreement_coauthor.py` extended (same journal from article×journal, shared organisation from
article×affiliation; build matrices, indices only) → same outputs (34 s). Pairs (whole abstracts): same journal 49,089
(2.7 %), shared organisation 12,417 (0.7 %), any of the three links 61,081 (3.3 %); focal 5,115 / 1,538 / 6,602 of 179,101.
Approach 2 − approach 1, plain, K 4 / 5 / 6, paired by group:
* whole, length-controlled +0.0067 / +0.0055 / +0.0052; + journal indicator +0.0067 / +0.0054 / +0.0052; + organisation
  +0.0065 / +0.0053 / +0.0050; + all three links +0.0063 ± 0.0013 / +0.0051 ± 0.0018 / +0.0048 ± 0.0019 (4.8 / 2.8 /
  2.5 SE). Without the linked pairs (no length control): +0.0090 / +0.0074 / +0.0067. Masked the same.
* focal, length + all three: +0.0029 ± 0.0015 / −0.0016 ± 0.0021 / +0.0024 ± 0.0019 (≤ 1.9 SE).
Interpretation: direct shared people, journals or organisations do not explain approach 2's whole-abstract advantage; after
length and all three links it is +0.005–0.006 (≈ 6–7 % of the level; 2.5–4.8 SE). Indirect social proximity (e.g.
co-authors of co-authors, institutional networks) not tested.

### RL-476 — 2026-12-03 — Degree-corrected coherence excess (owner: "I think we need to have a degree corrected excess as well")
New `fullscale_pipeline/m1/fit/stage2_dc_coherence.py` (definition GLOSSARY E9, last paragraph); people pair sets factored
out of `fit/swap_link_measure.py` into `people_entities()` (no change in output). Same cells, fits and visible-tie pair
sets as RL-468 (c): approach 1 K 4/5/6, approach 2 K 4/5/6/9, 10 groups × 5 seeds (78 s, 10 workers). Check: the
uniform-null excess reproduces RL-468 exactly (all 5 seeds of approach 2 K 4 group 0, every pair set). Mean ± SE over
groups; differences paired by group. Author pairs (approach 1) and co-author-tie pairs (approach 2) are the same 1,107
pairs (34.6 % of articles have one); journal pairs identical; organisation pairs differ (approach 1 via authors).
* Idea relative excess, approach 1 vs approach 2 (uniform → degree): K 4 0.118 vs 0.069 (−41 %) → 0.094 vs 0.068
  (−28 %; −0.026 ± 0.001); K 5 −35 % → −29 % (−0.040 ± 0.001); K 6 −30 % → −28 % (−0.043 ± 0.001). The correction lowers
  approach 1's idea excess (K 4 −21 %: articles with many shared hyperedges sit together anyway) and barely approach 2's
  (−2 %).
* Same 1,107 author / co-author pairs, relative excess approach 2 − approach 1: K 4 +0.74 → +0.57 ± 0.03; K 6 +1.37 →
  +0.94 ± 0.03. Approach 2's co-author degree null lies above its uniform null (K 4 0.292 vs 0.274; K 9 0.156 vs 0.131):
  articles that have co-author ties share communities with each other more than average articles; approach 1's does not
  (0.262 vs 0.265).
* People ÷ idea relative ratio, K − K 4 (uniform → degree): approach 1 author K 5 −0.17 ± 0.11 → −1.12 ± 0.09 (−14 % of
  7.96), K 6 +0.60 ± 0.11 → −0.96 ± 0.13 (−12 %); approach 2 co-author K 5 −2.32 ± 0.39 → −2.20 ± 0.41 (−11 % of 19.5),
  K 6 +0.41 ± 0.67 → −1.11 ± 0.60 (1.8 SE), K 9 +3.70 ± 0.79 → +1.71 ± 0.75 (+9 %, 2.3 SE). Journal ÷ idea falls with K
  in both approaches under both nulls; organisation ÷ idea (degree) falls slightly in approach 1 (−0.19 / −0.20), within
  2 SE of 0 in approach 2 except K 5 (−0.15 ± 0.07).
Interpretation: approach 2's lower idea coherence holds after degree correction, smaller (28–29 % at every K, 26–36 SE; was
30–41 %). The K measurements change: approach 1 K 6 is no longer more people-led than K 4 (it is less, like K 5); approach 2
K 9's extra people-lean halves (+17 % → +9 %, 2.3 SE); "K 5 the least people-led K" holds only in approach 2 — in
approach 1 K 5 and K 6 are about equal.

### RL-477 — 2026-12-03 — Summed-size sensitivity check of the weighted article memberships (owner: "yes, run the summed-size sensitivity check")
New `fullscale_pipeline/m1/fit/stage2_summed_size.py`. Main measurement (ticket 100): column weight by squared size,
w_k = sqrt(Σ_r ‖S_{r,k}‖²), S_{r,k} = Ũ_art[:,k] (Z̃_r[k,:] Ũ_gᵀ). Variant: summed size v_k = Σ_r Σ_l Z̃_r[k,l] b_l
(b_l = column sum of the other facet's normalised factor matrix, observed rows when it is the row facet; article×article
both sides; floor and 1e-3 cut-off as the main measurement); p_ik ∝ Ũ_art[i,k] v_k is exactly the share of article i's
reconstructed tie weight (summed over the relations involving articles) passing through community k. Check: v_k ×
Ũ_art[i,k] equals the explicit row / column sums of each community's part of the reconstruction to 7e-13 (approach 1
and 2, K 4, group 0, seed 1). Same cells and pair sets as RL-476 (2.5 min, 10 workers). Mean ± SE over 10 groups.
* Membership difference, summed vs squared, K 4 / 5 / 6 (both approaches): mean per-article total variation distance
  0.023–0.034 (95th percentile 0.15–0.17); main community changes for 3.8–5.6 % of articles; Pearson correlation of
  co-membership over all pairs 0.987–0.992. Approach 2 K 9: 0.056 (95th pct 0.24), 8.3 %, 0.974. Community weight
  shares can move more than memberships (approach 2 K 4 group 0 seed 1: squared 0.18 / 0.28 / 0.27 / 0.28, summed
  0.29 / 0.24 / 0.27 / 0.21) — articles concentrated on one community change little.
* Approach 2 − approach 1, degree null, squared → summed: idea relative excess K 4 −0.026 → −0.027, K 5 −0.040 → −0.041,
  K 6 −0.043 → −0.043 (± 0.001); same author / co-author pairs K 4 +0.57 → +0.59, K 5 +0.73 → +0.74, K 6 +0.94 → +0.98.
* People ÷ idea ratio, K − K 4, degree null, squared → summed: approach 1 author K 5 −1.12 → −1.18, K 6 −0.96 → −0.94
  (± 0.09–0.13); approach 2 co-author K 5 −2.20 → −2.56 (± 0.40), K 6 −1.11 → −1.36 (± 0.60), K 9 +1.71 ± 0.75 →
  +2.04 ± 0.77.
* Uniform null is more sensitive at approach 2 K 6 / K 9: co-author ÷ idea K 9 − K 4 +3.70 ± 0.79 → +1.02 ± 0.67;
  idea relative excess at K 9 +0.015 ± 0.001 (11 % of 0.137) with summed size.
Interpretation: the conclusions of RL-468 / 476 do not depend on the form of the column weight under the degree null; the
uniform-null people-lean of approach 2 K 9 does (it falls to 1.5 SE with summed size). Memberships at K 4–6 differ by
about 2–3 % of an article's membership on average.

### RL-478 — 2026-12-03 — Summed-size re-run of the membership-based measurements, with a seed-noise yardstick (owner: "yes, re-run them with summed size and the seed-noise yardstick")
`fit/measures.weighted_memberships` gains a switch (environment `M1_WEIGHT_FORM=summed`; default squared, unchanged;
summed size without the observed-row mask — differs from RL-477's masked form by ≤ 0.003 in any membership, 0 for
articles and child hyperedges). New: `fit/stage2_seed_yardstick.py`, `fit/stage2_vetoes_weightform.py`,
`fit/stage2_weightform_compare.py`; chain `fit/results/stage2/weightform/run_all.sh` (≈ 25 min, 10 workers); tables
`weightform/compare.log`, `compare.json`. Cells as RL-468 (approach 1 K 4/5/6, approach 2 K 4/5/6/9; 10 groups × 5 seeds).
Checks: the squared veto re-run reproduces the stored aggregations (stage 1, 2, 2_K4) in all 70 groups (Track A/B
adjusted to 1e-14, identical fails); the restricted squared abstract runs reproduce RL-466's comparisons exactly.
* Seed yardstick (squared; summed the same): two seeds of one cell and group, communities matched — mean per-article
  total variation distance 0.23 / 0.30 / 0.34 (approach 1 K 4 / 5 / 6), 0.22 / 0.30 / 0.35 / 0.44 (approach 2 K 4 / 5 /
  6 / 9); articles whose largest membership is in a different matched community 24 / 31 / 35 % and 23 / 30 / 36 / 45 %;
  co-membership correlation over all pairs 0.56 / 0.48 / 0.43 and 0.59 / 0.50 / 0.42 / 0.36. Squared vs summed of one
  fit (RL-477): 0.023–0.034 (K 9 0.056), 4–6 % (8 %), ≥ 0.987 (0.974) — about one tenth of the seed difference.
* Vetoes: gate, ghost and tie-alignment fails 0 of 50 fits in every cell under both forms (group-level and per-fit
  measurements). Track A chance-adjusted stability summed − squared +0.000 to +0.004 (levels 0.47–0.69); Track B −0.004 to
  +0.015; tie alignment (adjusted) +0.005 to +0.014 (levels 0.32–0.39).
* Reproducibility of communities (article memberships): within-group excess over chance +0.003 to +0.006 (levels
  0.40–0.48), across groups +0.003 to +0.007; near-chance communities unchanged except approach 2 K 9 within group
  2.2 % → 1.6 % (−0.007 ± 0.003).
* Nesting: excess over the replicate changes ≤ 0.004 (signs unchanged); share of mixed finer communities (articles)
  4 → 5 falls 0.32 → 0.28 (approach 1) and 0.35 → 0.31 (approach 2), ± 0.005–0.006; child mixed share +0.02–0.03 for
  approach 2 4 → 9 and 6 → 9.
* Abstract check (split excess over the seed replicate): summed size raises every finer-K comparison by +0.000 to
  +0.007 (paired SE 0.0004–0.001; about one between-group SE). Approach 1, focal plain 4 → 6 +0.005 ± 0.004 → +0.011 ±
  0.004 (3.0 SE); whole plain 4 → 5 / 4 → 6 stay ≈ 0. Approach 2: 4 → 9 whole plain +0.010 ± 0.002 → +0.014 ± 0.002, focal
  +0.018 → +0.025; 4 → 6 focal +0.011 → +0.016 (6.4 SE), whole +0.003 → +0.006 (1.9 SE); 6 → 9 whole +0.007 (2.5 SE) →
  +0.010 (3.9 SE), focal +0.007 (2.2 SE) → +0.012 (3.3 SE). Levels change ≤ 0.007.
* Abstract agreement, approach 2 − approach 1: +0.001 to +0.003 larger with summed size; whole abstracts after length
  and all three links +0.006–0.008; focal text after length K 4 +0.003 ± 0.002 → +0.005 ± 0.002 (2.9 SE), K 5 ≈ 0, K 6
  +0.004 ± 0.002.
Interpretation: the form of the column weight changes no veto, no reproducibility or nesting conclusion and no approach
comparison. It shifts the abstract check systematically towards finer K (by about one between-group SE): approach 2
K 6 and K 9 become clearer, and approach 1 K 6 reaches 3 SE in the focal plain measurement. Seed-to-seed differences in
article memberships are about ten times larger than the weight-form difference: 23–45 % of articles change their
largest community between two seeds of the same cell (new measurement; community-level reproducibility stays well above
chance).
*Addendum RL-478 (2026-12-03): the K protocol reads its vetoes under the aligned numbering (`_aggregate_aligned.json`);
the veto re-run above used the fitted numbering. Re-run with M1_ALIGNED=1, both forms (`weightform/vetoes_aligned_*.json`,
`compare_vetoes_aligned.json`): reproduces the stored aligned aggregations in all 70 groups (to 3e-15, identical fails)
and gives the same results — every one of the 350 fits has identity alignment permutations (share of reconstructed tie
weight on matching numbers ≥ 0.999 in every relation, median ≥ 0.99998), so the two numberings coincide here.*

### RL-479 — 2026-12-04 — Planted off-diagonal test recorded (to run during stage 3); GLOSSARY E9 corrected (no fits)
Owner: "please make a record to plan and run planted world test for the offdiagonal values while stage 3 will be
fitting" → design doc entry 2026-12-04 (question, hypothesis, proposed world, arms, measurements and interpretation rule; details not
decided; nothing built). Basis: `fit/worlds.planted_truth` (code-check world, RL-208–210) extended with planted
off-diagonal cells ρ·√(Z_kk Z_ll); proposed 160 fits on small worlds (ρ 0 / 0.1 / 0.3 / 0.6 × social or semantic link ×
trial or 4× density × production or truth start × 5 world seeds), after K₁ / K₂ are chosen.
Owner: "you can correct glossary e9" → GLOSSARY E9 rewritten: Newman (2016) equivalence for hard partitions only; KL =
Poisson-like likelihood for weighted ties; uniform-null and degree-corrected excess are self-pair-excluded variants of
fuzzy modularity on the article projection; tie alignment = observed term of a weighted bipartite fuzzy modularity (Barber
2007) with a permutation reference, related not identical; diagonal cores in practice leave soft memberships, community-
specific within strengths and several relations as the differences from the planted-partition model; null model vs null
distribution (Guimerà, Sales-Pardo & Amaral 2004).

### RL-480 — 2026-12-04 — Largest / second-largest membership at the stage-2 candidate K; main-community change by margin (saved fits only)
Owner: "do we know the distribution of the largest and second largest community membership values under k=4,5 and 6?"
(question on the validity of the main-community closure ratio, option (b1), under a soft partition). Cheap reporting,
run without a separate approval (standing rule). `fit/stage2_membership_margins.py` → `fit/results/stage2/membership_margins.json`
(stage-2 cells approach 1 K 4/5/6, approach 2 K 4/5/6/9; 10 groups × 5 seeds; weighted memberships, squared size;
entities with ≥ 1 visible tie; ≈ 1 min, incline, 10 workers). p1 / p2 = largest / second-largest membership, margin =
p1 − p2; mean over seeds per group, mean ± SE over groups (SE ≤ 0.012 throughout).
* Articles: median p1 1.000 (approach 2 K 9: 0.989); 25th percentile 0.93 / 0.90 / 0.90 (approach 1 K 4/5/6), 0.88 /
  0.85 / 0.83 / 0.75 (approach 2 K 4/5/6/9); margin < 0.2 for 6.4–6.9 % (approach 1), 7.2–8.9 % (approach 2 K 4–6),
  11.3 % (K 9).
* Margin < 0.2, K 4 → K 6: child hyperedges 23–26 % (median p1 0.80–0.84); journals 21–27 %; authors 15–18 %;
  organisations 10–11 % (approach 1), 13–16 % (approach 2); parents 6–8 %.
* Share of visible tie weight with at least one end of margin < 0.2, K 4 → K 6: article×journal 50 → 59 % / 44 → 61 %;
  child×article 39 → 42 %; parent×child 39–45 %; author×affiliation 25 → 29 %; article×affiliation 29 → 35 %;
  author×article 22 → 25 %; article×article 13 → 15 %.
* Main community changed between two seeds (articles, matched communities): all 24 / 31 / 35 % (approach 1 K 4/5/6),
  23 / 30 / 36 / 45 % (approach 2 K 4/5/6/9). By the article's margin in the first seed: < 0.1 → 52–66 %; ≥ 0.5 →
  19–41 %. Articles with margin ≥ 0.5 are 76–85 % of articles and give 68–76 % of all changes.
Interpretation: near ties raise an article's chance of changing main community between seeds (about 2.5 × at K 4), but most
changes are of articles that are sharp within each seed — the communities' boundaries differ between seeds (consistent
with RL-470). Within one fit, the within / crossing class of 13–61 % of tie weight (by relation) is decided by an
argmax on a near tie (margin < 0.2).

### RL-481 — 2026-12-04 — Closure measurements at the stage-2 candidate K, soft (main) and hard (beside) — option (b1)
Owner: "run b1 with the soft version as main and hard beside". `fit/stage2_closure.py` → `fit/results/stage2/
stage2_closure.{json,log}` (stage-2 cells approach 1 K 4/5/6, approach 2 K 4/5/6/9; 10 groups × 5 seeds, 350 fits; aligned
numbering; weighted memberships, squared size; 6.5 min, incline, 10 workers). Definitions GLOSSARY E10: soft ratio =
reconstructed ÷ observed between share with every tie (cell) weighted by 1 − co-membership; hard ratio = the same with
main communities (= `fit/closure_check.py`), also split by margin band (both ends margin ≥ 0.2 vs an end < 0.2); standing
interpretations: off-diagonal share, co-membership on crossing / within ties. Validation: hard ratio identical to
`closure_check.one` (6 digits, 10 relation-fits); soft reconstructed share identical to a dense brute-force computation
(8 digits, 4 relation-fits). Mean ± SE over groups; seed SD = mean within-group SD. Provisional figure (not committed):
`fit/results/stage0/provisional_plots/stage2_closure_ratio.png`.
* Off-diagonal share of reconstructed tie weight 0.000 in every relation and cell (cores diagonal at stage 2).
* Soft ratio (K 4 → K 6; SE ≤ 0.008, seed SD ≤ 0.013 except article×article 0.034–0.044): child×article 0.993 → 0.978
  (approach 1), 0.995 → 0.988 (approach 2); article×journal 0.987 / 0.997–0.999; parent×child 1.053 → 1.038 / 1.049 →
  1.036; author×article 1.035 → 1.062; author×affiliation 1.074 → 1.094; article×affiliation 1.046 → 1.034; article×article
  1.060 → 0.992 (K 6 − K 4 −0.068 ± 0.009, ≈ 2 seed SD). K 9: all 0.99–1.03.
* Hard ratio (K 4 → K 6): child×article 0.956 → 0.922 / 0.960 → 0.936; article×journal 0.94 / 0.96–0.97; parent×child
  1.14 → 1.10 / 1.12 → 1.08; author×article 1.00 → 1.12; author×affiliation 1.17; article×affiliation 1.06–1.07;
  article×article 0.976 → 0.864 (seed SD 0.06).
* Hard, by margin band: ties with both ends sharp (41–87 % of tie weight) — child×article 0.87 → 0.78 (approach 1),
  0.89 → 0.81 (approach 2); article×journal 0.83–0.91; article×article 0.92 → 0.81; parent×child 1.13–1.27; social
  affiliation 1.10–1.18. Ties with an end near a tie: 0.95–1.09 (child×article 1.01).
* Approach 2 − approach 1 (shared relations, soft): ≤ 0.012 in size.
Interpretation: under the soft measurement the model reconstructs as much tie weight between communities as the data have, within
±10 % in every relation at every candidate K (largest: author×affiliation +9 %, less closed than the data; known
single-affiliation effect, RL-322); no relation is over-closed by more than 2.2 %. The hard measurement is further from 1 in
both directions and more variable. The split by margin shows where crossing weight is reconstructed: ties between two sharply
placed entities in different main communities are under-reconstructed (78–91 % in child×article, article×journal,
article×article, falling with K), ties at near-tie entities at ≈ 1 — the mixed-membership mechanism of RL-275/277 (the
margin is the model's own, so this split describes the mechanism, not an independent defect). K 6 vs K 4: changes ≤ 0.03
in size except article×article (soft −0.07, from slightly less closed than the data to balanced).

### RL-482 — 2026-12-04 — K₁ = K₂ = 4 recorded, K 6 reserve (owner decision; no fits)
Owner: "you can record selecting K=4 as the main value to proceed and 6 as the reserve value" → design doc entry 2026-12-04
(both approaches; basis RL-464, 466, 469, 470, 478, 481; K 5 not the reserve because it adds nothing detectable beyond K 4,
while K 6 does in both approaches). Stage 3 comparisons and the planted off-diagonal test (K_true) at K 4. Owner's question
on a penalty for under-reconstructed crossing ties between sharply placed entities recorded as raised, not decided, with the
assistant's assessment and proposed cheap measurements (held-out existence by tie class; residual between-community weight).

### RL-483 — 2026-12-04 — Crossing ties between sharply placed entities: (a) held-out existence by tie class, (b) residual weight per community pair (owner: "Please run a and b"); saved fits only
`fit/stage2_crossing_ties.py` → `fit/results/stage2/crossing_ties.{json,log}` (4 min, 10 workers); approach 1 / 2 × K 4 / 6,
10 groups × 5 seeds, aligned numbering, weighted memberships (squared size). Validation: overall held-out AUC (model and
degree-only rule) identical to `measures.heldout_two_part`; between-community shares (soft and hard) identical to
`stage2_closure` (6 digits, one fit, all relations). Provisional figure (not committed):
`fit/results/stage0/provisional_plots/stage2_crossing_ties_heldout.png`.
* (a) Hidden cells classed by their ends' memberships (fitted on visible ties): both sharp (margin ≥ 0.2) and crossing /
  both sharp and within / an end near a tie. AUC of the class's hidden ties against all hidden empty cells, model minus
  degree-only rule (visible tie counts), mean ± SE over groups (seed SD): sharp crossing (20 % of hidden ties in the
  semantic relations, 24–40 % in the affiliation relations) child×article −0.054 ± 0.001 (K 4) / −0.065 (K 6) approach 1,
  −0.052 / −0.064 approach 2 (model 0.88–0.90 vs rule 0.95; seed SD 0.003–0.004); parent×child −0.043 / −0.027;
  author×affiliation −0.207 / −0.158; article×affiliation −0.209 / −0.183. Sharp within: child×article +0.040 to +0.050,
  parent×child +0.076 to +0.094, affiliation +0.12 to +0.18. An end near a tie: −0.002 to +0.009 (semantic), +0.01 to
  +0.02 (author×affiliation), −0.05 to −0.06 (article×affiliation). Within the class (crossing ties vs crossing empty
  cells): child×article −0.004 to −0.012, parent×child +0.019 to +0.025, affiliation −0.02 to −0.08. Overall AUC model /
  rule: child×article 0.964 / 0.966 (K 4), 0.958 (K 6); parent×child 0.949–0.952 / 0.935; author×affiliation 0.84–0.85 /
  0.82; article×affiliation 0.74 / 0.80. Soft classes (co-membership < 0.2 / 0.2–0.5 / ≥ 0.5) give the same pattern.
* (b) K × K data and reconstruction shares of tie weight per community pair (soft main, hard beside); per fit, label-free:
  soft community pair reconstruction ratios (reconstruction share ÷ data share) off the diagonal 0.92–1.04 (child×article K 4; 0.87–1.10 at
  K 6), 0.95–1.15 parent×child, 0.89–1.11 article×journal, 0.81–1.56 affiliation relations; share of the data's
  between-community weight in pairs reconstructed below 0.8: 0.00 in every semantic relation and article×journal, ≤ 0.014
  affiliation, author×article 0.40 (K 4) / 0.24 (K 6), article×article 0.14 / 0.30. Hard: below-0.8 share ≤ 0.07 except
  author×article 0.33–0.52, article×article 0.33–0.55. Matched across fits (Hungarian on article membership columns) the
  mean pair matrices agree (matched cosine 0.76 at K 4, 0.66 at K 6 — the averaged matrices are blurred by imperfect matching;
  the label-free measurements do not depend on it).
Interpretation: the model ranks hidden crossing ties between sharply placed entities lower than the degree-only rule does
(a real, class-specific cost: AUC −0.03 to −0.07 semantic, −0.16 to −0.21 affiliation) and within-community ties higher by
more; net held-out ranking is unchanged (semantic) or mixed (affiliation). Across community pairs nothing is lost in the
semantic relations, article×journal and the affiliation relations (every pair reconstructed within about ±10–15 %): the deficit
is a relocation of crossing weight from sharply placed pairs to entities with mixed membership within the same community
pairs, not missing links between communities. Exceptions: author×article and article×article, where some community pairs
are under-reconstructed (< 0.8) and others over-reconstructed (up to 1.4–2.7).

### RL-484 — 2026-12-04 — Measurement (a) of RL-483 re-run with the decided existence measure (AP within tie-count classes) and the degree-only reference (tie weights)
Owner: "why did you use AUC instead of average percision as a measure?" RL-483 (a) used AUC against all hidden empty
cells and the degree-only rule (tie counts); the decided existence measure is AP within tie-count classes (2026-11-13) and
every held-out gain in the project is taken over the degree-only reference (tie weights, ranking s_i·s_j). Re-run:
`M1_HELDOUT_ONLY=1 python -m fit.stage2_crossing_ties` → `fit/results/stage2/crossing_ties_heldout_ap.{json,log}` (6 min).
Validation: overall AP, reference AP (tie weights and tie counts) and chance identical to `measures.heldout_two_part`
(6 digits, 6 relation-fits). Per membership class, the class's hidden ties ranked against all hidden empty cells of the
same tie-count class; AP model / reference (tie weights) / chance, mean over groups (SE over groups; seed SD), K 4,
approach 1 (approach 2 within 0.004):
* child×article: sharp crossing (20 % of hidden ties) 0.042 / 0.062 / 0.031, gain −0.021 ± 0.002 (seed SD 0.005); sharp
  within (18 %) 0.166 / 0.046 / 0.013, +0.120; an end near a tie (62 %) 0.178 / 0.153 / 0.118, +0.025; all 0.184 /
  0.147 / 0.111, +0.037. K 6: crossing −0.016 (approach 1) / −0.015 (approach 2), within +0.130 / +0.127.
* parent×child: crossing 0.043 / 0.072 / 0.024, −0.030 ± 0.005; within 0.135 / 0.041 / 0.007, +0.094; near a tie
  +0.003 ± 0.002; all 0.070 / 0.050 / 0.021. K 6 crossing −0.025 / −0.026.
* author×affiliation: crossing 0.0005 / 0.0011 / 0.0004; within 0.0036 / 0.0007; all 0.0034 / 0.0016 / 0.0013.
  article×affiliation (approach 2): crossing 0.0031 / 0.0050 / 0.0023; within 0.0107 / 0.0028; all 0.0129 / 0.0104 /
  0.0059 (the model is above the reference overall; RL-483's AUC deficit of this relation was a property of AUC).
* Crossing ties against crossing empty cells only (ranking among cells whose ends the model places sharply in different
  communities): child×article gain +0.033 ± 0.003 (model 0.132, chance 0.057); parent×child −0.002 ± 0.009; affiliation
  +0.0015 to +0.0034.
Interpretation: unchanged in direction from RL-483 — hidden ties between sharply placed entities in different communities get
lower scores from the model than from the degree-only reference, ties within communities much higher, overall above the
reference; among crossing cells the model still separates tied from empty ones in child×article. AUC and AP disagree on
the K 6 vs K 4 direction of the crossing deficit (AUC larger at K 6, AP smaller); no K trend is read from this.

### RL-485 — 2026-12-04 — Planted off-diagonal test at K 4: built, two test fits (owner: "please start building the planted off-diagonal test at K4"); not submitted
Code: `fit/planted_offdiag.py` (worlds, job list), `fit/run_fit.py` (job key `world`: a planted world replaces the data;
`world.start == "truth"` starts from the planted values), `fit/planted_offdiag_analysis.py` (measurements), `fit/slurm/
planted_offdiag.sh` + `planted_offdiag_analysis.sh`, job list `fit/slurm/jobs_planted_offdiag.jsonl` (280).
Changes from the design-doc proposal (2026-12-04), for the owner's decision: (1) worlds at the trial's full size (real
K-4 fits take 7–10 min), so ties per entity, density, missing rows and hold-out draws are the trial's; (2) a second truth
source "fitted" (memberships and diagonal cores of a real stage-2 approach-2 K-4 fit at r*, group = world seed − 1,
lowest seed; real children, so λ_child at r* = 0.3 acts as in production) beside "synthetic" (code-check memberships,
λ_child = 0); (3) link strength defined scale-free: expected block weight (k, l) = ρ × √(block (k, k) × block (l, l)),
pairs (0, 1) and (2, 3), both directions; (4) article×journal sampled as one journal per observed article (binary, as
J2), so its density arm cannot change it. Checks: exact sparse Poisson sampler (counts drawn per community block, rows and
columns from the factor columns) reproduces the expected counts within Monte Carlo noise (max deviation 1.7 % of the
largest cell over 4,000 draws; symmetric version 1.2 %); world tie counts match the trial's (child×article 175,580 vs
175,086; article×article 2,162 vs 2,214); world build 9–31 s.
Test fits (stage `planted_offdiag_test`, fitted truth, world seed 1, ρ 0.3 on child×article — planted share 0.230 of its
expected tie weight — density × 1; incline, one thread): production start converged in 1,620 epochs, 392 s; truth start
1,240 epochs, 306 s (≈ 30 CPU-hours for 280 fits). Plumbing measurement only (one world, not evidence): child×article
off-diagonal share of reconstructed weight 0.086 (production start; 0.046 on the planted pairs, 0.040 elsewhere) and 0.082
(truth start, all on the planted pairs); off-diagonal share 0.000 in the four relations without a link; matched cosines
to the planted communities 0.13–0.77 (production) and 0.75–0.82 (truth start).

### RL-486 — 2026-12-04 — Planted off-diagonal test: arms approved, link carriers extended to all five relations (no fits)
Owner: "Given the testing is cheap, I'd experimented with different options in terms of which relations can carry the
link"; "I approve other arms you proposed but you can extent them". Job list regenerated: link in one relation at a
time — parent×child, child×article, article×affiliation, article×article, article×journal — at ρ 0.1 / 0.3 / 0.6, plus
ρ = 0; density × 1 / × 4; production / truth start; world seeds 1–5: 320 fits per truth source, 640 for both (≈ 65
CPU-hours at the test fits' 5–6.5 min). World builds checked for every carrier and both truth sources (world seed 1):
planted share of the carrier's expected tie weight 0.086–0.091 / 0.220–0.231 / 0.361–0.375 at ρ 0.1 / 0.3 / 0.6; tie
counts within 0.3 % of the trial's. Truth-source comparison (world seed 1, weighted memberships of the planted truth,
entities with a visible tie): fitted — share with margin < 0.2: parents 0.06, children 0.24, articles 0.07,
organisations 0.14, journals 0.27; largest community 0.27–0.38 of a facet's membership mass, smallest 0.15–0.23;
within-community block shares unequal (article×article 0.13–0.40); synthetic — margin < 0.2: 0.06–0.09 in every facet,
communities 0.24–0.26, blocks 0.24–0.26. Truth source(s) await the owner.

### RL-487 — 2026-12-04 — Planted off-diagonal test: both truth sources (no fits)
Owner: "I think we can work with both syntetic and fitted ground truth and compare results if they are comparable".
Job list `fit/slurm/jobs_planted_offdiag.jsonl` unchanged (640 = 320 fitted + 320 synthetic). Correction to the
explanation given to the owner: the expected cell value of a world is s_r Σ_k Σ_l U^a_ik Z^r_kl U^b_jl [Correction 2026-12-08, RL-523: exact for parent × child, child × article and article × affiliation only. Article × article (unordered pairs): s_r (x_ij + x_ji) = 2 s_r x_ij with a symmetric core. Article × journal: no s_r; one journal per observed article, P(j | i) = x_ij ÷ Σ_j' x_ij'.] (full core; the
code — `plant_links`, `sample_counts` — always used the full core); planted links are cells (0,1), (1,0), (2,3), (3,2) of
the carrier relation's core. Fit cores are full K×K, free above the 1e-7 clamp, no off-diagonal penalty in these jobs;
start: off-diagonal 0.1 × √(d_k d_l) (production) or the planted values (truth start). Comparability caveat: fitted vs
synthetic differ also in λ_child (646.13 vs 0). Proposed bridging arm (fitted truth, λ_child = 0, production start,
density × 1, 80 fits) awaits the owner. Ready for submission by the owner: `bash fullscale_pipeline/m1/fit/slurm/planted_offdiag.sh`.

### RL-488 — 2026-12-04 — Planted off-diagonal test: bridging arm added (no fits)
Owner: "please add the bridging arm as well". `fit/planted_offdiag.py` `jobs(bridge=True)`: 80 jobs, fitted truth with
λ_child = 0 (terms {}, arm r 0), production start, density × 1, ρ 0 / 0.1 / 0.3 / 0.6 × five carriers, world seeds 1–5;
world spec carries "lambda_child": 0 (new job IDs; `make_world` ignores the key). Job list regenerated: 720 lines, the
first 640 byte-identical to the previous list (so job IDs of the other arms are unchanged). Checks: a bridge world
(parent×child, ρ 0.1, seed 1) has the same tie counts per relation as its fitted-truth counterpart; `build_terms` gives no
term for the bridge and the λ_child term for the fitted arm. Measurements label the arm "fitted_lambda0"
(`planted_offdiag_analysis.summarise`). Also: measurements job now creates its output folder before `tee` (would have failed
after the fits). Submission (owner): `bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/planted_offdiag.sh`,
720 fits in 90 tasks, ≈ 73 CPU-hours.

Bridge-only submission script `fit/slurm/planted_offdiag_bridge.sh [MAIN_ARRAY_JOB_ID]` (array tasks 80–89 = lines 641–720; measurements re-run after the bridge and, if given, the main array).

### RL-489 — 2026-12-04 — D1 re-check at K 4: jobs built (not submitted)
Owner: "yes, build the D1 re-check jobs at K 4". Stage-2 and K-4 job lists hold only J2 (checked, 2,900 lines), so J1 and
J4 at K 4 are new. `d1_extra.second_best` on `fit/results/stage1/d1_analysis.json`: J* = J2, second-best J* = J4 in both
approaches (stage-1 candidate K 5 / 8 / 13). r*(4) = 0.3 in both approaches (`stage2_analysis_K4.json`). New:
`d1_extra recheck-jobs-from` (copies the J2 jobs at (approach, K, r), replaces the journal arm from `plan.STAGE1_ARMS`,
stage `stage2_recheck`); `d1_extra recheck --r-star a:K=r` (fits filtered to r*); `d1_analysis.collect` reads stage
folders joined by "+". Job list `fit/slurm/jobs_d1_recheck_K4.jsonl`: 200 (J1, J4 × 2 approaches × 10 groups × 5 seeds),
200 distinct job IDs, keys differing from the J2 base jobs: arm and stage only. Reader check: 50 J2 fits per approach at r
0.3, 10 groups, none skipped. Scripts `fit/slurm/d1_recheck_K4.sh` (25 tasks × 8; analysis chained, afterany) and
`d1_recheck_K4_analysis.sh` → `fit/results/stage2/d1_recheck_K4.{json,log}`. Test fits (approach 1, group 0, seed 1, scratch): J1 converged in 1,427 epochs, 498 s, without article×journal; J4 converged in 1,389 epochs, 464 s, with it. ≈ 27 CPU-hours.

### RL-490 — 2026-12-04 — Stage 3: fit jobs built at K 4 and K 6 (not submitted)
Owner: "The re-check is submitted; please start building stage 3". `fit/stage3.py jobs`: each job is a copy of the
stage-2 J2 job at (approach, K, r*(K) = 0.3) — same λ_child (K 4: 702.80 / 646.13; K 6: 650.36 / 597.83), basis, start,
hold-out group, seed — with only the arm and stage changed (stage 1's convention: arms share r* per K, RL-375; the 0.65 arm
keeps W1's λ, RL-403 P6). Arms: J2_A1 (semantic split 0.7 / 0.3; weights checked: child×parent 0.35, child×article 0.15,
social 1/6 each), J2_N (approach 2 without article×article; weights 1/4 each, checked), J2_s065 and J1_s065 (semantic
share 0.65, mass weights, at J* and without journals), and at K 6 only J1 (W1 reference without journals; at K 4 the D1
re-check fits serve). 3a reuses the stage-2 fits. K 4: 350 fits, stage `stage3`; K 6: 450 fits, stage `stage3_K6` (own
folder so the two post-processing jobs never share one). Scripts `fit/slurm/stage3_K4.sh`, `stage3_K6.sh` (fits →
alignment + aggregation). Durations of the stage-2 J2 fits at r* 0.3 (median, s): K 4 574 / 462, K 6 898 / 685 (approach
1 / 2). The comparison analysis is not written: its specification goes to the owner first (the 2026-11-02 pre-registrations
predate AP within tie-count classes, δ = 10 % of the gain, the membership permutation test and the paired-seed rule).
Test fits (K 4, group 0, seed 1, scratch; one per new arm): J2_A1 (approach 1) 1,315 epochs, 470 s; J2_N (approach 2)
1,168 epochs, 356 s; J2_s065 (approach 1) 1,583 epochs, 533 s; J1_s065 (approach 1) 1,616 epochs, 540 s; all converged;
relation weights as intended. Cost ≈ 47 CPU-hours at K 4 (44 tasks), ≈ 90 at K 6 (57 tasks, fits ≈ 1.5× longer). K 6
condition (owner: only if it runs in parallel without extra wall time): reported to the owner, not decided.

### RL-491 — 2026-12-04 — Stage-3 analysis specification proposed (no fits); stage-3 fits submitted (owner)
Owner: "both are submitted; please prepare the analysis specification" (stage3_K4.sh and stage3_K6.sh submitted by the
owner). Specification: `plans/ticket107_layer2/stage3_analysis_spec.md` (proposal; open decisions O1–O9 with
recommendations). Read for it, no fits: stage-2 J2 fits at K 4, r 0.3, 50 per approach — share of communities with
presence ≥ 0.5 in both domains 1.000 in every fit; mean over communities of min(semantic, social presence) 0.909 (seed
SD 0.010, approach 1) / 0.825 (0.019, approach 2); lowest community per fit 0.805–0.887 / 0.555–0.741. Trial build
article×article: 1,107 pairs, 739 tied articles, 207 connected co-author groups (largest 159, 143 of size 2, 5 of size
≥ 10). Gate and vetoes at K 4 pass in both approaches (stage2_analysis_K4.json: K 4 a candidate, nothing removed).

### RL-492 — 2026-12-04 — Stage-3 specification revised; text check deferred (owner); 3a M1 difference seen before δ fixed
Owner: "I would so far defer text check because I am not convinced how accurate and robust is the abstract-based check";
owner asked for elaboration of O1–O9. Read on saved stage-2 K-4 fits (J2, r 0.3, 50 per approach, all converged):
semantic held-out existence S approach 1 0.1271, approach 2 0.1258; degree-only reference 0.0986 in both (identical per
group: shared hidden cells); gain 0.0286 (SE 0.0016) / 0.0273 (0.0017); seed SD of S within a group 0.0022 / 0.0027.
δ under O1 options (mean / approach 1 / smaller gain): 0.00279 / 0.00286 / 0.00273. Disclosure: approach 2 − approach 1
= −0.0013 ± 0.0004 was computed in the same script before δ is fixed; "equivalent" under all three options (one-sided
bounds −0.0020 / −0.0006 within ±δ). Spec revision 2: O4, O8, O9 revised (design doc). References checked for the
elaboration: Gelman & Stern 2006 (Am. Stat. 60:328–331), Schumi & Wittes 2011 (Trials 12:106), Berger 1982
(Technometrics 24:295–300).

### RL-493 — 2026-12-04 — Stage-3 analysis: O1, O3, O4, O6–O9 decided (owner); O2 open
Owner's words and the decisions: design doc 2026-12-04 and `plans/ticket107_layer2/stage3_analysis_spec.md` §8
(revision 3). O2 awaits the owner (proposal: non-inferiority for B2 and B4, equivalence reported beside).

### RL-494 — 2026-12-04 — Stage-3 analysis: O2 decided (owner); all open decisions settled
Owner: "O2 I approve, please write the analysis code". Non-inferiority decides A1 criteria B2 and B4 (one-sided test at
5 %, margin 10 % of A0's value); the equivalence verdict is reported beside each, with any gain beyond δ shown. Spec
§2 M4 formula corrected to the decided tie-weighted mean (O8; the formula had still shown the unweighted mean). All of
O1–O9 decided (O5: text check deferred). `fit/stage3_analysis.py` being written; nothing run.

### RL-495 — 2026-12-04 — Stage-3 analysis code written and tested (no real run)
Owner: "O2 I approve, please write the analysis code". `fit/stage3_analysis.py` (3a–3d at one K; outputs
`fit/results/stage3/stage3_analysis_K{K}.{json,md,log}`), `fit/tests/test_stage3_analysis.py` (12 known-answer tests on
toy inputs, all pass; `fit.tests.test_d1_extra` still passes after `d1_extra.idea_from_P` was split out of `idea_one`,
same computation), `fit/slurm/stage3_analysis.sh K` (16 cores, ≈ 10 min estimated). Guard: the run stops with the list of
missing fits unless every arm has 10 groups × 5 seeds (checked at K 4: J2 found, all stage-3 arms and the J1 re-check
arm missing, as expected). Plumbing stand-in in the scratchpad (3 hold-out groups; stage-2 K-4 J2 fits at r 0.45 / 0.6 /
0.0 / 1.0 relabelled as A1 / 0.65 / J1_s065 / J1, and r 0.6 as N in a second pass; numbers meaningless, not read, not
kept): all paths run (108 s and 20 s on 12 workers); checks: semantic reference identical across approaches (max
difference 0.0), tie-count bands identical in both approaches for every facet, 207 co-author groups / 739 tied articles.
Implementation choices and the spec inconsistency on journal matching in 3a M2: design doc 2026-12-04 (owner to
confirm (4)).

### RL-496 — 2026-12-04 — 3a M2 matching without journals decided (owner); job status
Owner: "I approve your reccomended approach for journals" → spec §2 M2 and §7 updated (journal facet excluded from the
matching, as C6; with-journal Track A reported). Status at 22:31 (read from RDS; squeue/sacct not available on this
node): planted off-diagonal test 400 of 720 fits finished (320 fitted truth, 80 synthetic truth; bridge arm not yet),
no error files, 52 of 90 array tasks started; measurements not yet written. stage2_recheck, stage3, stage3_K6: no fit folder
yet (not started).

### RL-497 — 2026-12-04 — Stage 4 multi-seed design approved (owner); matching consistency and modes among the stage-2 fits (saved fits only)
Owner: "I approve having the multi-seeds design for stage 4. However, I think that we should be able to justify the n
of seeds we use." Number of seeds open (proposal to the owner). Owner also: "I agree that measuring and comparing
membership distribution is better than measuring and comparing ranks"; the two-way measurement and the 20-seed planted
add-on to be discussed later. **Cheap measurement** for the owner's questions on matching and modes (saved fits only):
`fit/seed_modes_check.py` → `fit/results/stage2/seed_modes_check.{json,log}` (≈ 12 s per cell, 10 workers). Stage-2
cells, 50 fits each (10 hold-out groups × 5 seeds pooled); matching as C6 (Hungarian, cosine of weighted-membership
columns stacked over all facets, fitted numbering); articles with ≥ 1 visible tie in both fits. Purity of a matched
pair = min(share of community k's article membership mass landing in its partner, share of the partner's mass coming
from k); "forced" = purity < 0.5; cycle consistency = share of communities whose match i→j→l equals the direct i→l.
Approach 1 K 4 / 5 / 6; approach 2 K 4 / 5 / 6 / 9:
* agreement (chance-adjusted Track A), same hold-out group: 0.671 / 0.593 / 0.573; 0.681 / 0.599 / 0.546 / 0.460;
  different group: 0.611 / 0.533 / 0.502; 0.618 / 0.530 / 0.475 / 0.392;
* purity median 0.67 / 0.59 / 0.55; 0.66 / 0.58 / 0.53 / 0.39 (chance 1/K); forced share, same group 0.000 / 0.110 /
  0.090; 0.000 / 0.086 / 0.163 / 0.617; different group 0.001 / 0.249 / 0.271; 0.006 / 0.291 / 0.388 / 0.744;
* cycle consistency 1.000 / 0.967 / 0.983; 1.000 / 0.984 / 0.968 / 0.925 (triples fully consistent: K 4 all; K 9 0.77).
**Modes (descriptive):** K 4 none — the top split of average-linkage clustering separates whole hold-out groups
(approach 1: groups 7, 8 and 2 fits of group 5; approach 2: group 8 and 1 fit), agreement within / between the two
clusters 0.62 / 0.60; K 5 / 6: 1–3 outlier fits per cell (mean agreement with the others 0.30–0.38), forming two small
modes (approach 1 K 5: 2 fits from groups 7 and 8, mutual agreement 0.53; approach 2 K 6: 3 fits, 0.44–0.53); K 9: 3
low fits that do not agree with each other (0.29–0.39), not a mode. Training loss of the outlier fits within 0.0–0.44 %
of their group's best; 3 of the 10 are their group's lowest-loss seed (approach 2 K 6 group 1; K 9 groups 6 and 8).
Number of seeds, numbers given to the owner: a mode of frequency f is seen at least twice with probability 0.95 at S =
22 / 46 / 93 for f = 0.20 / 0.10 / 0.05 (at least once: 14 / 29 / 59); SE of a per-entity share at 0.5: 0.158 / 0.071 /
0.050 at S = 10 / 50 / 100; 0 modes among 50 fits → frequency below 6 % (95 % upper bound, rule of three, Hanley &
Lippman-Hand 1983). Provisional plots (agreement matrices; pairwise-agreement distributions) in the scratchpad, not
committed.

### RL-498 — 2026-12-05 — Matching consistency per facet; justification of 50 stage-4 seeds per approach (saved fits only)
Owner: "shouldn't it be applied to all entities within communities?" (RL-497 scored articles only, as C6) and "If you
can provide proper justification for 50 fits per approach for stage 4, then I approve it". `fit/seed_modes_facets.py`
→ `fit/results/stage2/seed_modes_facets.{json,log}` (≈ 30 s per cell). Per facet, entities with ≥ 1 visible tie in
both fits; joint matching (C6, all facets stacked) and each facet matched on its own; 100 same-group pairs and 200
random different-group pairs per cell. **K 4** (approach 1 / approach 2), same hold-out group: agreement article 0.67 /
0.68, child 0.77 / 0.76, parent 0.76 / 0.76, author 0.55 / —, organisation 0.55 / 0.62, journal 0.60 / 0.60; purity
median 0.60–0.77; forced share 0 in every facet except journals 0.022 / 0.003; joint matching = own matching for 100 %
of communities. Different hold-out groups: forced share journals 0.116 / 0.080, author / child / organisation ≈ 0.02,
article / parent 0–0.006. **K 5–9**, same group: forced share rises, most in child (K 5 0.27–0.30, K 6 0.42–0.43, K 9
0.90) and journals (K 6 0.45–0.54, K 9 0.85); joint = own matching for 95–100 %. **Spread within a group** (5 seeds, per
entity the largest SD over communities), median at K 4: approach 1 article 0.155, author 0.291, child 0.051, journal
0.223, organisation 0.360, parent 0.036; approach 2 article 0.127, child 0.053, journal 0.221, organisation 0.220,
parent 0.039; 90th percentile 0.45–0.55 everywhere; share of seeds with the same main community as seed 1: 0.74–0.87.
Seeds needed for SE ≤ 0.05 at the median entity: K 4 ≤ 52 (approach 1 organisations), K 6 ≤ 75. Justification of S 50
per approach at K 4: design doc 2026-12-05. Two-component measurement summarised for an independent check:
`plans/ticket107_layer2/two_component_reading_triangulation.md` (proposal, not adopted).

### RL-499 — 2026-12-05 — Stage 4: 75–100 seeds per approach at K 4 decided (owner); staged plan updated (no fits)
Owner: "I think for stage 4 we could afford to run 75-100 fits per each of K4 approaches. Its better to have more fits
than to have underreported modes" (replaces the conditional S = 50 of RL-498). Proposed within the range: 100 per
approach (5 % mode seen at least twice: 0.963 at 100, 0.894 at 75; median-entity SE of the average membership, largest
facet: 0.036 at 100, 0.042 at 75). `plans/ticket107_layer2/test_architecture.{py,txt}`: stage 4 = 200 fits
(STAGE4_SEEDS = 100), K-6 reserve 200 conditional; always-run total 12,077 → 12,257. Status 00:25: planted off-diagonal
test 632 of 720 fits finished (one error file holds only a ConstantInputWarning from a Spearman correlation); stage-3
and D1 re-check fits not started yet. Owner reports the triangulation summary is in `plans/ticket107_layer2/` (no
reply from the other model saved yet).

### RL-500 — 2026-12-05 — Triangulation of the two-component measurement received (owner's file); assessment (no decision)
Owner added `plans/ticket107_layer2/Triangulation on the two-component model of entropy(instability)` (another model's
review of `two_component_reading_triangulation.md`; merged from GitHub, commit 22991d1). Its verdict: identity correct;
retain the measurement with revisions. Assessment given to the owner (proposed revisions, NOT decided; the measurement itself is
not yet official): (1) agree — call the terms "within-fit mixedness" and "restart disagreement", never aleatoric /
epistemic; (2) agree in principle on facet numbering freedom (GLOSSARY E2): for per-entity measurements, match each facet on
its own (needs no cross-facet assumption); for statements linking communities across facets, align within each fit
first (fit/align.py, RL-260); the joint-vs-own check (RL-498: 100 % at K 4, 95–100 % at K 5–9) is kept as a standing
check; (3) agree — "contested" is a descriptive label, not evidence of lying between communities; planted world to
include the reviewer's five entity types; (4) correction to the review: restarts do not share anchor subsets (each seed
draws its own 80 %, 2026-11-12); the stage-2 groups differ by hidden cells; in stage 4 (one data set) restarts are
exchangeable; JSD stabilisation curve over growing subsets of the 100 seeds to be reported; (5) agree — examples in
divergence in bits (sharp switch 0.53 bits, not distance 0.61); (6) agree — unweighted row-normalised memberships
reported beside the weighted ones; (7) agree — "degree-stratified permutation reference" instead of "chance", strata by
relation-specific tie counts; (8) agree — mode detection to be pre-specified for stage 4; (9) new reference verified:
Belford, Mac Namee & Greene (2018), Expert Systems with Applications 91:159–169 (NMF topic-model instability across
initialisations).

### RL-501 — 2026-12-05 — Stage 4: 100 seeds per approach at K 4 decided (owner); terms of the two-component measurement; GLOSSARY E12 (no fits)
Owner: "I approve 100 seeds" → stage 4 = 2 approaches × 100 seeds at K 4 (staged plan `test_architecture.{py,txt}`; K-6
reserve 200 conditional). Owner on terms: "restart disagreement is nice, instead of within-fit mixdness I'd use within-fit
membership mixdness" → the two parts are "within-fit membership mixedness" and "restart disagreement" (the measurement is
still a proposal). Owner asked the difference between Jensen–Shannon distance and divergence → GLOSSARY E12
(distance = square root of divergence; metric (Endres & Schindelin 2003, IEEE Trans. Inf. Theory 49:1858); units bits
vs nats; worked examples; which to use where).

### RL-502 — 2026-12-05 — Two-component measurement documented (method note, revision 2; no fits)
Owner: "Could you please document the 2-component reading of the instability on git?" →
`plans/ticket107_layer2/two_component_reading.md`: decided vs open elements; weighted (and unweighted, sensitivity)
memberships; per-facet matching for entity measurements, within-fit alignment for cross-facet statements, joint-vs-own as a
standing check; the split H(mean) = within-fit membership mixedness + restart disagreement (divergence in bits); worked
examples; defensible measurements and measurements to avoid; descriptive labels with three explanations for "contested";
per-entity measurements; community-level checks first (directional overlap, forced matches, cycle consistency, modes; mode
procedure to be fixed before stage-4 fits are read; Calatayud et al. 2019 stopping score); degree-stratified permutation
reference; estimation targets and stabilisation curve; planted validation with five entity types (to be discussed);
stage-2 evidence; literature vs adaptation; open items. Revision 1 (`two_component_reading_triangulation.md`) marked
superseded, kept as reviewed. Status: proposal, not adopted.

### RL-503 — 2026-12-05 — Planted off-diagonal test at K 4: results (720 fits, measurements only)
Owner: "please report on the planted off-diagonal test". Fits: 720 / 720 converged (main arms 640, bridging arm 80;
job arrays 25875088, 25875637); readings `fit/results/planted_offdiag/readings.json` (jobs 25875089 and 25875638, each
over all 720 fits; 144 cells). Derived tables computed from the measurements (scratch scripts, not committed). Recovery
ratio = fitted off-diagonal share of the carrier relation's reconstructed tie weight ÷ planted share (planted ≈ 0.09 /
0.23 / 0.37 at ρ 0.1 / 0.3 / 0.6); mean ± SE over 5 world seeds.
* **Leaf relations: never recovered.** parent×child, article×affiliation, article×journal: recovery 0.000 at every ρ, truth
  source, density and start (synthetic truth started at the truth keeps 0.00–0.45 in a way not monotone in ρ, e.g.
  article×journal 1.25 / 0.54 / 0.14). Each has a facet that occurs in no other approach-2 relation (parents,
  organisations, journals), so U_a Z U_bᵀ = U_a (U_b Zᵀ)ᵀ: any non-negative core can be moved into the leaf facet's
  factor matrix without changing any reconstructed value or the loss. The link reappears as mixed memberships of the leaf
  entities: mean largest weighted membership of leaf entities at the ends of planted crossing ties, fit − planted, falls
  vs ρ 0 by 0.06–0.10 (parents), 0.10–0.17 (organisations), 0.08–0.17 (journals; synthetic up to 0.21) at ρ 0.1–0.6;
  the other side changes by ≤ 0.03, except children in parent×child (0.03–0.07). Soft closure ratio moves by −0.003 to −0.044 only (does not flag them).
* **article×article** (production start, trial density): ρ 0.1 0.00 in all arms; ρ 0.3 fitted 0.15 ± 0.09, bridging
  (fitted truth, λ_child 0) 0.32 ± 0.16, synthetic 0.84 ± 0.07; ρ 0.6 0.93 ± 0.02 / 0.78 ± 0.09 / 0.93 ± 0.03. Truth start
  ρ 0.3 fitted 0.55 ± 0.11; density × 4 production: fitted 0.48 ± 0.13 / 0.89 ± 0.06 / 0.95 ± 0.03. Bridging contrasts at ρ
  0.3: fitted − λ0 −0.17 ± 0.20 (paired; no λ effect shown), λ0 − synthetic −0.52 ± 0.18 (truth structure). When not
  recovered, the link goes into mixed memberships (pair-end articles' largest membership −0.06 to −0.08 vs ρ 0) and the
  soft closure ratio falls: fitted 1.048 at ρ 0 → 0.862 ± 0.010 / 0.767 ± 0.033 at ρ 0.1 / 0.3 (0.991 at ρ 0.6, recovered).
* **child×article** (production, trial density): fitted 0.00 / 0.39 ± 0.02 / 0.42 ± 0.03; bridging and synthetic 0.00 at
  every ρ, with the planted communities lost (min matched cosine 0.44 / 0.31 bridging, 0.17 / 0.24 synthetic at ρ 0.3 /
  0.6, vs 0.69 / 0.76 at ρ 0). fitted − λ0 +0.39 ± 0.02 / +0.42 ± 0.03 (paired): the child similarity term is what keeps
  part of the link in the core. Truth start: fitted 0.05 / 0.41 / 0.79; synthetic 0.04–0.09 with communities kept (min
  cosine 0.855) and training loss 25–34 lower than the production start (fitted ρ 0.6: 13 lower beyond the ρ-0 offset of
  2; final loss ≈ 1,600). Density × 4: synthetic production 0.00 / 0.92 ± 0.00 / 0.82 ± 0.11; truth start 0.06 / 0.93 /
  0.99. Soft closure ratio −0.02 to −0.03 vs ρ 0 when not recovered.
* **False detection (ρ 0):** off-diagonal share 0.000 in every relation and arm, except (i) synthetic truth start, leaf
  relations ≤ 0.04 (start residue) and (ii) fitted truth, density × 4, production start, world 1: child×article 0.34 with a
  planted community lost (matched cosine 0.33, loss 2,475, 34–48 (1.4–2.0 %) above the other worlds' 2,427–2,441). The same worlds (1, 3) end
  in this solution at ρ 0.1–0.6 (cosine 0.27–0.36, off-diagonal partly outside the planted pairs, 0.06–0.35), giving the
  dense fitted arm's over-recovery (1.89 ± 0.89 at ρ 0.1); worlds 2, 4, 5 recover 0.43 / 0.93 / 0.98.
* Held-out AP of the carrier, truth start − production start: |difference| < 0.005 wherever available.
* **Comparison with the real K-4 fits** (RL-481, approach 2, soft closure ratio, mean ± SE over groups): article×article
  1.060 ± 0.007 (seed SD 0.034) vs 1.048 in the no-link fitted-truth world and 0.77–0.86 with an unrecovered link;
  child×article 0.995 ± 0.000 vs 0.986 no-link and 0.952–0.954 with an unrecovered link. Leaf relations: no diagnostic.
Interpretation under the proposed rule (design doc 2026-12-04; not decided): article×article — links of planted share ≈ 0.36
are recovered (≥ half), so the real diagonal core argues against them; smaller links are not recovered but would lower
the soft closure ratio, which the real fits do not show. child×article — no ρ recovered at half without the child term;
with it 0.39–0.42; links would distort communities rather than appear as core cells; real closure at the no-link level.
Leaf relations — the core cannot show a link (identity); the diagonal core says nothing about links there; any link is
expressed as leaf-entity mixedness.

### RL-504 — 2026-12-05 — Community link vs mixed membership: seesaw measurement and single-relation measurements (agenda point 1; measurements only, no fits)
Owner: "I agree with the proposed agenda" (design doc 2026-12-05, agenda DECIDED); terminology rule: "if you use word
link, the reader should understand which link do you mean at that moment: between communities in core tensor Z, between
entities, the link in data or the link we reconstruct". Terms (GLOSSARY "Ties, community links and mixed memberships",
terms 1–12): **community link** = an off-diagonal cell Z^(r)_kl (k ≠ l) of relation r's core matrix; **tie** = a non-zero
cell of a data matrix X_r (never called a link); **reconstructed tie weight** = x̂_ij; **membership-weighted sum for community pair (k, l)**
(formerly "between-community tie weight"; renamed RL-541) = the share of the cell values of relational matrix X_r
(observed, D̃_r[k, l]) or X̂_r (reconstructed, R̃_r[k, l]), each cell weighted by the product of its two ends' fitted
weighted memberships on k and l; **community pair reconstruction ratio** β_r{k, l} = (R̃[k,l] + R̃[l,k]) ÷ (D̃[k,l] +
D̃[l,k]); **seesaw score** s = min(1 − β_r, β_r′ − 1) for relations r, r′ sharing a facet (positive = pair under-reconstructed
in X_r and over-reconstructed in X_r′); **single-relation facet** = parents, organisations, journals (one relation each).
Code `fit/community_link_readings.py` (new). Inputs: 100 saved stage-2 K-4 fits (approach 1 and 2; 10 hold-out groups ×
5 seeds; aligned numbering) → `fit/results/stage2/community_link_readings.json`; 160 planted fits of RL-503 (fitted and
synthetic truth; production start; trial density; 5 world seeds; ρ 0, 0.1, 0.3, 0.6; carriers parent×child,
child×article, article×affiliation, article×article, article×journal; fitted communities matched to planted ones by
Hungarian matching on the cosine of weighted-membership columns, per facet) → `fit/results/planted_offdiag/
community_link_readings.json`. Not read: bridging arm, truth start, density × 4. Summaries: group (or world) means; mean
± SE over 10 groups (5 worlds); seed SD = mean within-group SD over seeds (noise yardstick). Derived rates and per-pair
tables from scratch scripts (not committed).
* **Checks.** Closure in the new code = `fit/stage2_closure` soft closure ratio to 1e-15. Single-relation simulation
  (scratch): homogeneous world φ ratio 1.01, link-compatible share 1.00; entity-level world φ ratio 3.5–5, compatible
  0.24–0.36. **Correction during the run:** `make_world` clips the truth core Zt at 1e-7 after rescaling to the data's
  scale; the synthetic parent×child diagonal is 7.4e-7 there, so the clipped zero cells read as a community link of 0.29
  in the first "true L" readout. The true community-link share now comes from `truth_blocks` (unclipped). Sampled
  worlds are not affected (they use the unclipped core); RL-503's use of the clipped Zt (truth memberships for matching)
  moves truth weighted memberships by ≤ 0.002 (mean total variation ≤ 0.0005) — RL-503 stands.
* **Seesaw, planted calibration.** No-link worlds, all (fit, pair, relation pair) scores pooled: 95th / 99th percentile
  0.037 / 0.055 (fitted truth, n 420), 0.030 / 0.067 (synthetic). Share of planted-pair scores above the pooled 95th
  percentile (10 per cell = 5 worlds × 2 planted pairs) vs other-pair scores (20 per cell), ρ 0.1 / 0.3 / 0.6:
  child×article carrier, fitted truth, toward parent×child 1.00 / 0.90 / 0.20 (other pairs 0.00 / 0.05 / 0.30), toward
  article×article 0.80 / 0.90 / 0.40 (other 0.15 / 0.10 / 0.35), toward article×affiliation 0.50 / 0.80 / 0.30; mean
  planted-pair score 0.087 / 0.088 / 0.019 toward parent×child (at ρ 0.6 part of the community link stays in the core,
  RL-503). Synthetic truth: 0.80 / 0.30 / 0.00 toward parent×child (communities lost at ρ ≥ 0.3, RL-503).
  article×article carrier, fitted truth, toward article×affiliation 0.80 / 1.00 / 0.00 (other 0.15 / 0.20 / 0.10; mean
  planted-pair score 0.051 / 0.079 / 0.022; ρ 0.6 recovered in the core); synthetic 0.60 / 0.40 / 0.20 (other 0.35 /
  0.20 / 0.25). parent×child carrier toward child×article: fitted 0.00 / 0.20 / 0.80, synthetic 0.90 / 0.90 / 0.70 (other
  ≤ 0.05) — children absorb part of a parent×child community link (RL-503: their largest membership falls by 0.03–0.07).
  article×affiliation and article×journal carriers: 0.00–0.20 (other 0.00–0.15): absorbed into organisations / journals,
  which take part in no other relation. No-link fitted worlds, article×article → article×affiliation alone (n 30): 95th
  percentile 0.051, max 0.074. β in no-link fitted worlds: article×article pairs range 0.84 (mean per-fit minimum; worlds
  0.79–0.90) to 1.34 (1.13–1.50); other relations within 0.93–1.10.
* **Seesaw, real fits.** Soft closure ratio (approach 2): parent×child 1.049, child×article 0.995, article×affiliation
  1.046, article×article 1.060 ± 0.007 (seed SD 0.034), article×journal 0.997. β ranges (mean per-fit min / max):
  article×article 0.80 ± 0.01 / 1.41 ± 0.02 (seed SD 0.07 / 0.12); the others 0.95–1.15. Pooled 95th percentile of the
  no-link fitted worlds (0.037) exceeded by: child×article → any relation 0 of 300 (fit, pair) scores in both approaches
  (largest 0.027 approach 2, 0.035 approach 1; mean at pair {0, 1} 0.019–0.023, seed SD 0.004–0.005). Approach 2
  article×article → article×affiliation: 18 % of (fit, pair) scores, concentrated on pair {1, 2}: score 0.060 ± 0.007
  (seed SD 0.038), 78 % of fits and 9 of 10 group means above 0.037; β article×article 0.835, β article×affiliation 1.076;
  under-reconstructed share of article×article tie weight (1 − β) × data pair share = 0.016. The no-link worlds built from the
  real fits (same aligned numbering) under-reconstruct the same pair {1, 2} in 4 of 5 worlds (β 0.79–0.90; score −0.020 to
  +0.045; deficit up to 0.015); a planted ρ-0.1 community link leaves a deficit of 0.027–0.054 per planted pair; and real
  article×affiliation over-reconstructs pairs {0,1}, {0,2}, {0,3}, {1,2} alike (β 1.08–1.15; no-link worlds 1.01–1.07).
  Approach 1: author×article → author×affiliation 7 % of scores above (pair {0, 2}: 0.015 ± 0.008, seed SD 0.039, 2 of
  10 groups); other relation pairs ≤ 3 %.
* **Single-relation facets, planted calibration** (tie-weighted over communities; mean ± SE over 5 worlds; n_min 2 / 10).
  λ_max upper bound: excludes the true planted community link in 0–2 of 20 (fit, community) cases at ρ 0.1–0.3; at ρ 0.6
  in 5–6 of 20 at n_min 2 for fitted parent×child and article×affiliation (gap ≤ 0.09), 1 of 20 article×journal,
  synthetic parent×child 15 / 13 / 5 of 20 at n_min 2 / 5 / 10 (gap ≤ 0.17), synthetic article×affiliation 6 of 20 at
  n_min 2. No-link worlds (true link 0): link-compatible share 0.69–0.99 fitted, 0.79–1.00 synthetic — the bound rarely
  rules a community link out. φ ratio, fitted truth, no link → ρ 0.1 / 0.3 / 0.6 at n_min 2: parents 1.05 → 1.03 / 0.98 /
  0.92; organisations 1.50 → 1.39 / 1.23 / 1.14; journals 2.54 → 2.27 / 1.96 / 1.55 (n_min 10: 4.26 → 3.77 / 2.97 /
  1.68). Synthetic no link: parents 1.25, organisations 1.04, journals 1.32; with links 0.83–1.18. The φ ratio falls as
  the community link grows, but its level is set by the world's entity-level heterogeneity, so it does not translate
  into a link share.
* **Single-relation facets, real fits** (mean over groups; SE ≤ 0.06 for the φ ratio, seed SD 0.01–0.35; n_min 2 / 5 /
  10). Approach 2: parents μ 0.35 / 0.38 / 0.42, φ ratio 1.17 / 1.21 / 1.47, link-compatible 0.92 / 0.92 / 0.92;
  organisations μ 0.38 / 0.46 / 0.50, φ ratio 1.26 / 1.36 / 1.64, compatible 0.88 / 0.99 / 0.98; journals μ 0.48 / 0.51 /
  0.53, φ ratio 1.77 / 1.88 / 1.99, compatible 0.81 / 1.00 / 0.99. Approach 1: parents as approach 2; journals compatible
  0.85 / 1.00 / 1.00, φ ratio 1.63–1.77; organisations (author×affiliation) μ 0.20 / 0.22 / 0.27, λ_max 0.10 / 0.11 /
  0.13, compatible 0.52 / 0.49 / 0.48 (SE ≤ 0.007), φ ratio 2.08 / 2.79 / 3.85 — below every planted world's compatible
  share (planted worlds are approach 2; no approach-1 calibration). Real vs fitted-truth no-link worlds at n_min 2:
  journals 1.77 vs 2.54, organisations 1.26 vs 1.50 (lower, in the range of the ρ 0.3–0.6 worlds), parents 1.17 vs 1.05.
Interpretation (descriptive; no decision): the seesaw measurement finds a planted child×article community link absorbed into
mixed memberships and, less cleanly, an article×article one; the real fits show no child×article seesaw, and the
article×article → article×affiliation signal at pair {1, 2} is matched by no-link worlds built from the same fits. For
single-relation facets the data cannot tell a community link from mixed memberships except through pure entities;
λ_max is informative only when far below μ (approach-1 organisations: at least about half of their cross-community tie
cells entity-level, provisional — approach-1 planted check and the bound's failure at strong community links). The φ
ratio is a relative measurement only.

### RL-505 — 2026-12-05 — Seesaw mechanism explained (GLOSSARY E14) and precision of the no-link yardstick (no fits)
Owner: "please explain this claim in a bit more details … Also please explain what does the yardstick substantively
means and how did we get it". GLOSSARY E14 added: why a community link (off-diagonal core cell) absorbed into the
memberships of a facet shared by two relations leaves the community pair under-reconstructed in one relation and over-reconstructed in
the other, with a toy (scratch script; hand-set memberships, least-squares diagonal cores, squared error, equal relation
weights): community link A → B in r carried by A-children's membership m in B; r alone wants m = 0.20, r′ wants 0; joint
minimum m = 0.168 with β_r 0.93, β_r′ 1.69, seesaw score 0.07, loss 0.65 vs 0 for the core-link solution. Yardstick
precision (planted no-link worlds, 84 scores per fit, 5 fits per truth): 95th percentile 0.037, bootstrap over worlds
(2,000 resamples of the 5 worlds) 90 % range 0.035–0.039 (fitted truth); 0.030, 0.025–0.031 (synthetic). Share of
no-link scores above 0: 0.30 / 0.23 (median −0.019 / −0.023), so a positive score alone is not a signal.

### RL-506 — 2026-12-05 — Correction to the E14 toy: absorption can sit at either end of a relation (no fits)
Owner: "under the membership scenario of your eplanation the model gives children from community A membership in
community B. But why doesn;t it also give articles in community B membership in community A?" The RL-505 toy held
articles pure by hand; in it articles take part only in child×article, so absorbing the community link A → B into
B-articles' memberships is exact and free (m_a 0.25, summed loss 0, no seesaw). Toy v2 (scratch; articles also in an
article×journal relation without a community link): the summed-loss minimum splits the absorption, A-children 0.110 in B,
B-articles 0.085 in A, loss 0.43 (children only 0.65, articles only 0.97); β child×article 0.96, parent×child 1.79,
article×journal 1.84 (seesaw 0.04 toward each). Consistent with the planted test (RL-504): a child×article community link
gives seesaw scores toward parent×child (children's end) and toward article×article and article×affiliation (articles'
end). GLOSSARY E14 mechanism and worked example corrected. The seesaw measurement itself is unchanged (it is computed for every
relation sharing either end).

### RL-507 — 2026-12-05 — E14 rewritten in precise terms; terminology terms 13–14; how the solver combines relations (no fits)
Owner: (1) "Lets take child*article relation. Does it mean for example that the values in the artilcle factor matrix
based on which the solver acts will also be affected by the seesaw by article*journal, article*author or article*article
relations?" (2) "membership row in a factor matrix is rather an entity than a community attribute … You should establish
new terminology for entities whcih participate in a relation or use several sentenses. Otherwise yoru explanations are
misleading and impercise." GLOSSARY terminology terms 13 (loading = cell U^(f)_ik, the solver's variable, no row-sum
constraint) and 14 (membership shares p_i, sum 1; main community; k-entity of facet f, read from the truth or the fit)
added; E14 rewritten with k, l, k-children / l-articles, the two-route formula for general K, the solver's update and
the toy's loadings renamed η_child, η_article (the earlier "m" clashed with the notation table). Code facts checked:
training loss = Σ_r w_r loss_r + λ_child × child word-similarity term (`fit/loss.py`, `fit/solver.py`); one Adam step per
epoch on every factor and core matrix with the gradient of the whole loss, then clamping at 1e-7; the gradient with
respect to the article factor matrix is the w_r-weighted sum over all relations articles take part in; the column
weights inside the child word-similarity term are computed without gradient (`fit/terms.column_weights`), so that term's
gradient reaches only the children's factor matrix.

### RL-508 — 2026-12-06 — Membership shares: sum constraint only, no cross-entity term; E14 "routes" renamed (no fits)
Owner: "If community membership of entity i for a community k rises, what decreases is the sum of the rest …, but not
necessarily each of them"; "can it happen that the changes also simultaneously happen for other entities from facet f?";
"what does this component and its individual variables stand for?"; "why child route involves article-related factor
matrices and core tensor while article route involves child matrices and core tensor?". Owner's correction accepted:
only the sum of the other K − 1 shares is constrained. Checked numerically (scratch; random K-4 factor and core
matrices; `fit/terms.weighted_membership`): p_ic = U_ic v_c ÷ Σ_d U_id v_d with v_c = (Σ_{r∋f} ‖U^(g_r) Z^(r)[c,:]ᵀ‖²)^½
to 1.7e-16; raising one child's loading on one community changed no other child's shares (1.1e-16) and lowered each of
that child's other shares in the same proportion. GLOSSARY term 14 extended (formula, the two consequences); E14: the
general K × K form of x̂_ij with every variable defined, the labels "article route" / "child route" replaced by
"absorption in the article / children's factor matrix" (they name the factor matrix that must change, not the matrices
in the term), and a paragraph on why many entities of a facet change together in a fit (solver steps all cells; shared
core cells; shared column factors v_c; the child word-similarity term R ÷ S couples children with a non-zero similarity
in W).

### RL-509 — 2026-12-06 — Triangulation brief written: absorption of community links at either end, seesaw diagnostic (no fits)
Owner: "Have we triangulated this multirout interpretation? If no, could you please write on git a summary of your idea
for triangulation?" Not triangulated before. Brief for an independent reviewer (no project access), same format as
`two_component_reading_triangulation.md`: `plans/ticket107_layer2/community_link_absorption_triangulation.md` — setting,
question, interpretation (two ways to reconstruct crossing ties with a diagonal core, side-effects in each facet's other
relations, balance of the gradient, seesaw, free absorption in single-relation facets), toy (RL-505/506), diagnostic
and yardstick, literature vs adaptation (Singh & Gordon 2008, KDD 650–658, web-checked 2026-12-06; Mao, Sarkar &
Chakrabarti 2021; Huang & Fu 2019; Airoldi et al. 2008; Ball, Karrer & Newman 2011; Yang & Leskovec 2013), planted and
real results (RL-504), seven caveats, seven questions for the reviewer. No person, organisation or journal data in it.

### RL-510 — 2026-12-06 — External review of the absorption / seesaw brief received and assessed; per-relation total check (no fits)
Owner: "The review is located at triangulation on community link absorption on git. what do you think on it?" Review
file (owner's commit ebf1dad, repository root): `triangulation on community link absorption`, on the RL-509 brief.
Review's points: (1) moving a core into a factor matrix is free only for an isolated relation / single-relation facet;
(2) the stated gradient omits the λ_child term for child loadings; stationarity balances the sum over relations, so the
split (i) and "each loading stops short" (ii) are hypotheses; KL row/column-sum preservation (caveat 1) holds for
two-factor NMF, not per relation here; (3) the seesaw is possible, not necessary; (4) β is a ratio of shares,
β = β_abs × T_X ÷ T_X̂; use pair-attributed absolute amounts, a rule for small denominators, the same cells on both sides;
(5) membership-weighted attribution is not an exact decomposition and is endogenous; sensitivity with row-normalised U;
(6) diagonal cores need an optimisation diagnosis (off-diagonal core gradients, non-diagonal starts, diagonal-constrained
comparison, stability); (7) yardstick: 5 worlds, pooled relation pairs, per-score not family-wise, null from the model's
own form; (8) planted rates from 10 / 20 scores are imprecise; split core recovery from seesaw; (9) state the alignment
procedure and match strength; (10) literature: Ho & Van Dooren 2008 (Linear Algebra Appl. 429:1020–1025), Gillis &
Rajkó 2023 (SIAM J. Matrix Anal. Appl. 44(1):27–52), Acar et al. 2014 (BMC Bioinformatics 15:239) — all three
web-checked 2026-12-06; no precedent found for the seesaw score.
Assessment (mine, not a decision): 2, 3, 5, 6, 8, 9, 10 accepted; 1 accepted as rewording (brief §3 already limits free
absorption to single-relation facets); 7 accepted except that the bootstrap was already over worlds (2,000 resamples of
the 5 worlds, RL-505) and the no-link worlds already keep the real missing rows and hold-out rules; 4 correct algebra,
small effect here. Check (scratch `mass_ratio.py`, read-only, saved stage-2 K-4 fits, 50 converged per approach):
T_X̂ ÷ T_X per relation (total reconstructed tie weight over the loss cells Ω_r ÷ total data tie weight), min / median /
max — approach 1: article×journal 1.0000 / 1.0026 / 1.0071, author×affiliation 0.9940 / 0.9988 / 1.0035, author×article
0.9902 / 0.9951 / 1.0010, child×article 0.9961 / 0.9979 / 0.9997, parent×child 0.9992 / 0.9995 / 0.9996; approach 2:
article×affiliation 0.9989 / 1.0027 / 1.0059, article×article 0.9873 / 0.9940 / 1.0021, article×journal 0.9988 / 1.0035 /
1.0073, child×article 0.9951 / 0.9962 / 0.9975, parent×child 0.9993 / 0.9995 / 0.9997. Reason: each relation has its own
core, and the derivative of generalised KL with respect to a common factor c on Z^(r) at c = 1 is Σ_Ω x̂ − Σ_Ω x, zero at
a stationary point. Switching to β_abs moves β by ≤ 1.3 % (median ≤ 0.6 %), s by ≤ about 0.013 (mostly ≤ 0.006) vs
yardstick 0.037; measurements not rerun, so "no conclusion changes" is expected, not shown. Same cells on both sides already
(D over visible ties, R over Ω_r = observed rows × all columns minus hidden cells and the article×article diagonal;
`fit/stage2_closure.recon_kk`); pairs with zero data weight already give no score; no small-denominator rule yet.
Derived, not yet checked on fits: per entity i of facet f, Σ_{r∋f} w_r (Σ_j x̂ − Σ_j x over i's cells in Ω_r) = 0 at a
stationary point (rescaling one row; λ_child term drops out because shares are unchanged by rescaling a row) — for
children (two relations) an entity under-reconstructed in one relation is over-reconstructed in the other by the weight ratio, with or
without a community link; the seesaw score reads whether that offset concentrates on one community pair beyond no-link
worlds. Corrects brief caveat 1. Narrow valid form of (ii): with all other parameters fixed the loss on each relational matrix is convex
in one loading, so if the other relations' loss rises at the carrier-only best value, the joint best value is lower.
Expected for point 6: off-diagonal core cells at the clamp under Adam imply non-negative gradients (local optimum), so
the gradient check cannot show whether a better full-core solution exists; refits can.
Proposed (not decided): without fits — (a) β_abs with a minimum-denominator rule, measurements and yardstick rerun; (b) check
the per-entity identity; (c) attribution sensitivity with row-normalised loadings; (d) planted rates with intervals,
split by core recovery; (e) off-diagonal core gradients, alignment match strength; (f) revise the brief and GLOSSARY E14.
With fits (owner's permission): (g) more no-link and planted worlds (pair-specific and family-wise thresholds); (h) refits
from non-diagonal core starts vs diagonal-constrained cores.

### RL-511 — 2026-12-06 — Review checks approved; CSF fits (g), (h) built and smoke-tested, not submitted
Owner: "I approve tests a-f as well as g-h. If csf is needed let me know." (a)–(f) run on incline (no fits); (g), (h)
need CSF. Found while designing (h): the production start already has off-diagonal core cells at 10 % of the diagonal in
every relation (S3 10 %, `init.offdiagonal_start`), and start test 2 (RL-280, K 13, real data) already showed that 5 /
10 / 20 % off-diagonal starts return to diagonal cores, while random starts keep some off-diagonal weight at higher
training loss; the planted test has a truth-start arm (RL-503: e.g. fitted truth, child×article ρ 0.6, recovery 0.79 vs
0.42 from the production start, training loss 13 lower). What (h) adds: K 4, strong off-diagonal starts, a diagonal-
constrained comparison. Code: `fit/solver.fit(..., diagonal_cores=None)` — relation names or "all" whose off-diagonal
core cells are projected to the positivity floor at the start and after every step (default None: no change; a stage-2
production job rerun for 40 epochs reproduces its saved data-loss history exactly, max |diff| 0.0); `run_fit` passes
`job["diagonal_cores"]`; `aggregate.START_KEYS` + "diagonal_cores" (cell key only when set). `planted_offdiag.truth_fit_dir`:
world seed w → hold-out group (w − 1) mod 10, seed rank (w − 1) // 10 (worlds 1–10 unchanged; 50 distinct truths for
1–50, checked). `fit/absorption_review_jobs.py` → `fit/slurm/jobs_absorption_review.jsonl` (410 jobs, 410 distinct ids,
none overlapping the 720 existing planted jobs): (g) 285 — fitted-truth no-link worlds 6–50 (45), fitted-truth community
links in each of the five relations at ρ 0.1 / 0.3 / 0.6, worlds 6–20 (225), synthetic-truth no-link worlds 6–20 (15),
stage planted_offdiag; (h1) 100 — real data K 4, both approaches, 10 groups, stage-2 production settings copied from each
fit's spec: random start and 50 % off-diagonal start (two lowest seeds per group, paired with production fits), all cores
held diagonal (lowest seed), stage core_start_K4; (h2) 25 — planted, fitted truth, all cores held diagonal, no-link and
child×article / article×article at ρ 0.3 / 0.6, worlds 1–5, stage planted_offdiag_diag. Smoke test: one job per arm plus
world 50, 40 epochs, scratch output — all ran; diagonal arms end with off-diagonal cells at 1e-7. Submission script
`fit/slurm/absorption_review.sh` (52 tasks × 8 fits, ≈ 40–60 CPU-hours); owner submits.

### RL-512 — 2026-12-06 — Review checks (a)–(f) done on incline (no fits); brief version 2; GLOSSARY E14 revised
Owner: "I approve tests a-f as well as g-h." Code: `fit/community_link_readings.py` — β = pair-attributed reconstructed ÷
data tie weight (absolute, over Ω_r; `fit/stage2_closure.recon_kk`), β_share (RL-504 form) kept beside, attributed tie
count per pair with MIN_PAIR_TIES = 25, `--shares rownorm` (row-normalised loadings), `--stage`; reruns →
`fit/results/{stage2,planted_offdiag}/community_link_readings{,_rownorm}.json` (160 planted fits = production start,
density 1, fitted + synthetic). `fit/absorption_review_readings.py` → `fit/results/planted_offdiag/absorption_review_
measurements.{json,log}`. `fit/absorption_review_checks.py` → `…/absorption_review_checks.{json,log}` (100 real + 160 planted
fits; rebuilt planted worlds reproduce a saved fit's relation losses to 2e-7).
(a) β_abs: |s_abs − s_share| ≤ 0.018 real, ≤ 0.065 planted (synthetic worlds: T_X̂ ÷ T_X up to 1.058 in article×article;
fitted-truth worlds 0.995–1.005). Minimum rule dropped 0 real and 29 planted pairs (smallest real attributed count 29.4).
Fitted-truth no-link reference: pooled q95 0.0362 (bootstrap over worlds 90 % 0.0335–0.0384; 5 worlds, 414 scores;
share form 0.0363); family-wise q95 of world maxima 0.100 (5 worlds, not usable); synthetic 0.0313; per-relation-pair q95
from 29–30 scores (e.g. article×article → article×affiliation 0.051, child×article → article×article 0.054). Real fits,
β_abs, weighted shares: approach 2 child×article → any 0 / 1,200 (largest 0.033); article×article → article×affiliation
56 / 300 (pair {1,2} 42, {0,2} 13; share form 54); article×article → article×journal 8 / 300; approach 1
author×article → author×affiliation 27 / 300 (pair {0,2} 22; share form 23), article×journal → author×article 6 / 300.
(c) Row-normalised loadings: reference 0.0358; approach 2 article×article → article×affiliation 51 / 300 (robust);
approach 1 author×article → author×affiliation 5 / 300 and article×journal → author×article 13 / 300 (attribution-
dependent). Planted rates nearly unchanged.
(d) Planted rates, fitted truth, β_abs, weighted (planted pairs above / 10, Wilson 95 %): child×article → parent×child
10 (0.72–1.00) / 9 (0.60–0.98) / 2 (0.06–0.51) at ρ 0.1 / 0.3 / 0.6; → article×article 8 / 9 / 4; → article×affiliation
5 / 8 / 3; → article×journal 5 / 3 / 1; article×article → article×affiliation 8 / 10 / 0; → article×journal 4 / 5 / 2;
→ child×article 0 / 0 / 0; parent×child → child×article 0 / 2 / 8; leaf carriers 0–3. Split (kept in core = recovery
≥ 0.5; community lost = min matched cosine < 0.5; else absorbed with communities kept): absorbed-kept child×article →
parent×child 10/10, 8/8, 1/2; → article×article 8/10, 8/8, 1/2; article×article → article×affiliation 8/10, 10/10, —
(ρ 0.6 kept in core, 0/10). **Correction of the brief / RL-504 caption:** child×article core recovery is 0.39 at ρ 0.3
and 0.42 at ρ 0.6; the ρ-0.6 drop comes from planted communities lost (min matched cosine 0.18–0.59 in all 5 worlds;
8 of 10 planted-pair scores in the lost class), not from the core; the core explanation holds for article×article
(recovery 0.93).
(b) Per-entity identity (derived RL-510): |E_i| ÷ S_i median over entities 0.0005–0.0037 on real fits (median over
fits; children 0.0012–0.0016, approach-2 articles 0.0007, authors 0.0037), while per-relation |residual| ÷ data is
0.12–0.62 (approach-2 articles: child×article 0.22, article×affiliation 0.57, article×article 0.62, article×journal
0.56). Single-relation facets (one relation, so E_i is the residual of that relational matrix): median 0.0005–0.007, q90 up to
0.15–0.46 for journals / organisations (low-degree rows slow to converge — not examined). Synthetic planted worlds slower
(organisations 0.018).
(e1) Off-diagonal core gradient γ_kl = 1 − H_kl ÷ G_kl (derivative of w_r loss_r = w_r (G − H)): real fits — every
off-diagonal γ > 0 in every relation and fit (minimum 0.083 child×article approach 2; others 0.13–0.68), diagonal
|γ| ≤ 0.056, max off-diagonal Z 1e-7: local optima where every community link raises the loss. Planted: γ ≈ 0 at cells
partly kept in the core (child×article ρ 0.3/0.6, article×article ρ 0.3/0.6); absorbed links: γ at planted cells lower
than at other off-diagonal cells (child×article ρ 0.1 median 0.19 vs 0.38; article×affiliation ρ 0.3 0.39 vs 0.63;
article×journal 0.23 vs 0.33; parent×child 0.31 vs 0.46), also in single-relation-facet relations. Real fit-minimum γ
vs 5 no-link worlds (approach 2): article×affiliation median 0.48 vs 0.57–0.61, article×article 0.59 vs 0.67–0.72,
article×journal 0.21 vs 0.25–0.31, child×article 0.16 vs 0.20–0.26, parent×child 0.455 vs 0.43–0.45 — lower in four
relations: weak community links or misspecification (model-generated worlds are less heterogeneous); not separable,
uncalibrated. (e2) Alignment match strength ≥ 0.99999 in every relation and real fit.
(f) GLOSSARY terms 6, 9, 10 and E14 revised (λ_child term in the child gradient; the two stationary-point properties;
(i)/(ii) and the seesaw as possible outcomes with the narrow one-loading form; β absolute; attribution named; yardstick
as exploratory reference). Brief version 2 `plans/ticket107_layer2/community_link_absorption_triangulation.md`
(changes listed in its §0; new reviewer questions on the identities, the pair-concentration test, γ and the pending
design). Already noted while designing (h) (RL-511): production start has 10 % off-diagonal cores; start test 2 (RL-280).

### RL-513 — 2026-12-07 — Review checks (g)–(h): CSF fits read; diagonal cores are a property of the loss landscape at K 4; article×article signal revised (beyond 50 no-link worlds)
Owner: "The csf job has beem performed. Please report on the results and on what follows from them." CSF array 25961851
(`fit/slurm/absorption_review.sh`): 410 / 410 fits with measures.json, all converged, 0 errors (core_start_K4: random
40, max 3,888 epochs; 50 % off-diagonal 40, max 1,668; diagonal 20, max 1,493; planted_offdiag (g) 285, max 2,956;
planted_offdiag_diag 25, max 2,248). Measurements on incline33, no fits. Code: `fit/planted_offdiag_analysis.py --reuse`
(computes only fits added since; 285 new rows → `fit/results/planted_offdiag/readings.json`, 1,005 fits; the 720
RL-503 rows unchanged); `--stage planted_offdiag_diag` → `fit/results/planted_offdiag_diag/readings.json`;
`fit/community_link_readings.py` reruns (445 planted fits, weighted and rownorm; 25 diagonal fits);
`fit/align.py --stages core_start_K4` (aligned.json on RDS); new `fit/core_start_analysis.py` →
`fit/results/core_start_K4/core_start_readings.{json,log}`; new `fit/planted_diag_analysis.py` →
`fit/results/planted_offdiag_diag/planted_diag_comparison.{json,log}`; `fit/absorption_review_checks.py` gains
`--skip-real`, per-stage paths and (e3) (real γ vs no-link worlds) → `…/planted_offdiag/absorption_review_checks.*`
and `…/planted_offdiag_diag/absorption_review_checks.*`; `fit/absorption_review_readings.py` rerun (50 worlds).
(h1) Real data, K 4; each check fit paired with the stage-2 production fit of the same approach, group and seed;
yardstick = production seed pairs within a group (100 per approach): |Δ training data loss| median 1.0, q95 3.1 / 2.6
(approach 1 / 2; mean data loss 1,631 / 1,510); Δ held-out existence SD 0.003; matched cosine of weighted membership
columns (all facets) min q05 0.86, median 0.89. Production: off-diagonal share of reconstructed tie weight 0.0000 in
every relation. Diagonal-constrained (10 / 10): Δ loss +0.39 (SE 0.14) / +0.40 (0.17), 2 of 10 lower each; Δ existence
−0.001; cosine 0.98; γ > 0 everywhere (min +0.13). 50 % off-diagonal start (20 / 20): every link closes (0.0000);
Δ loss +2.02 (0.21; 0 of 20 lower) / +0.66 (0.15; 2 of 20); Δ existence ±0.0003; cosine 0.97–0.98. Random start
(20 / 20): Δ loss +25.3 (2.8; +12..+40) / +35.4 (2.1; +24..+51), 0 of 40 lower; Δ existence −0.013 / −0.015 (SE 0.001);
min matched cosine 0.45 / 0.40; links stay open in parent×child (0.16 / 0.28) and child×article (0.11 / 0.16); off-diagonal
γ down to −0.03 (near-stationary); diagonal cells at the floor with γ up to +0.79 (within-community blocks closed; KKT-
consistent).
(h2) Planted, fitted truth, worlds 1–5, cores diagonal; per world Δ training data loss diagonal − production / truth
start − production (RL-503 truth-start fits): no link −0.2 / −2.1; article×article ρ 0.3 −0.3 / −2.3; ρ 0.6 +0.7 (5 of 5
> 0; production recovery 0.86–0.99) / −2.2; child×article ρ 0.3 +0.2 / −5.8 (one world −19.6 where production lost a
community); ρ 0.6 +2.7 (+1.2..+4.7) / −15.4 (−10..−22; truth-start recovery 0.79, min matched cosine 0.70–0.73 vs
production 0.18–0.59). γ at planted cells of the diagonal fits: article×article ρ 0.6 median −0.32 (min −0.45), ρ 0.3
+0.02; child×article ρ 0.3 / 0.6 median ≈ 0, min −0.32 / −0.28; other off-diagonal cells +0.23..+0.76.
(g) 50 fitted-truth no-link worlds, β_abs, weighted: pooled q95 0.0321 (boot90 0.0306–0.0342; 4,140 scores; RL-512
0.0362 from 5 worlds); family-wise q95 of world maxima 0.0828; per-relation-pair q95 0.0048 (article×affiliation →
article×article) to 0.054 (child×article → article×article; article×article → article×affiliation 0.051); synthetic
(20 worlds) 0.0326. Rownorm 0.0325 / 0.0792. Planted rates (20 worlds per cell, planted pairs above / 40, Wilson 95 %;
other pairs): child×article → parent×child 40 (0.91–1.00) / 39 (0.87–1.00) / 18 (0.31–0.60) at ρ 0.1 / 0.3 / 0.6, other
7/80, 11/80, 13/80; → article×article 37 / 39 / 21, other 16/76, 14/76, 16/80; → article×affiliation 23 / 35 / 14;
→ article×journal 11 / 6 / 8; article×article → article×affiliation 31 (0.62–0.88) / 37 (0.80–0.97) / 14 (0.22–0.50),
other 9/77, 14/80, 11/80; → article×journal 11 / 11 / 7; → child×article 0 / 0 / 0; parent×child → child×article
0 / 24 / 36; article×affiliation carrier → any 0/40; article×journal carrier ≤ 11/40. Split, worlds: child×article ρ 0.6
kept in core 10, community lost 7, absorbed with communities kept 3 (**amends RL-512**: in worlds 1–5 all lost a
community; over 20 worlds the ρ-0.6 drop comes from both the core and lost communities); child×article ρ 0.3 absorbed 19,
lost 1; article×article ρ 0.3 absorbed 16, core 4; ρ 0.6 core 20. Non-planted pairs in link worlds exceed at up to 20 %
(5 % expected): the measurement locates the relation pair better than the community pair. *[2026-12-09 correction, RL-527: wrong baseline. The pooled line is 5 % only on average over cells; per (relation pair, dimension pair) cell its no-link rate is 0–80 %. Against the same cells in no-link worlds, non-planted pairs exceed at their own no-link rates (observed 7, 11, 16, 14, 9, 14 vs expected 6.0, 6.0, 16, 16, 8.9, 9.7); statement withdrawn.]*
Real fits against the 50-world references (β_abs, weighted): approach 2 article×article → article×affiliation 56 / 300
above pooled, 47 above its per-pair q95, 24 above family-wise; 21 of 50 fits have their largest score above the
family-wise q95 (2.5 expected); the real median fit maximum in this relation pair (0.078) is reached by 1 of 50 world
maxima; pair {1,2}: real median score 0.071 above all 50 worlds' pair-{1,2} scores (median −0.021, max 0.065) *[2026-12-09, RL-527: per-cell result only. Family-wise over the 84 cells (real cell median vs no-link world maxima): p 0.16 raw, 0.77 with each cell scaled by its no-link spread — not significant; {1,2} is exploratory.]*, high in
all 10 hold-out groups (group medians 0.042–0.105); β article×article {1,2} 0.81 (worlds median 1.02, q05 0.85),
β article×affiliation {1,2} 1.08 (worlds q95 1.055). **Revises RL-504 / RL-512** ("matched by no-link worlds": a
5-world artefact). Planted comparison: article×article planted-pair score median 0.051 / 0.073 at ρ 0.1 / 0.3, planted-pair
β 0.66 / 0.60. Child×article → any: real fit maximum below all 50 worlds' (no seesaw). Approach 1: author×article →
author×affiliation 35 / 300 weighted, 6 / 300 rownorm, none above family-wise (no planted calibration).
(e3) Real approach-2 median fit-minimum γ vs 50 no-link worlds (world minima median [q05]) and carrier worlds ρ 0.1:
article×affiliation 0.480 vs 0.610 [0.575], 0 of 50 at or below; ρ 0.1 0.477; article×article 0.593 vs 0.725 [0.677],
0 / 50; ρ 0.1 0.406; article×journal 0.214 vs 0.298 [0.223], 0 / 50; ρ 0.1 0.235, ρ 0.3 0.163; child×article 0.164 vs
0.223 [0.182], 1 / 50; ρ 0.1 0.050; parent×child 0.455 vs 0.439 [0.427] (no-link level). (b) identity unchanged on 445
planted fits (|E|/S median over entities ≤ 0.0023 fitted truth, ≤ 0.017 synthetic (organisations), median over fits).
Interpretation: diagonal cores at K 4 come from the loss landscape, not the 10 % start; reconstructed values in cells joining entities of different communities are carried
by memberships; the real article×article {1,2} pattern exceeds model-generated no-link worlds; weak community link vs
structure outside the K-4 model not separable with worlds drawn from the model. Proposed (not decided): K-6 read on saved
stage-2 fits; content inspection of communities 1 and 2; misspecified no-link worlds; brief version 3 for a second review.

### RL-514 — 2026-12-07 — Triangulation kept parsimonious; substantive interpretation of (g)–(h); next steps sorted (no fits)
Owner: "I do not have a subscrition for the model performing triangulations. Therefore I cannot triangulate any output
you make or too long outputs. We should approach triangulation somewhat parsimoniously ... primarily for complex chains
of mathematical claims"; and asked what the findings mean substantively, what we know and what is necessary next vs
curiosity. Recorded: owner's triangulation rule (memory `feedback-triangulation-parsimony`). Proposed (not decided): no
second review round of brief v3. Substantive interpretation and the necessary / drop sorting as in the design doc entry of
2026-12-07 (RL-514): necessary = proposal 3 (planted bridging entities; design first), then proposal 2 (cross-relation
support of mixedness), method-note wording, {1,2} co-authorship excess as one line of the stage-3/4 interpretation;
dropped as curiosity = K-6 read, misspecified no-link worlds, separate content inspection of 1 and 2, γ calibration
against misspecification, approach-1 attribution / planted check (unless approach 1 is reported), second review round.

### RL-515 — 2026-12-07 — Communities as latent dimensions (terminology); K recheck not needed; when loss compares fits (no fits)
Owner: communities to be explained "as dimentions/latent interaction spaces", aligned with how CNMF works, apart from
theory; asked whether other K need a recheck of non-diagonal solutions and whether loss can compare options at equal K.
GLOSSARY: "Community" entry rewritten as "Community (latent dimension) k" plus a note in the terminology section; memory
`feedback-community-as-dimension`. Answer (proposals): no K recheck for the K-4 analysis (K 13 start test 2, RL-280:
5 / 10 / 20 % starts end diagonal, random article×article core +1.18 (SE 0.27) data loss, held-out value −0.0061; K 4,
RL-513); small K-6 check only if K 6 is used. Loss compares fits only with an identical objective on identical loss
cells (starts, seeds, diagonal vs full core); options that change the objective, the facets, K or the hold-out group are
compared by held-out scores.

### RL-516 — 2026-12-07 — Proposal 3 (planted bridges) built and smoke-tested, not submitted
Owner: "I think now we can move towards proposal 3 Please prepare the csf code". Built: `fit/planted_offdiag.py`
(`PARTNER`, `plant_bridges`, spec key `bridges` in `make_world`; worlds without it byte-identical, 3 world hashes
checked), `fit/run_fit.py` (saves `truth_U.npz` for bridge worlds), `fit/planted_bridges_jobs.py`,
`fit/slurm/jobs_planted_bridges.jsonl`, `fit/slurm/planted_bridges.sh`. Bridge: chosen entity's weighted loading
T_i = Σ_k U_ik w_k/‖U_·k‖ re-split (1 − m) on its main dimension, m on its partner ({0,1}, {2,3}), 0 elsewhere; chosen
10 % (≥ 20) of entities with main share ≥ 0.9 and ≥ 2 ties. World 1: articles 158 / 1,581 eligible (median 35 ties),
children 4,426 / 44,264 (2), organisations 48 / 478 (2), journals 20 / 61 (3); realised partner share = m ± 0.001.
Arms (stage `planted_bridges`, fitted truth, production start, density × 1, production λ_child, K 4): A facet × m
0.25 / 0.5 × worlds 1–10 (80); B article bridges + article×article link ρ 0.3, × m × worlds 1–10 (20). 100 fits,
13 tasks × 8, ≈ 10–15 CPU-hours. Smoke test (3 jobs, 40 epochs, scratch): all files written; arm-B truth off-diagonal
only in article×article (0.18 of max diagonal); 2.2 GB peak. Measurements plan R1 (sensitivity), R2 (false mixing in link
worlds), R4 (both present) necessary; R3 (= proposal 2) and R5 (organisations / journals) only if R1–R2 overlap.
Design doc entry 2026-12-07 (RL-516). Design choices proposed, not decided. Owner submits:
`bash fit/slurm/planted_bridges.sh`.

### RL-517 — 2026-12-07 — Planted bridges submitted; approach 1 not covered (arm proposed); link vs mixed loadings outside single-relation facets (GLOSSARY E15); R5 corrected
Owner: "I have submitted the task." (stage `planted_bridges`, 100 fits) and asked why approach 1's author facet is not in
the test, and what distinguishes a community link from mixed loadings for facets in several relations ("Shouldn't
triangulation through other facets also lead to a similar distinghushing problem?"). (1) Planted-world code is
approach-2 only; approach-1 planted check open since RL-504, sorted as conditional in RL-514; omission not flagged in the
RL-516 report. Proposed (not decided): approach-1 arm, 60 fits (no-link 10, author bridges 20, organisation bridges 20,
author×article link ρ 0.3 10; optional author×affiliation link 10), ≈ 8–10 CPU-hours (approach-1 stage-2 K-4 median
8.0 min per fit vs 6.6 approach 2). (2) GLOSSARY E15 added (concepts only): the rewrite costs outside single-relation
facets because loadings are shared and cells non-negative (K 2 example: compensation needs core cell −0.3); it is free
again when every core factors as M_a D_r M_bᵀ with one non-negative matrix per facet (M = [[1, 0.2], [0.2, 1]] →
link 0.4 in every relation, checked to 1e-16), weak for entities with few ties in other relations, and seen only as
misfit when cores stay diagonal. R5 (RL-516 plan) corrected to the homogeneity measurement (term 12) on arm A organisation /
journal bridges vs link worlds.

### RL-518 — 2026-12-07 — Approach-1 bridges arm approved and built, smoke-tested, not submitted
Owner: "I approve the approach-1 arm, please build it". Stage `planted_bridges_a1`, 60 fits: no-link worlds 1–10, author
bridges and organisation bridges × m 0.25 / 0.5 × worlds 1–10, author×article link ρ 0.3 worlds 1–10. Approach-1 settings
from stage-2 approach-1 spec.json (λ_child 702.80, basis 2342.6778). World 1: authors 647 / 6,467 eligible (median 2
ties), organisations 129 / 1,286 (median 4), realised partner share = m; link share 0.229. Code: `approach` world-spec
key (default 2; approach-2 world hashes unchanged), run_fit approach guard, jobs module `--arm a1`,
`fit/slurm/jobs_planted_bridges_a1.jsonl`, `fit/slurm/planted_bridges_a1.sh`. Smoke test 3 jobs × 40 epochs passed
(2.3 GB). Submitted approach-2 array (RL-517) had not started: it runs the edited code, results unaffected (key defaults
to 2), manifest code hashes differ. Optional author×affiliation link worlds (10) not included (not separately approved).
Owner submits: `bash fit/slurm/planted_bridges_a1.sh`.

### RL-519 — 2026-12-07 — Link vs mixed loadings re-explained; article×article example corrected (GLOSSARY E13, E15); planted bridges approach 2 complete
Owner questioned the RL-517 example (article×article as example; how a link moves into one facet's loadings; why the
other relation needs Z⁻¹) and asked for a re-explanation for limited matrix algebra ("please be careful with
language"). Correction: in article×article the same loading rows sit at both ends, so mixing imitates only core matrices
M D Mᵀ (symmetric, cross ≤ √(Z_kk Z_ll)); multiplying rows by Z gives within-A 1.09 instead of 1; [[1, 0.3], [0.3, 1]]
= mixing (0.988, 0.152) / (0.152, 0.988); undoing it elsewhere needs M⁻¹ with −0.159. Between two facets: rows × Z with
identity core matrix reproduce the relation exactly; article×journal would then need Z⁻¹ = [[1, −0.3], [0, 1]] (articles
at the row end). GLOSSARY E13 correction note and E15 additions made in this step (the previous reply had claimed them
before making them). Memory `feedback-explanation-style` extended (spell out matrix objects). CSF: stage
`planted_bridges` 100 / 100 finished, 0 errors (last 19:45); stage `planted_bridges_a1` submitted by the owner, 8 / 60.
Explanation saved at the owner's request (2026-12-08) as `plans/ticket107_layer2/link_vs_mixed_loadings_explained.md`.

### RL-520 — 2026-12-08 — Planted bridges approach 2: measurements R1, R2, R4, R5
Owner: "please report on the approach-2 planted bridges results". `fit/planted_bridges_readings.py` (100 bridge fits,
20 no-link and 300 link fits of `planted_offdiag`, link worlds 1–20; 102 s, 8 workers) →
`fit/results/planted_bridges/readings.json` (+ `.log`); entity arrays `m1_fits/readings/planted_bridges_entities.npz`
(RDS). All 420 converged; per-facet match ≠ joint match in 6 fits, all link worlds with a community lost.
R1: AUC bridges vs unmixed article 0.923 / 0.995 (m 0.25 / 0.5), child 0.698 / 0.820, journal 0.745 / 0.871,
organisation 0.720 / 0.879; articles' fitted partner share 0.190 / 0.503; rises with tie cells. R2 (share ≥ 0.25):
journal 0.072 → 0.38 at ρ 0.3, organisation 0.079 → 0.36, parent 0.055 → 0.32; articles clean except child×article
links (0.063 / 0.229 at ρ 0.3 / 0.6); overlap AUC journal / organisation ≈ 0.52–0.54 at ρ 0.3, 0.40 at ρ 0.6. R4: bridges
detectable with the link (AUC −0.032, 9 / 10 worlds lower), link absorbed 20 / 20 (vs 9 / 10 absorbed without bridges)
into unmixed articles (share ≥ 0.10 0.024 → 0.081). R5: homogeneity measurement responds to links, not to bridges.
Proposed (not decided): method-note points; R3 (proposal 2) triggered for articles (child×article) and children.
Bug fixed before reporting: R2 summary keys from first world only. Provisional ECDF plot in scratch, not committed.
Approach-1 arm 16 / 60 finished.

### RL-521 — 2026-12-08 — Planted bridges approach 2: AP within tie-count bands replaces AUC; RL-520 corrected
Owner: "why did you again used auc instead of ap given we have sparse matrices?". RL-516 plan / RL-520 used AUC against
the decided measure (AP within tie-count classes, AUC beside; GLOSSARY E11). `fit/planted_bridges_readings.py` now
computes AP (E11 formula; bridges positive, unmixed entities negative; fitted partner share rounded to 3 decimals; bands
2 / 3–5 / 6–20 / 21+ weighted by bridges; chance = weighted prevalence) beside unrounded AP and AUC; re-run 420 fits
(~100 s). R1 AP m 0.25 / 0.5: article 0.723 / 0.971, child 0.235 / 0.400, journal 0.683 / 0.822 (chance 0.40),
organisation 0.320 / 0.570 (chance 0.10 otherwise). R2 overlap AP (articles, m 0.25; no link 0.735): article×article
0.640 / 0.539 / 0.700, child×article 0.629 / 0.351 / 0.139, affiliation / journal 0.707–0.724; organisation 0.118 at
ρ 0.3 (chance 0.10). R4: AP 0.543 vs 0.723, paired −0.187, 10 / 10 worlds. Corrections: arm-B "loss within spread"
withdrawn; articles clean under 2 (not 3) carriers; child measurements from 21+ tie cells. Memory: AP rule covers entity
separations too.

### RL-522 — 2026-12-08 — Explanation file: source of the tie formula, s_r removed (glossary correction), "mixing" defined
Owner's questions on `plans/ticket107_layer2/link_vs_mixed_loadings_explained.md`: (1) why a reconstructed tie uses both
entities' loadings and the source — cells are ties between pairs; code `fit/loss.py` `cell_values`, `fit/model.py`;
form inherited from chunk13; literature Ding, Li, Peng & Park (2006, KDD), Long, Zhang et al. (2006, ICML) (existence
web-checked). (2) s_r: not part of the fitted model; planted-world generator only (`fit/planted_offdiag.py`, Poisson mean
s × U Z Uᵀ, s calibrated to the real number of tied cells [2026-12-08, RL-523: the stored truth z × s / fro is on the data's scale for 3 of 5 relations only; article × article is half the data's scale, article × journal is z / fro]); copied into GLOSSARY term 2 and the "Community (latent
dimension) k" entry in RL-504 — corrected with a dated note. (3) "Mixing" defined in a new "Key terms" section of the
file (mixing matrix M, facet-wide; rename / stretch excluded; undoing needs M⁻¹); Part 1 point 3 and Part 4 revised. No
computations.

### RL-523 — 2026-12-08 — General tie formula for K dimensions; s_r and planted-truth scale audit (no fits)
Owner: "How does it look in a more general way?" and "Please check the text and potentially code pieces to check that
we do not have misuse of sr". (1) x̂^(r)_ij = Σ_k Σ_l U^(a)_ik Z^(r)_kl U^(b)_jl over all K × K pairs; added to
`plans/ticket107_layer2/link_vs_mixed_loadings_explained.md` (Part 1 point 3, K = 3 example). (2) Text: D1's s_r
(realised share) is a symbol clash only; the world formula E[x_ij] = s_r x_ij (design doc 2026-12-04, RL-487) is exact
for 3 of 5 relations — article × article is s_r (x_ij + x_ji), article × journal has no s_r (one journal per observed
article, P(j | i)); dated notes added there and at the RL-522 statements of Z_true (GLOSSARY term 2, design doc,
RL-522). Code: `fit/planted_offdiag.py` `make_world` stores Z_true = z s / fro, which is half the data's scale for
article × article and z / fro ("scale only") for article × journal; fits unaffected, readers' true article shares
affected. Scratch checks (`scale_check.py`, `r1_article_corrected.py`, session scratchpad; read-only on the approach-2
no-link bridge fits): article bridges' true partner share 0.236 / 0.481 stored vs 0.249 / 0.499 corrected (planned 0.25 /
0.5); per-article true share change 99th percentile 0.072 (max 0.103); unmixed-article sets Jaccard median 0.984 (min
0.976); other facets identical; R1 article AP (median over 10 worlds) m 0.25 0.723 → 0.737 (paired mean +0.008, range
−0.004 to +0.024; SE over worlds 0.012), m 0.5 0.971 → 0.972 (paired 0.000; SE 0.006); smallest joint matched cosine
0.746 / 0.743 → 0.904 / 0.904 (rise +0.13 to +0.21 in 20 / 20 fits; SD over worlds ≈ 0.02). RL-521's AP conclusions
stand; "community lost" counts (joint cosine < 0.5) are not yet re-checked: planted off-diagonal measurements 79 / 1,005 lost
(36 in [0.30, 0.50)), RL-503, RL-512 (+ amendment), RL-520/521 R2 counts and R4 classes. Proposed, awaiting the owner:
F1 `truth_on_data_scale` helper (make_world + readers), F2 re-run of `planted_bridges_readings` (≈ 20 min, 12 cores) and
the planted off-diagonal measurements, F3 symbol s_cal for the world scale. A background re-run of the bridges measurements was
blocked by the session's permission check and not run.

### RL-524 — 2026-12-08 — Planted truth on the data's scale (helper), re-readings job built (no fits)
Owner: "if it is expected to produce equivalently correct results helper is ok"; "please provide the code so I could
submit it to csf"; "what is planted world's calibration factor s_cal?". Code: `fit/planted_offdiag.py` —
`TRUTH_FLOOR`, `truth_on_data_scale` (article×article Zt + Ztᵀ; article×journal Zt ÷ (fro × mean over observed articles
of the row total of U Zt Uᵀ)), `saved_truth_on_data_scale` (pre-RL-523 truth_Z.npz: floor cells → 0, convert, floor),
`journal_obs_rows`; `make_world` applies the conversion and writes "truth_scale": "data" into world info; header comment
corrected. `fit/planted_bridges_readings.py` `load` converts saved truths. Checks (scratch `helper_equivalence.py`,
`synth_journal.py`, `smoke523.py`; incline, read-only): helper on saved truth = regenerated corrected truth, maximum
relative difference 0.0 in 10 / 10 fits (fitted and synthetic truth; no link, article×article ρ 0.3 / 0.6,
article×journal ρ 0.1 / 0.6, child×article ρ 0.3 truth start density × 4, bridging arm, two bridge worlds); other
relations unchanged (saved = regenerated). Factors: article×article × 2 everywhere; article×journal × 29–46 (fitted
truth) and × 0.017 (synthetic truth: 0.0217 → 0.00037 per diagonal cell). New code reproduces the RL-523 scratch AP and
cosines (4 bridge fits); one fitted child×article ρ 0.6 "community lost" fit: min matched cosine 0.393 → 0.493. Not
re-run (scale-free): community_link_readings, absorption_review_checks / _readings. Truth-started fits (320) started
from the old truth; only a refit would change that (not proposed as necessary). Job: `sbatch
fullscale_pipeline/m1/fit/slurm/truth_scale_rereadings.sh` (16 cores, ≤ 4 h, ≈ 1 h expected): planted off-diagonal
measurements (1,005 fits) then planted-bridges measurements (420 fits); previous outputs copied to RDS
`m1_fits/readings/*_pre_rl523.*`. Ready for the owner to submit.

### RL-525 — 2026-12-08 — Re-readings submitted; why s_cal differs; orientation on links vs mixed memberships (no fits)
Owner: "I have submitted the job" (26123985, `fit/slurm/truth_scale_rereadings.sh`; step 1 started 20:56; old outputs
copied to RDS `m1_fits/readings/*_pre_rl523.*`). Stage `planted_bridges_a1`: 60 / 60 fits with measures.json. Correction:
the planted-bridges measurements take ≈ 2 min (RL-520: 102 s, 8 workers), not ≈ 20 min as stated in RL-523/524. Owner: "what
is the purpose of having different s values?" — s_cal per relation and world from world.json (`scale`): world 1
fitted truth, no link: parent×child 534.1, child×article 474.5, article×affiliation 87.2, article×article 35.1
(article×journal none); article×article link ρ 0.6 → 21.8, child×article link ρ 0.6 → 296.3 (tie counts kept);
density × 4: 2,146.3 / 1,974.3 / 353.6 / 140.6; world 2 parent×child 536.3; synthetic world 1: 0.00034 / 0.0051 /
0.0063 / 0.0015. Orientation on community links vs mixed memberships given (summary of RL-503–524; tables in the reply,
ROLLING_NOTES); no decision.

### RL-526 — 2026-12-08 — Re-readings job finished; seesaw relation pair vs dimension pair; "structure outside the K-4 model" (no fits)
Job 26123985 (`fit/slurm/truth_scale_rereadings.sh`) finished 21:28: step 1 (planted off-diagonal measurements, 1,005 fits)
20:56–21:27 → `fit/results/planted_offdiag/readings.json`; step 2 (planted-bridges measurements, 420 fits) 21:27–21:28 →
`fit/results/planted_bridges/readings.json` and RDS `m1_fits/readings/planted_bridges_entities.npz`. Old-vs-new
comparison and amendments of RL-503/512/513/520/521 next. Owner: "1. what do you mean by It finds the right relation pair
better than the right pair of dimensions. 2. what do you mean by or structure the K-4 model doesn't represent;". Scratch
measurements of `fit/results/planted_offdiag/community_link_readings.json` and `fit/results/stage2/community_link_readings.json`
(weighted, β absolute, line = pooled no-link q95 0.0321; fitted truth, production start, density 1; 20 worlds per cell;
planted pairs {0,1}, {2,3}); scripts in the scratchpad (q1_otherpairs.py, q1_toppair.py, q1_wrongrel.py), not committed.
RL-513 counts reproduced. (1) Non-planted pairs above the line, hits in worlds with no planted pair above / all such hits,
ρ 0.1 / 0.3: child×article → parent×child 0/7, 0/11; → article×article 0/16, 0/14; article×article → article×affiliation
1/9, 0/14 (ρ 0.6: 2/13, 2/16, 4/11). Highest-scoring of the six pairs is planted (chance 1/3): child×article →
parent×child 20, 20, 13 of 20 at ρ 0.1 / 0.3 / 0.6; → article×article 20, 20, 12; article×article → article×affiliation
18, 18, 12. Median score planted / other: 0.089 / 0.008, 0.100 / 0.014 (→ parent×child); 0.051 / −0.043, 0.073 / −0.042
(article×article → article×affiliation). Relations other than the carrier as r (all r′, all pairs): 0.04 / 0.06
(child×article link ρ 0.1 / 0.3), 0.02 / 0.02 (article×article link); carrier as r, all r′: planted pairs 0.69 / 0.74,
0.35 / 0.40, other pairs 0.05–0.09; no-link worlds 0.05. Real approach 2, article×article → article×affiliation, 50 fits,
per pair above / median / top-pair count: {1,2} 42 / 0.071 / 39; {0,2} 13 / −0.051 / 9; {1,3} 0 / −0.020 / 2; {0,1} 1 /
−0.306 / 0; {0,3} 0 / −0.296 / 0; {2,3} 0 / −0.050 / 0. Interpretation (descriptive): the measurement locates the relation pair at
the no-link rate elsewhere; "every pair above the line" over-reads dimension pairs (side-effect hits alongside the true
pair); the top pair locates the linked pair at ρ 0.1–0.3; the real {1,2} pattern has the planted shape, {0,2} not
separable from a side-effect. *[2026-12-09 correction, RL-527: the 5 % / chance-1/3 baselines were wrong. Against the same cells in no-link worlds the non-planted hits are at their no-link rates (no side-effect); the co-occurrence count is uninformative (planted pairs fire in almost every link world); top-pair chance = no-link share 18 / 36 / 19 of 50, not 1/3; the {1,2} cell exceeds the line in 9 of 50 no-link worlds, not 2–3.]* (2) Explained: the no-link worlds contain only what the K-4 model with diagonal cores
generates; the real excess is (a) a weak community link or (b) structure outside the model's form (a further dimension;
blocks of article×article ties from authors publishing in both), not separable with worlds drawn from the model;
separating checks on the RL-514 drop list (not decided). No decision.

### RL-527 — 2026-12-09 — Seesaw line per cell, q95 vs q99, multiple comparisons; RL-513 / RL-526 baseline corrected (no fits) *[2026-12-09, RL-529 language clean-up: "co-authorship" here = shared-author ties of the article×article matrix (same person on two articles; GLOSSARY term 17); "trial articles" = articles of the Psychology data set (term 15).]*
Owner: "1. how sound isin your opinion our method when we use 95 percentile ... Shall we consider at least using 99th
percentile? What are the pros/contras? 2. have you accounted for potential multiple comparisent problem and using holm,
bonferoni or smth similar? ... 3. do I correctly understand that in real data under K=4 we have 2 communities linked? 4.
are structures the model under K=4 cannot represent hypothetical ... or we suspect/know thet they exist in our data?".
Scratch scripts (scratchpad: q527_thresholds.py, q527_baselines.py, q527_familywise.py, q527_noncarrier.py; not
committed) on `fit/results/planted_offdiag/community_link_readings.json` (50 fitted-truth no-link worlds, production
start, density 1; 4,140 scores, 84 cells per world) and `fit/results/stage2/community_link_readings.json` (approach 2, 50
fits, 4,200 scores). Pooled q95 0.0321 (boot90 0.0306–0.0342), q99 0.0536 (0.0514–0.0558; 42 scores above); per no-link
fit mean scores above 4.1 / 0.84; fits with ≥ 1 above 98 % / 58 %; family-wise q95 0.0828. Per relation pair, no-link
share above q95 / q99: child×article → article×article 0.272 / 0.055, article×article → article×affiliation 0.121 /
0.038, article×journal → article×article 0.110 / 0.031, child×article → parent×child 0.073 / 0, others ≤ 0.059 / 0.014.
Per cell up to 0.80 (child×article → article×article {1,3}, {2,3}); article×article → article×affiliation per pair
{0,1} 0.20, {0,2} 0.24, {0,3} 0.04, {1,2} 0.18, {1,3} 0.02, {2,3} 0.06. **Correction of RL-513 / RL-526:** link-world
hits vs same-cell no-link expectation — planted 40 / 39 vs 3.2 (→ parent×child), 37 / 39 vs 16 (child×article →
article×article), 31 / 37 vs 5.2 (article×article → article×affiliation); non-planted 7 / 11 vs 6.0, 16 / 14 vs 16.0,
9 / 14 vs 8.9 / 9.7; non-carrier relations 48 / 67 vs 37 (child×article link, of 1,180), 29 / 26 vs 63 (article×article
link). Top pair ∈ {{0,1},{2,3}} in no-link worlds 18 / 36 / 19 of 50 (link worlds 20 / 20 / 18 of 20). RL-513's
"locates the relation pair better than the community pair" and RL-526's side-effect measurement withdrawn; dated notes at
RL-513, RL-526, design doc, GLOSSARY E14, triangulation brief. q99 planted: child×article → parent×child 40 / 38 (ρ 0.1 /
0.3), → article×article 35 / 38, article×article → article×affiliation 17 / 29 (q95 31 / 37). Real at q99: 51 / 4,200;
{1,2} 36 / 50 (no-link 3 / 50). Multiple comparisons (statistic = median over the 50 real fits per cell; m = 84): {1,2}
0.071, per-cell empirical p 0.020 (floor 1/51); family-wise max statistic raw p 0.157 (7 of 50 world maxima ≥ 0.071),
scaled by each cell's (q95 − q50) p 0.765; Bonferroni / Holm need p < 0.0006 (≥ 1,679 worlds); normal p unusable
({1,2} worlds median −0.021, max 0.065, SD 0.093). Surviving family-wise (scaled p 0.020): article×affiliation /
article×journal → child×article {2,3}, {1,3}, real medians −0.006 to −0.002 vs worlds −0.050 / −0.041 — real child×article
β {1,3} 0.999, {2,3} 0.994 vs worlds 0.959 [q95 0.972], 0.950 [0.960]. Citations web-checked: Holm 1979 (Scand. J. Stat.
6(2) 65–70), Westfall & Young 1993 (Wiley), Benjamini & Hochberg 1995 (JRSS B 57, 289–300). Interpretation (descriptive; no
decision): read scores per cell; {1,2} exploratory, not significant after correction; no community link in the fits;
structures outside K 4 exist in general (co-authorship blocks by construction, K-6 evidence, other real-vs-world
differences), their role in {1,2} untested. Offered: count of authors with ≥ 3 trial articles and their blocks' share.

### RL-528 — 2026-12-09 — Per-cell seesaw measurement decided (owner); author blocks in co-authorship (saved build and fits; no fits) *[2026-12-09, RL-529 language clean-up: "co-authorship" here = shared-author ties of the article×article matrix (same person on two articles; GLOSSARY term 17); "trial articles" = articles of the Psychology data set (term 15).]*
Owner: "1. I agree with Reading each cell against its own no-link distribution would. But be careful with the
interpretation - what would such comparicent mean mathematically and substantively 2. you can make the analysis you
rproposed related to count the trial's authors with 3 or more articles and the share of co-authorship tie weight their
blocks carry, overall and between dimensions 1 and 2. But please explain what is its purpose: what it can show".
**Decided:** seesaw scores are read per cell against the same cell in the no-link worlds (empirical p, (1 + #≥) / 51);
interpretation as a model check of the fitted no-link K-4 description (design doc entry). Illustration (scratch): score
0.033 → p ≈ 0.18 in article×article → article×affiliation {1,2}, ≈ 0.78 in child×article → article×article {2,3} (no-link
median 0.047, q95 0.063). New `fit/author_blocks.py` → `fit/results/stage2/author_blocks.{json,log}` (30 s, incline;
approach 2, K 4, 50 stage-2 fits, aligned numbering, weighted memberships; counts and shares only, no person identifiers).
Decomposition: x_AB = Σ_shared g_p / |S_A ∪ S_B| / (s_A s_B)^¼, g_p = 1/(n_p − 1), split over shared persons by g_p /
Σ g_q. Checks: P5 rebuilt from P1's byline pattern, max relative error 3.1e-16; data_pair_share and β vs stored
community_link_readings: max |Δ| 4.9e-17 / 8.9e-16 (50 fits). Data: 10,052 persons; 1 / 2 / 3 / 4 / 5 / 6+ trial
articles: 9,259 / 635 / 112 / 22 / 9 / 15 (max 17); 1,107 tie cells, 840 touching a block (n_p ≥ 3); tie weight from
n_p ≥ 3 0.356, n_p = 2 0.644, n_p ≥ 6 0.102; all co-authorship: 793 contributing persons, half by 209, effective number
440, top-10 share 0.087. Per pair (median [q05, q95] over 50 fits): share / from n_p ≥ 3 / persons for half / effective
number / top-10 share / β: {0,1} 0.031 / 0.308 [0.221, 0.385] / 24 / 62 [45, 76] / 0.287 / 1.306; {0,2} 0.019 / 0.530
[0.356, 0.682] / 10 / 26 [19, 33] / 0.515 / 1.051; {0,3} 0.043 / 0.371 [0.325, 0.425] / 27 / 71 [56, 89] / 0.245 / 1.296;
{1,2} 0.043 / 0.575 [0.474, 0.659] / 14 [10, 18] / 32 [25, 45] / 0.432 / 0.813; {1,3} 0.046 / 0.378 [0.312, 0.446] / 29 /
75 [62, 89] / 0.245 / 1.002; {2,3} 0.029 / 0.391 [0.271, 0.508] / 15 / 40 [28, 51] / 0.379 / 0.881; within 0 / 1 / 2 / 3:
share 0.100 / 0.219 / 0.123 / 0.345, from n_p ≥ 3 0.300 / 0.328 / 0.357 / 0.341, effective number 68 / 126 / 65 / 205,
β 0.860 / 1.028 / 1.011 / 0.965. Reconstruction on the tie cells themselves / data weight: 0.001–0.004 (median), i.e. β
is carried by the empty-cell part (dimension-level totals). Interpretation (descriptive): co-authorship between 1 and 2 relies
on block authors more than any other pair except {0,2}, and is carried by about half as many authors as same-size pairs;
consistent with explanation (b2), cause not established; {1,2} exploratory. Planted worlds contain no blocks (36 % of real
co-authorship tie weight is in blocks): a limit of every article×article calibration.

### RL-529 — 2026-12-09 — Language clean-up (GLOSSARY terms 15–19); data provenance and generality of RL-527/528 (no computation)
Owner: "0. we should again make a language clean up. you need to abandon term trial article or define it. ... it is
not clear how coauthorship ties are defined. Are they ties in article*article relational matrix? It is also not clear
... whether the results you got are from planted worlds or from K4 fits. ... which results are based on whcih data and
how they can be generalized: for the method we use or for the data we use". GLOSSARY terms 15 (Psychology data set,
2,136 articles in `psych_trial_v3`), 16 (person; kept bylines; 10,052), 17 (shared-author tie = article×article tie,
same person on two articles; weight formula; 1,107 tied pairs; a person's part), 18 (block of a person, block author
n_p ≥ 3; "a tie lies in a block"), 19 (data provenance A / B / C; method vs our data). Dated notes at RL-527 and RL-528
(RUN_LOG and design doc). Provenance and generality as in the design doc entry. No decision.

### RL-530 — 2026-12-09 — Language rules (owner): "block author" retired; "Proposed concepts" section; SESSION_PROTOCOL §L; {1,2} thesis line corrected (no computation)
Owner: "so far you tend to overinvent and overintroduce new conceptual entities breaking the occam's razor principle …
I think we can use authors with >2 papers instead of block authors. Likewise we can say set of all article pairs written
by an author with >2 papers"; new concepts only as proposals in a "proposed concepts section at the end of your
responses … only when you believe the invention of a new concept is needed"; literature concepts excepted; "As an
option, you can make a subsection devoted to language in the session protocol"; the RL-529 line "dimensions 1 and 2 share
more authors than four overlapping dimensions generate" "reads horribly" ("overlap" between dimensions and "generation"
undefined). **Decided (owner's words):** "block of a person" / "block author" → "authors with more than two articles" and
"the set of all article pairs written by an author with more than two articles" (GLOSSARY term 18 retired; RL-528/529 and
the design doc use the old words with exactly this meaning); new concepts only via a "Proposed concepts" section.
**Done (offered option taken):** SESSION_PROTOCOL §L "Language". **Thesis line corrected:** the RL-529 line also misstated
the quantity — the measured excess is a community pair reconstruction ratio β, not a count of shared authors. Corrected line: "In the
Psychology data set at K 4, the fitted model reconstructs 81 % of the shared-author tie weight attributed to dimensions 1 and 2
(median over 50 fits), while refits of data simulated from the same fits with no community links (dimensions related only
through articles' loadings on several dimensions) reconstruct a median 102 % (5th percentile 85 %). Exploratory: not
significant after correcting for the 84 cells read. Of the tie weight between dimensions 1 and 2, 58 % comes from authors
with more than two articles (36 % over all shared-author tie weight), and half of it from 14 authors, against 27–29 for
dimension pairs with a similar amount of tie weight." Proposed (not decided): keep or drop "shared-author tie" (term 17)
and the provenance labels (A)/(B)/(C) (term 19), both coined in RL-529 without a proposal.

### RL-531 — 2026-12-09 — Terms decided (article×article tie; no data-source letter labels; fewer labels); levels of explanation (owner's draft); Lean opinion (no computation)
Owner: "1. As regards the proposed concepts: article*article tie is a better word use - far more exact. 2. we better not use
provenance labels. Eah of them stands for 2 words, so we can use the full 2 words names instead. We too frequently use
letter lables for approaches or other agenda poitns." **Decided (owner's words):** "shared-author tie" (RL-529/530) →
"article×article tie" (GLOSSARY term 17); letter labels (A)/(B)/(C) retired → "data only", "real fits", "planted worlds"
(term 19 renamed "Data source of a result"); SESSION_PROTOCOL §L item 6 (full names instead of letter/number labels;
established numbered labels get their content beside them at first use). Owner's draft classification of explanation
levels (mathematical, model, research, theory; levels may be combined; "not very comprehensively contemplated, so you can
correct/propose things") recorded verbatim in §L item 7 as a draft. Proposed, not decided: the model level names which
procedure it describes (the fit vs measurements computed on a fit); the research level has a measurement part and an
inference part, and "substantive" requests are read at the research level; measurement dimensions in the field's terms stays
at the research level (no fifth level); theory-level origin named where an assumption enters; checks per level. Owner
asked whether Lean could verify claims not established in the literature: opinion given — suitable only for purely
mathematical claims about our formulas; cannot reach claims about the solver, statistical behaviour or our data; formal
statement must still be read against the prose claim; Lean/Mathlib not installed (home install possible, several GB);
recommended tiers: numerical check on random instances → SymPy (1.14.0 in tensor_env) → Lean for few central unpublished
mathematical claims → model triangulation for chains mixing levels; pilot offered, not started. Proposed concept: names
"author-facet approach" (approach 1) / "article×article approach" (approach 2).

### RL-532 — 2026-12-09 — Levels of explanation refined (owner decisions); new measures need approval; approach names; Lean install (no computation on data)
Owner: "1. mathematical level I agree. I think that some trivial things we derive may not need to be tested on lean (e.g.
if we can check if on our data instead). Something more complex, less testable can be considered for lean-based
triangulation. 2. A great proposal to clarify what do you mean: the fit or the post-fit interpretation … what do you mean
by a reading? … 3. great point on measurement and inference, I agree. … when you consider a new measure, you should
firstly receive my approval … 4. theory level - I agree. 5. I am in general agree with your recomendations … 6. you can
install lean and mathlib to the directory. 7. I agree with author-facet approach and article*article approach namings".
**Decided:** SESSION_PROTOCOL §L item 7 refinements (Lean only for complex, less testable claims; fit vs after-fit
stated in model-level explanations; research level = measurement + inference; theory origin named); §L item 8 (new
measures, including qualitative operations, need approval first); GLOSSARY term 20 (author-facet approach = approach 1;
article×article approach = approach 2). **Explained:** "reading" has been used in three senses — a quantity computed
from a finished fit by a stated formula (membership reading, seesaw score), the way such a quantity is judged against a
reference (the decided "per-cell reading" = each cell's score compared with the same cell in no-link worlds), and an
interpretation (the owner's decided reading R-A); proposed: retire "reading" in new text, use "post-fit measure" for the
first, name the comparison for the second, "interpretation" for the third (pending owner). The "dimensions in the field's
terms" remark meant the existing stage-2 inspection (RL-457: top-loading articles' titles and journal names per fitted
community, judged by the owner), not a new measure; the wording was loose. "Identity check" explained with a SymPy
example (scratch `sympy_identity_demo.py`: tie split over shared persons sums to the tie; column scaling compensated in
the core matrix leaves the reconstruction unchanged; both simplify to 0). Lean: elan + Mathlib project `~/lean_pilot`
installed in the home directory (owner's go-ahead), outside the git repository.

### RL-533 — 2026-12-09 — "Reading" replaced: measure / measurement / interpretation (owner); texts corrected (no computation)
Owner: "0. could you please theck the texts on git and correct the word use of "reading" 1. As regards post-fit measure, I
think we should distinguish between the (post-fit) measures and (post-fit) measurements. Measures are instruments like AP
which have their values. Measurements are procedures we do after fit in which we apply the measures." **Decided:**
GLOSSARY term 21 (measure = instrument with formula and value; measurement = procedure applying measures, after the fit
or to the data; interpretation = what we conclude); SESSION_PROTOCOL §L item 7(b) updated. **Corrected in the living
documents** (922 occurrences of "reading(s)" in tracked markdown; ordinary-English uses such as reading a file or an
article left): GLOSSARY (38 changes, e.g. term 10 "Seesaw measurement", term 12 "homogeneity measurement", "link-only
reference", E13 "Interpretation A / B", "owner's decided interpretation R-A"), SESSION_PROTOCOL (1), stage-3 analysis
spec (20; table columns "Measure" / "Interpretation"), two-component note (title "Two-component measurement …"; Table 3
columns "defensible interpretation / interpretation to avoid"), link-vs-mixed explanation (1), M1_PROGRESS (non-quoted
uses), ROLLING_NOTES State section. **Not rewritten** (historical records, by the recording convention): RUN_LOG, design
doc, FINDINGS (terminology note added at the top of each), CLAUDE.md, triangulation records, older plans, generated result
files; owner quotes everywhere; file and job names (`readings.json`, re-readings job). **Correction of RL-532:** Lean
toolchain (elan 4.5.0, Lean v4.37.0-rc2) and the Mathlib project `~/lean_pilot` were created, but the Mathlib cache
download failed (curl could not find the CA certificates, path `/etc/ssl/certs/ca-certificates`); retried with the
system bundle `/etc/pki/tls/certs/ca-bundle.crt`.

### RL-534 — 2026-12-09 — Historical records rewritten: "reading" → measure / measurement / interpretation (no computation)
Owner: "yes, rewrite the historical records too". Rewritten in place: RUN_LOG, design doc, FINDINGS, CLAUDE.md, the
triangulation records (community-link absorption, two-component), start-test, start-test-2 and damping-test plans,
tickets 84 and 86–87 plans, D1 pre-registration, layer-2 README, ROLLING_NOTES history sections. 623 occurrences
classified by context, the list reviewed, then replaced: measurement(s) ≈ 400 (a quantity or procedure: "membership
measurements", "seesaw measurement", "readings only" → "measurements only"); interpretation(s) ≈ 150 (conclusions:
"Reading:" result lines, "Reading given to the owner", "assistant's / owner's / substantive / faithful reading",
"reading R-A"; "reading rule" → "interpretation rule"); "content reading" → "content inspection" (6); table column
"Reading" → "Measure" (3); kept ≈ 50 (ordinary English: reading files, articles, samples; blind reading and reading checks
of texts; second reading by Sonnet). Not touched: owner quotes (paired double quotes, multi-line), file and job names,
RL-532/533 (they discuss the word), corpus and G3 documents and generated result files (ordinary English or article
titles about reading). The terminology notes at the top of RUN_LOG, design doc and FINDINGS updated accordingly.
*Lean status (same day):* Mathlib cache downloaded with the system CA bundle (9,165 files, 0 failures). Test proof
(`~/lean_pilot/Test.lean`: the three parts of an article×article tie sum to the tie, `field_simp`) compiles against
Mathlib in about 2 min (loading Mathlib). Disk: `~/lean_pilot` 29 GB, `~/.elan` 7.2 GB, download cache `~/.cache/mathlib`
2.2 GB (removable). Ready for a pilot claim chosen with the owner.

### RL-535 — 2026-12-09 — Planted bridges, author-facet approach (approach 1): measurements and results (saved fits, no new fits)
Owner: "yes, adapt the script and report the results". `fit/planted_bridges_readings.py --approach 1` (approach-2 path
unchanged, not re-run): the arm's own worlds (stage `planted_bridges_a1`, RL-518): no-link 1–10, author bridges and
organisation bridges × partner share m 0.25 / 0.5 × worlds 1–10, author×article community link ρ 0.3 worlds 1–10; 60 / 60
converged, no community lost, per-facet match = joint match in every fit; 2 min 18 s, 8 workers →
`fit/results/planted_bridges_a1/readings.json`; entity arrays `m1_fits/readings/planted_bridges_a1_entities.npz` (RDS).
Added for this arm: seesaw measurement in every world (`community_link_readings.unit_planted`, as approach 2), each cell
compared with the same cell in the 10 no-link worlds (line = their maximum; a new no-link world exceeds it with
probability ≈ 1/11), counting also exceedances with a positive score; homogeneity measurement in every world; whether the
planted link is kept in the core (as the approach-2 classes). All results are from planted worlds built from the
author-facet approach's K-4 fits to the Psychology data set.
(1) **Link outcome:** absorbed in 10 / 10 worlds; fitted core share on the planted pairs 0.000 vs planted 0.229.
(2) **Seesaw:** β author×article on planted pairs 0.871 [0.846, 0.880] (no-link 1.174 [1.139, 1.222]); β author×affiliation
1.131 [1.110, 1.188] (no-link 0.977 [0.963, 0.995]); cell author×article → author×affiliation, both planted pairs: above
the line with a positive score in 10 / 10 worlds (medians 0.088 and 0.148; no-link medians −0.124 / −0.221, lines −0.073 /
−0.177). Other pairs in link worlds: 20 of 400 cell-worlds above the line (16 positive), expected ≈ 36. Author bridges: the
author×article cells exceed their lines in 7 / 10 (m 0.25) and 10 / 10 (m 0.5) worlds but never with a positive score
(author×article β on planted pairs 1.135 / 1.103, no relation over-reconstructed). Organisation bridges: weak opposite seesaw
author×affiliation → author×article in 1–3 / 10 worlds (author×affiliation β 0.958 / 0.962 vs 0.977).
(3) **Bridge detection** (AP within tie-count bands, chance 0.10; median [range] over 10 worlds): authors 0.250 [0.169,
0.262] / 0.443 [0.274, 0.484]; organisations 0.204 [0.124, 0.229] / 0.375 [0.215, 0.472] (m 0.25 / 0.5). Approach 2 for
comparison (RL-521): articles 0.723 / 0.971, organisations 0.320 / 0.570. Author bridges: 490 of 649 have 2 ties. In no-link
worlds 21.5 % of unmixed authors already have fitted partner share ≥ 0.10.
(4) **False mixing under the link** (unmixed entities, link vs no-link world of the same seed): authors with fitted
partner share ≥ 0.10 0.437 vs 0.215, ≥ 0.25 0.290 vs 0.100; articles 0.018 vs 0.011. Bridges vs link-world unmixed
authors: AP 0.117 / 0.213 (vs no-link 0.254 / 0.461).
(5) **Homogeneity measurement:** organisations respond to the link (μ 0.204 vs 0.164, pure share 0.403 vs 0.491), barely
to bridges (μ 0.174–0.180); journals unchanged (μ 0.402–0.405).
Limits: one link relation at one strength; no worlds with bridges and a link; no author×affiliation link worlds (not
approved), so whether organisation bridges mimic such a link is untested; planted ties drawn independently (no clusters
of articles by authors with more than two articles). Interpretation for the owner; no decision.

### RL-536 — 2026-12-09 — Real author-facet K-4 fits vs the arm's 10 no-link worlds, seesaw per cell (saved measurements, no fits)
Owner: "yes, compare the real fits against these no-link worlds". Scratch `q536_real_a1.py` (not committed): real fits =
stage-2 approach-1 K-4 fits (10 hold-out groups × 5 seeds = 50; seesaw β from `fit/results/stage2/community_link_readings.json`);
no-link worlds = the 10 of stage `planted_bridges_a1` (β recomputed with `community_link_readings.unit_planted`). Per cell
(ordered relation pair × dimension pair; 60 cells): T = median over the 50 real fits, empirical p = (1 + #worlds ≥ T) / 11
(smallest attainable 0.091; Bonferroni over 60 cells unreachable with 10 worlds). Data sources: real fits vs planted
worlds; the finding concerns our data (author-facet approach, K 4, these dimensions) and the adequacy of these worlds.
(1) 17 of 60 cells have T above all 10 worlds (p 0.091). Most have a negative real score (no seesaw shape): they reflect a
relation-wide mismatch — the worlds' refits over-reconstruct author×article between every dimension pair (β medians 1.12–1.22)
while the real fits reconstruct it at 0.96–1.11 ({0,1} 1.100, {0,2} 0.964, {0,3} 0.993, {1,2} 1.107, {1,3} 1.050, {2,3}
0.997). The no-link description fails as the whole truth for author×article as a relation, not at one pair.
(2) Seesaw shape (positive score) in the real fits: author×article → author×affiliation {0,2} median +0.033 (positive in
72 % of fits; β 0.964 / 1.058 vs worlds 1.129 / 0.987; worlds' median −0.129, max −0.100); {0,3} +0.007 (56 %; β 0.993 /
1.129); child×article → author×article and → parent×child {0,1} +0.024 (100 %; world max 0.021; child×article β 0.976 vs
0.985). For scale: the planted author×article link at ρ 0.3 gave +0.088 / +0.148 (RL-535).
(3) Family-wise (maximum over cells): real largest cell median 0.033; every world's largest cell ≥ it (world maxima
median 0.063, max 0.102) → no family-wise signal on raw scores. Scaled per cell by the other worlds' upper spread: {0,2}
5.75, exceeded by 2 of 10 world maxima (resolution too coarse to read).
Interpretation (assistant; no decision): no clear sign of an absorbed community link in the author-facet fits; a weak
seesaw shape between dimensions 0 and 2 (author×article under-, author×affiliation over-reconstructed), on a yardstick that
does not reproduce the real author×article relation. Candidate cause, untested: planted ties are drawn independently,
whereas real authors' ties cluster (co-author groups, authors with more than two articles). Options for the owner (not
started): check that cause on saved fits (fitted partner shares of authors, real vs worlds, by tie count); a comparison
not affected by a relation-wide offset (new measure, needs approval); more no-link worlds (fits).

### RL-537 — 2026-12-09 — Why the author-facet no-link worlds miss the real author×article relation: entity memberships, source real fit vs world refit (saved fits, no new fits)
Owner: "yes, run the first check on saved fits". Scratch `q537_author_mixing.py` (not committed). Each of the 10 no-link
worlds of stage `planted_bridges_a1` is generated from one real author-facet K-4 fit (its truth, core diagonal). Per
entity: weighted membership share on its main dimension in the source real fit vs in the refit of the world's data (same
entity; refit dimensions matched per facet), by tie count in the trial data (all relations). Median [range] over the 10
worlds. Data sources: real fits vs planted worlds (built from them); the finding concerns the worlds' adequacy as a
reference for our data. Measures: share of entities with main share < 0.9 (the "unmixed" threshold of the planted
measurements); share whose main dimension is the same in refit and source fit.
Authors (10,052; tie count 1: 561, 2: 6,905, 3–5: 2,444, 6–20: 142): main share < 0.9 — source fit vs refit: 1 tie 0.078
[0.068, 0.098] vs 0.453 [0.440, 0.460]; 2 ties 0.286 [0.273, 0.295] vs 0.393 [0.384, 0.454]; 3–5 0.393 vs 0.398; 6–20 0.500
vs 0.454. Same main dimension: 0.650 / 0.737 / 0.766 / 0.792. Articles (all ≥ 3 ties; 6–20: 754, 21+: 1,374): mixed 0.196
vs 0.192 and 0.255 vs 0.183; same main 0.954 / 0.969. Organisations: 1 tie (936) mixed 0.169 vs 0.487, same main 0.510;
2 ties 0.199 vs 0.339, 0.605; 3–5 0.168 vs 0.221, 0.761; 6+ refit not more mixed.
Interpretation (assistant; no decision): confirmed in part — in the worlds, authors (and organisations) with one or two
ties come out of the refit markedly more mixed than in the real fit they were generated from, and a quarter to a third of
them change main dimension; articles do not. 7,466 of 10,052 authors have one or two ties, so the refits' author
memberships, and with them the between-dimension author×article reconstruction (β 1.12–1.22, RL-536), differ from the real
fits'. Consistent with the candidate cause (worlds redraw each author's ties independently from the memberships, so the
real clustering of an author's articles is lost), not proof of it. Consequences: these worlds are not an adequate
reference for seesaw cells involving author×article (RL-536 cells not read as evidence about our data); the bridge
detection rates for authors and organisations (RL-535) are measured against a noisier baseline than the real fits show.

### RL-538 — 2026-12-09 — Research-level summary of the community-link vs mixed-membership results; what clustering-preserving no-link worlds would add (no computation)
Owner: "Do answer this question I need to better understand what the current results mean on the level of our research.
And results we could obtain by running the fits you propose would add? … Ideally with the instruments allowing us to
estimate the uncertainty we have because of the seesaw for the leaf facets and restore the "true" membership and links for
the non-leaf facets." Reply (ROLLING_NOTES "Latest output", Tables 1–3) states:
* single-relation facets have no seesaw. A community link and mixed memberships give identical reconstructions there
  (worked K-2 example: core matrix with Z_12 = 0.3 ≡ identity core with journal loadings Zv). This is an identification
  limit, reported as the admissible-link range (term 12); it is distinct from estimation uncertainty (stage-4 seeds);
* no established community link in the real fits; article×article {1, 2} exploratory; author-facet cells cannot be
  interpreted (RL-537);
* clustering-preserving no-link worlds would give a valid yardstick and false-mixing rates per tie-count band. They would
  not restore memberships or links;
* a cheaper first step was offered: the RL-537 check on the article×article approach's planted worlds (saved fits);
* restoration instrument (proposal 2 + moving the unsupported share into the core matrix, or a mixedness penalty; planted
  calibration) is PROPOSED, not decided, and needs owner approval as a new measurement.

### RL-539 — 2026-12-09 — Section-by-section review of RL-538, part 0 (language): under-/over-reconstructed decided; β attribution and λ_max explained (no computation)
Owner: "I think instead of rebuild, udnerrebuild, overrebuild we can use underreconstructed or overreconstructed" →
**decided:** "under-reconstructed" / "over-reconstructed" (β = reconstructed ÷ data; < 1 / > 1); SESSION_PROTOCOL §L item 5
and GLOSSARY terms 9–10 updated. Proposed, not decided: β renamed "pair reconstruction ratio"; rewrite of the remaining
"rebuild" uses in older records (awaiting owner). Explained (ROLLING_NOTES "Latest output (2)"): D_r[k, l] / D_r[l, k]
= row facet on k × column facet on l and the reverse, membership-weighted attribution after the fit (K-2 worked example,
β 1.04); why the exact core-matrix split cannot show absorbed links under a diagonal core; λ_max and link-compatible share
at model and research level (worked example: 20 journals × 8 tie cells, 16 pure, μ 0.075 → λ_max 0.062, share 0.83;
exact binomial, scratch). **Correction to RL-538 reply:** the leaf-facet range is "0 to the link-compatible share of the
cross-dimension tie cells", not "0 to λ_max of the between-community tie weight". Owner endorsed the identification vs
estimation distinction (0d); GLOSSARY entry offered, citation check first.

### RL-540 — 2026-12-10 — Part 0 follow-up: "community pair reconstruction ratio" decided; β restated as a membership-weighted ratio; why community pairs (no computation)
Owner: "I'd use community pair reconstruction ratio" → **decided** (GLOSSARY term 9 renamed). Owner challenged "the model
putting tie weight between communities" (data cells are entity ties; community links live in Z). Reply (ROLLING_NOTES
"Latest output (3)"): agreed that the data hold no community split; the reconstruction has an exact model split
x̂_ij = Σ_kl U_ik Z_kl V_jl, empty for k ≠ l under a diagonal core and not used by β; β restated without attribution as
Σ x̂ w ÷ Σ x w with w_ij{k, l} = p_ik q_jl + p_il q_jk (worked example β 1.04 unchanged); the product weight = probability
of drawing {k, l} from the two ends' profiles independently, cf. MMSB (Airoldi, Blei, Fienberg & Xing 2008, JMLR 9:
1981–2014, checked on jmlr.org), which also multiplies by the block-pair probability; ours omits the core matrix by design.
**Proposed (owner decides):** rename GLOSSARY term 6 "between-community tie weight" → "membership-weighted sum of relation
r's values on community pair {k, l}". Why pairs: a community link is one off-diagonal core cell (no higher-order terms in
a matrix tri-factorisation); relation-level and per-community measures dilute or cancel; cost = multiple comparisons;
r vs r′ because memberships are shared across relations.

### RL-541 — 2026-12-10 — Part 0 follow-up 2: GLOSSARY term 6 renamed; "rebuild" rewritten in older records; values belong to relational matrices; w_ij and coarser measures explained (no computation)
Owner: "I approve the renaming and rewriting. But I'd me more careful. Relation does not have any values. values belong to
relational matrices whcih we use to represent relations." **Done:** GLOSSARY term 6 → "membership-weighted sum for
community pair (k, l)" (formerly "between-community tie weight"; definition rewritten: values of X_r / X̂_r, weight w,
weights of a cell sum to 1, no core matrix or data in the weight); terms 8 and 10 reworded; historical definitions
(RL-504, design doc) renamed with a "formerly" note. "Rebuild" in the reconstruction sense → "reconstruct" (scoped
line lists; data/file rebuilds untouched; owner quotes and RL-539/540 kept): RUN_LOG 33 lines, design doc 17, explained
13, GLOSSARY 9, triangulation 8, ROLLING_NOTES 5, start tests 4, protocol 1. SESSION_PROTOCOL §L item 5: values belong to
relational matrices (owner's words). Not swept (offered): "relation r's data / reconstruction of relation r" shorthands.
Explained (ROLLING_NOTES "Latest output (4)"): w_ij{k, l} at model level (post-fit, from factor matrices and column
weights; selects the cells where a link term U_ik Z_kl V_jl would put reconstructed values) and research level; coarser
measures = soft closure ratio (weight 1 − C_ij = Σ_{k≠l} w) and a per-community form (not existing; needs approval);
on our data article×article soft closure 1.060 hides {1, 2} at β 0.81 (RL-504); closed testing (Marcus, Peritz & Gabriel
1976, Biometrika 63: 655–660, checked) combines coarse and pair hypotheses; world-count floor p 0.091 unchanged.

### RL-542 — 2026-12-10 — "Relation r" shorthand rewritten; main community in term 12 questioned; soft alternatives proposed (no computation)
Owner: "yes, rewrite the shorthand too" → done (~30 places: "under-/over-reconstructed in X_r / X_r′", "reconstructed
relational matrix X̂_r", "the loss on each relational matrix", "loss cells Ω_r of relational matrix X_r", etc., in GLOSSARY,
RUN_LOG, design doc, FINDINGS, triangulation record, explanation file; "relation r's data matrix X_r", "relation weight
w_r", a quoted review claim and the wording discussions kept). Owner on 0c: sceptical of term 12's use of the main
community instead of the weighted profiles; "if there are strong reasons … you are free to justify it". Reply (ROLLING_NOTES
"Latest output (5)"): the soft closure ratio uses full profiles (its weakness was pooling pairs); E10's example shows the
argmax fragility (hard 0.60 → 0.90 vs soft 0.79 → 0.83); term 12 uses argmax on the partners (partner community, main
partner community), not the facet's own profile (deliberately: that profile is the unidentified part); no strong reasons —
convenience only (exact Poisson-binomial reference); it discards partner profiles and breaks the "argmax only as a label
beside a soft measure" rule. **Proposed (not decided; new measurements need owner approval):** option A, soft homogeneity
(partner profile m_j, spread vs redraw within the block); option B, held-out comparison of two descriptions of one
relational matrix with partners' profiles fixed — journals in K blocks (stochastic blockmodel form, Holland, Laskey &
Leinhardt 1983, Social Networks 5: 109–137, checked) vs individual journal distributions; side-fit hold-outs (article×
journal has no hidden cells since 2026-10-29). Recommended: B as instrument, A beside it, λ_max for comparison; first step
on saved K-4 fits (scratch) if approved. Identification limit unchanged.

### RL-543 — 2026-12-10 — Soft measurements for single-relation facets (options A and B of RL-542) on the saved K-4 fits
Owner: "yes, run options A and B on the saved fits". New `fit/soft_single_relation.py` → `fit/results/stage2/
soft_single_relation.json` (100 stage-2 K-4 fits, 2 approaches × 10 groups × 5 seeds; 30 s, incline33; counts only).
Partners' weighted profiles only (no argmax partner labels; the facet's own profile unused); tie cells counted.
(A) soft spread ratio = spread of entities' partner profiles m_j ÷ mean over 100 redraws from the block's pooled tie
cells (re-grouped by largest share of m_j). (B) 5-fold held-out log-likelihood per hidden tie cell of three descriptions
with partners' profiles fixed: pooled, K blocks (stochastic blockmodel form), individual (Dirichlet pseudo-count α 0.5 /
1 / 5). Results (mean ± SE over groups; seed SD in ROLLING_NOTES "Latest output (6)", Tables 1–3): A — journals 1.71 /
2.10 / 2.42 (n_min 2 / 5 / 10; article×article approach), 1.66 / 2.05 / 2.38 (author-facet approach); organisations
1.25 / 1.37 / 1.58 (article×affiliation), 2.25 / 3.10 / 4.26 (author×affiliation); p < 0.01 in every fit; close to the
term-12 φ ratios. B — individual − blocks: journals +0.059 ± 0.001 / +0.052 ± 0.002 at α 1 (positive at every α; 55–65 %
of blocks − pooled 0.103 / 0.082; mainly journals with ≥ 10 tie cells); organisations article×affiliation −0.046 to +0.009
(α-dependent, ≈ 0); organisations author×affiliation +0.095 / +0.054 / −0.136 (α 0.5 / 1 / 5): ≥ 10 tie cells +0.167
(α 1), 2–4 tie cells −0.137. Interpretation (data source: real fits; method uncalibrated): journals and large organisations
(author-facet approach) are not described by "pure entities + community links" alone — mixed memberships are needed; a
link in addition is not excluded; small organisations undecided; identification limit unchanged. Caveats: no planted
calibration; leakage (partners' profiles from main fits that saw these tie cells and describe the facets as mixed); tie
cells counted. Offered next: calibration on saved planted worlds (RL-503 off-diagonal, planted bridges both approaches).

### RL-544 — 2026-12-10 — Calibration of the soft measurements (options A and B) on planted worlds and a blocks null
Owner: "yes, calibrate A and B on the planted worlds". New `fit/soft_single_relation_calibration.py` → `fit/results/
planted_offdiag/soft_single_relation_calibration.json` (≈10 min, incline33, 16 workers; saved fits only). (1) 320 planted
fits (all converged), regenerated exactly (make_world): approach 2 fitted / synthetic truth × no link / article×journal /
article×affiliation link ρ 0.1 / 0.3 / 0.6 (production start, density × 1), journal and organisation bridges m 0.25 / 0.5;
approach 1 no-link, author and organisation bridges, author×article link ρ 0.3 (control). A and B with fitted and with
true partner profiles; true mixing and link share beside. (2) Blocks null: per real fit (one per hold-out group) the
blocks description fitted, entities' tie cells redrawn from their most probable block (20 redraws; 5 inside every
planted world), B re-run. Results (ROLLING_NOTES "Latest output (7)", Tables 1–3): under the blocks null "individual −
blocks" is negative and α-dependent (α 1: −0.049 to −0.057), so B is read as excess over the null; real excess (α 1)
journals +0.108 / +0.105, organisations +0.050 (article×affiliation) / +0.111 (author×affiliation), above every null redraw
at every α → **RL-543 corrected**: organisations (article×article approach) not inconclusive; author×affiliation sign no
longer α-dependent; exception: author×affiliation organisations with 2–4 tie cells below the null (−0.050). Leakage small
(fitted vs true profiles: B excess 0.171 / 0.152 journals, 0.114 / 0.108 organisations, 0.083 / 0.117 author×affiliation).
Both measures fall with link strength (journals B excess 0.171 / 0.140 / 0.103 / 0.055 at ρ 0 / 0.1 / 0.3 / 0.6; A 2.17 →
1.48) and stay > 0 while mixed entities exist (19–52 % mixed in every truth); other-matrix links and the author×article
link leave them unchanged; 10 % planted bridges not detected. Real journals (1.71 / 0.108) and article×affiliation
organisations (1.25 / 0.050) lie below the fits' own no-link worlds, near ρ 0.3 (as the φ ratio in RL-504): consistent
with a community link in addition to mixed memberships, not evidence for one (level depends on mixing and link; worlds
take mixing from the same fits; independent tie draws). author×affiliation organisations more heterogeneous than their
no-link worlds (2.25 / 0.111 vs 1.83 / 0.083). Proposed (not decided): stage-3 reporting for single-relation facets = B
excess over the blocks null + A + position against ρ worlds; λ_max dropped.

### RL-545 — 2026-12-10 — Wording rule "cell" vs "seesaw comparison" approved (owner); circularity question on the order of the section-2 review (no computation)
Owner, on the reply proposing an order for the section-2 points of RL-538 and clarifying "cells" (three meanings: cell
of a relational matrix X_r; core-matrix cell Z^(r)_kl; one combination of an ordered pair of relational matrices × an
unordered community pair, i.e. the 84 / 60 tested combinations in the article×article / author-facet approach): "2.general 1 I approve the proposed
concepts." → **Decided:** "cell" only for matrix entries with the matrix named; the third meaning is a "seesaw comparison
(X_r → X_r′, {k, l})"; "84 comparisons" / "60 comparisons" (SESSION_PROTOCOL §L item 5). New text only; older records
unchanged. Owner then asked whether the order is circular: can the answer to 2.1 (pairs vs all communities at once) depend
on the measures and their yardstick (2.general2, 2.3, 2.6), and can those depend on the answer to 2.1? Reply (ROLLING_NOTES
"Latest output (9)"): split 2.1 into a model-level part (from U Z^(r) V^T alone, no data, no measures) and an empirical
part (needs validated measures); the measures depend on the model-level part (whether absorbed links k–m and l–m leak
weight into the comparisons for {k, l}; which link configurations the planted worlds must contain); the circle is broken
by planted worlds with known truth, except where worlds take their truth from real fits. Proposed new order (not decided).

### RL-546 — 2026-12-10 — Model level of point 2.1: joint core, absorbability of link configurations, leakage between community pairs (constructed worlds, no real data)
Owner: "yes, go ahead with 2.1 at the model level" (order approved: 2.1 model level → theory → 2.general2 + yardstick →
2.3 + 2.6 → 2.1 in our data → RL-544 proposal). `fit/model_level_joint_links.py` (≈6 min, incline, noise-free constructed
worlds, K 3, communities k, l, m, 20 pure entities per community per facet, optionally 5 entities 0.5/0.5 per community
pair; Adam with clamping, diagonal cores, 6 starts; columns matched to the truth by Hungarian assignment; β and seesaw as in
`community_link_readings.py`, attributed tie count ≥ 10, diagonal of same-facet matrices masked) →
`fit/results/model_level/joint_links_{pure,mixed}.json`. (1) Same-facet matrix X = U Z U^T, diagonal-core fit residual
(share of squared norm): one link k–m 0.8 (condition 0.64) 9e-14; k–m + l–m 0.3 (0.18) 5e-22; 0.6 (0.72) 1e-11; 0.8 (1.28;
smallest eigenvalue of Z −0.131) **0.0031**; closed triangle 0.8 (eigenvalue 0.2) 3e-9. Condition with Z_kl = 0:
Z_km²/(Z_kk Z_mm) + Z_lm²/(Z_ll Z_mm) ≤ 1 (determinant of the 3 × 3 core). (2) Seesaw (X1 under, X2 over) with mixed
entities, scores {k,m} / {l,m} / {k,l}: same-facet design (X1 = A×A with links, X2 = A×C): none 0 / 0 / 0; k–m 0.3 0.085 /
0.016 / 0.016, 0.6 0.091 / 0.023 / 0.023; k–m + l–m 0.3 0.086 / 0.086 / 0.015, 0.6 0.090 / 0.090 / −0.012; closed 0.3 0.089
all, 0.6 0.101 all. Two-facet design (X1 = A×B with links, X2 = A×C, X3 = B×D): k–m 0.3 0.153 / 0.029 / 0.029, 0.6 0.167 /
0.043 / 0.043; k–m + l–m 0.3 0.157 / 0.157 / 0.069, 0.6 0.172 / 0.172 / 0.082; closed 0.3 0.160 all, 0.6 0.184 all (first
fit a poor local solution, loss 0.297 → 0.150 with 3 × 8 starts). Pure entities only: {k,l} has < 10 attributed ties in
X2 → no score (no visible leakage). No-link scores ≤ 1e-15. Magnitudes not comparable to real fits (size, density,
noise-free); ratios: leaked / linked 0.19–0.26 (single link), 0.17 / ≤ 0 (open, same-facet), 0.44–0.48 (open, two-facet).
Reply: ROLLING_NOTES "Latest output (10)". Proposed (not decided): name "relative link strength" Z_kl/√(Z_kk Z_ll); compare
each pair's seesaw score with the pairs sharing one of its communities; planted worlds with open and closed configurations.
*[2026-12-10, RL-547: corrections — section 2 of the reply: "S must be non-negative" → U S ≥ 0 required (S ≥ 0 sufficient, necessary when every community has a pure entity); "a link can be moved into the loadings" holds always only for two-facet matrices; "the data cannot choose oblique vs orthogonal" holds for exploratory, not confirmatory, factor analysis; "adding the k–l link makes absorption possible again" shown only at equal strengths 0.8. Relative link strength Z_kl/√(Z_kk Z_ll) is scale-free only for same-facet matrices.]*

### RL-547 — 2026-12-10 — Checks of the RL-546 maths (numerical + SymPy) and corrections; owner's clarification questions (no fits)
Owner: "1. How confident are you in the accuracy and correctness of your maths in 2 and 3? 2. … "absorption is possible
only if Z is positive semidefinite." Do you mean the possibility of absorbtion mechanism under these conditions or that it
can both exist and be observed …? Also what do you mean by semidefinite here? 3. … link score vs leak score. If you think
these new concepts/measures should be introduced, then they should be properly discussed and deined. Moreover, I think we
first need to define what a leak is. … 4. the concept of relative link strength sounds nice, but how confident are you in
maths/chain of logical claims behind it? Maybe we could check it using one of the cheking mechanisms we have previously
discussed?" (point 5 empty). Checks (SESSION_PROTOCOL §L 7a order; `fit/model_level_checks_rl547.py`, seconds):
determinant of the 3 × 3 core with Z_kl = 0 = abc − a y² − b x² (SymPy ✓); condition x²/(ac) + y²/(bc) ≤ 1 vs smallest
eigenvalue on 200,000 random cores: agree 200,000/200,000; explicit non-negative S with S Sᵀ = Z for the open
configuration whenever the condition holds (SymPy ✓ → necessary and sufficient there, K 3); U Z Uᵀ positive semidefinite
⇔ symmetric part of Z positive semidefinite for full-column-rank U ≥ 0: 3,000/3,000 random cases; factor-analysis bound
ρ_kl ≥ ρ_km ρ_lm − √((1−ρ_km²)(1−ρ_lm²)) (SymPy ✓; 0.28 at 0.8 / 0.8); relative link strength invariant under column
rescaling for same-facet matrices (SymPy ✓) but **not** for two-facet matrices (changes by √(c_l d_k / (c_k d_l)));
there the geometric mean √(Z_kl Z_lk / (Z_kk Z_ll)) is invariant (SymPy ✓). Corrections recorded at RL-546. Not
proven: masked diagonal (numerical support only, RL-546 Table 2); closed triangle in general. Lean / triangulation not
proposed (standard linear algebra). "Leak/leakage", "open/closed configuration" were used without definition →
withdrawn pending approval; proposed definitions in ROLLING_NOTES "Latest output (11)".

### RL-548 — 2026-12-10 — Relative link strength approved; "open / closed community triad" (owner's wording); the spillover cell made concrete; ex-ante knowledge and external validity (no fits)
Owner: "1. in explaining the leakage, which cell in which matrix did you mean … 2. … [w_ij{k,l}] is useful only if we know
ex-ante whether there is a link between 2 communities. However, we do not have a guarantee that fits will have such data
while planted worlds results … have limited external validity. Proposed concepts … 1. relative link strength: approve.
2. I would use network science language and use open/closed community triads. It does not imply that what applies for
triads applies for communities. Just is shorter to say than configuration. 3. the (miss)atribution spillover should be
elaborated more … The spillover ratio also requires elaboration." → **Decided:** GLOSSARY 22 relative link strength
(same-facet and two-facet forms of RL-547), GLOSSARY 23 open / closed community triad. Attribution spillover and spillover
ratio NOT approved; elaboration deferred until points 1–2 agreed (owner: "You can address them in separate reply after
we are on the same page about points 1 and 2"). Point 1, constructed two-facet design (RL-546), k–m link ρ 0.3, mixed
truth, diagonal cores (loss 0.0179): fitted profiles — pure-k and pure-m entities of A and B get 0.089 of the other
community; cell of X1 between an A entity truly 0.5 k / 0.5 l (fitted 0.478 / 0.475 / 0.047) and a B entity truly pure m
(fitted 0.089 / 0 / 0.911): observed 0.0036 (0 without the link), reconstructed 0.0024 (0.66); X3 cell of that B entity
with a pure-k D entity: observed 0, reconstructed 0.0025. Weights of the X1 cell: {k,m} 0.440, {l,m} 0.433, {k,l} 0.042,
{k,k} 0.043, {m,m} 0.043. **Correction of RL-547's worked example:** 0.23 / 0.115 came from the exact one-matrix
absorption formula, not from the fit (fit: 0.089 / 0.042), and this cell's main spillover goes to {l,m}. Point 2: β,
seesaw and weights need no knowledge of links; interpreting a score as a link in a pair, and calling a score spillover,
do — via planted worlds (limited external validity, cf. RL-537) or model-level results; a truth-free description of how
pairs share cells' attribution on real fits offered as a possible new measure (not proposed formally yet).

### RL-549 — 2026-12-10 — Owner's questions A1–A4 (two-facet design, how links are imposed, the non-negativity claim, attribution) and B (can planted worlds be judged?) (no fits)
Owner: "A. 1. what do you mean by a 2-facet design? 2. how is the link between communities imposed? … 3. … have you
mathematically checked your claim that in cases with non-leaf facets we can identify the seesaw effect/absorption becuae
otherwise some of values would have violate the non-negativity requirement … 4. … what do you mean by attribution, how do
we estimate it and what do you mean by within k and within m? B. … It is important to distinguish what we need for
toncinuing this article from an independent research on the seesaw, leakage, etc. mechanisms. A more inmportant question
is whether we or the literature has any tools for estimating the quality of the planted worlds. If we cannot reliably say
how good are our planted worlds, we can say very little about the measures based on them".
* A1: same-facet design X1 = A×A + X2 = A×C; two-facet design X1 = A×B + X2 = A×C + X3 = B×D (RL-546; K 3, 20 pure per
  community per facet, mixed truth +5 per pair at 0.5/0.5, noise-free).
* A2: links imposed through data construction (true core with Z_km = Z_mk = ρ), never by seeding the fitted core; RL-546
  fits forced diagonal cores (results = what absorption does to β/seesaw, not whether a free-core fit absorbs). Production
  planted worlds: true core cell with block weight ρ√(block kk · block ll), Poisson counts, free fitted cores.
  Correction: model_level_joint_links.py header said exp1 also fits a free core; it does not (comment fixed).
* A3: E15's claim had been checked only on a K-2 example (RL-519) and the common-mixing exception (1e-16). Proof now
  (GLOSSARY E15 note): pure entities in every community of A and C + diagonal positive core of X_r′ ⇒ S monomial
  (Berman & Plemmons 1994 p. 2; Plemmons & Cline 1972, Proc. AMS). Checks: 147,425 random non-negative invertible
  matrices K 2–5, inverse ≥ 0 ⇔ monomial, 0 disagreements; SymPy K 2 inverse; model level: two-facet k–m ρ 0.3 loss
  0.0179 > 0. Script fit/model_level_checks_rl549.py. Not covered: no pure entities; X_r′ with own links; size of the
  cost; choice / detectability. Lean offered, not recommended.
* A4: attribution = membership-weighted weights w{k,l} = p_ik q_jl + p_il q_jk, w{k,k} = p_ik q_jk (sum 1 per cell);
  computed, not estimated; not the model's own split (GLOSSARY 6). Worked arithmetic for the RL-548 cell.
* B: literature checked (years verified): Gelman, Meng & Stern 1996 (posterior predictive checks); Hunter, Goodreau &
  Handcock 2008 (network GOF by simulation); Vaughan et al. 2009 / Franklin et al. 2014 (plasmode); Snoke et al. 2018
  (general vs specific utility); Morris, White & Crowther 2019 (ADEMP); Peel, Larremore & Clauset 2017 (planted vs
  real ground truth). None certifies a world; they refute in stated respects or show robustness across mechanisms.
  Own record: RL-537 refuted a world feature; RL-503 article×article ρ 0.3 recovery fitted 0.15 ± 0.09 vs synthetic
  0.84 ± 0.07 (difference 0.69, SE 0.11). Proposed (NOT decided): (1) observable checks of fitted-truth worlds vs real
  data (ties per entity per matrix, single-matrix share, density); (2) real β/seesaw against the no-link worlds' range;
  (3) reporting rule: link claims only where fitted- and synthetic-truth worlds agree and check 1 passes, stated
  conditionally.

### RL-550 — 2026-12-10 — Notation rules (two-facet default; r1, r2); proof check status of the E15 corollary; pure-entity count (proposal); research-level value of planted worlds (no fits)
Owner: "A1. I propose presuming a 2-facet matrix as a default matrix … A3.1 … better to have rsubscript1 and rsubscript2,
etc. instead of r and r' … A3.2 have you checked your proof anywhere? A3.3 can we check in the fit whether we have
communities with pire entities? … consider on the research level what is the added value of planted worlds and/including
the no link worlds tests regarding the seesaw/absorbtion etc mechanisms? Because as far as I understand using them relies
on assumptions that our planted workds are sufficiently good, which we apparently cannot measure."
* **Owner's rules recorded** (SESSION_PROTOCOL §L 5, GLOSSARY notation note): relational matrix = two facets by default;
  "same-facet relational matrix" otherwise; X_{r1}, X_{r2}; prime only for changed versions.
* A3.2: lemma = literature + numerical + SymPy (citation verified via secondary source and the 1972 abstract, book page not
  read); corollary steps checked by nothing but my derivation. Gap found on re-reading: U_A′ = U_A S was assumed; it
  follows from rank K of X̂_{r2} (column spaces equal), now stated. "Pure" is exact zeros; fits clamp at 1e-7, so on real
  fits the result holds only approximately. Correction: RL-549 said Lean not needed; by §L 7a (central, unpublished,
  purely mathematical) the corollary qualifies. Lean formalisation offered, awaiting owner.
* A3.3: count per facet and community of entities with weighted share ≥ cutoff (e.g. 0.99) on saved fits — new measure,
  proposed, not approved.
* Planted worlds, research level: uses that need no realism — code check; demonstrating a failure (RL-503: no recovery at
  article×article ρ 0.1, none in single-relation facets); direction of effects across world types. Uses that need
  realism — power, no-link null, interpreting real scores. No-link fitted-truth worlds inherit the real fit's (possibly
  absorbed) memberships → null biased towards "no difference"; world type changed recovery by 0.69 (≈ 6 SE, RL-503).
  Proposed (NOT decided): (1) noise yardstick from real-data refits (starts + article resampling, needs fits); (2) claims
  about our data only if they hold across the family of world types not ruled out; article framing: β / seesaw as
  descriptions, planted worlds for failure demonstration and direction, no-link worlds no longer the null.

### RL-551 — 2026-12-10 — Lean proof of the E15 core step; literature (NMF uniqueness); refits and resampling withdrawn; kinds of link claim (no fits)
Owner: "A3.2 check Mathlib first and try the Lean proof … A3.3.1 Why do we need refits on real data, given we have multiple
seeds and may have even more for stage 3? A3.3.2 I also advise against sampling because in relational data it will greatly
distort what we have. A3.3.3 Please elaborate on this line: Link claims are made only if they hold across the family of
worlds … what kind of link claims do you bear in mind?"; then "please check the literature. Maybe someone already made such
claims/prooven them".
* Mathlib: no monomial-inverse lemma. Proven (fit/lean/AnchorsStayPure.lean; Lean v4.37.0-rc2, Mathlib per lean_pilot;
  minimal imports, LEAN_PATH direct — `import Mathlib` via lake timed out at 25 min on NFS): row_at_most_one,
  rows_distinct_columns, anchors_stay_pure (rank-free: equation read at pure-entity cells, S M = diag(e)). #print axioms:
  propext, Classical.choice, Quot.sound only; no sorry. Final combinatorial step not formalised (offered).
* Literature (abstract/secondary level): monomial lemma Berman & Plemmons 1994 / Plemmons & Cline 1972; NMF uniqueness with
  both factors separable / sufficiently scattered — Donoho & Stodden 2003, Laurberg et al. 2008, Huang, Sidiropoulos & Swami
  2014, Fu, Huang, Sidiropoulos & Ma 2019 (review) — pins the whole U_A (stronger than our anchors result); tri-factorisation
  identifiability Saha, Barbarino & Gillis 2025 (arXiv); MMSB pure nodes Mao, Sarkar & Chakrabarti 2021 (JASA 116).
  Ours: only the collective-NMTF application; not claimed as new.
* Refits withdrawn: stage-2 K-4 already 10 hold-out groups × 5 seeds = 50 fits per approach with seesaw scores; stage 4 100
  seeds. Resampling withdrawn on the owner's advice. Framing (a) limitation vs (b) data set as population: owner's choice.
* Link claims: no-link worlds as defeaters (need possibility, not realism); kinds: existence per comparison (3 steps:
  stable over the 50 fits; not defeated by any world type passing observable checks, incl. spillover worlds; reproducible
  with a link, else "unexplained"); absence never (detection limit only); pattern; strength (not from diagonal cores);
  spillover only as defeater. {1,2}: real median 0.071 vs fitted-truth no-link max 0.065 (RL-513), family-wise p 0.16 /
  0.77 (RL-527) — candidate. Proposals, not decided.

### RL-552 — 2026-12-10 — No further Lean for the final step; claims not covered by the literature; "defeater" wording withdrawn, discrimination wording proposed (no fits)
Owner: "1. do we need to formalize the remaining steps in lean, given the literature apparently already has it proven? Or
there remains some claims which should be proven as they are not covered by the ltierature? A3.3.3. The way you formulated
defeaters contains 'then the real score does not require a link' However, it does not state that it means that the real
fit does not contain a link. Also the term defeated seems to be inaccurate."
* Final step = two lines given pinned loadings: Z1′ = Λ_A⁻¹ Π_Aᵀ Z1 Π_B Λ_B⁻¹ (full column rank), a row of Z1 with Z_kk, Z_km > 0
  keeps two non-zero cells → no diagonal Z1′. No further Lean recommended; better: read the exact NMF-uniqueness theorem
  (Fu et al. 2019 review); our Lean anchors theorem already makes the chain independent of that reading.
* Not covered by the literature: (a) size of the absorption cost in approximate fits (what the seesaw measures);
  (b) near-pure entities (sufficiently scattered condition to be read); (c) same-facet PSD condition (standard algebra,
  checked RL-547); (d) properties of our own measures.
* Owner correct: a no-link world reproducing the score shows the score does not discriminate under that world type — not
  that the data lack a link; "defeater/defeated/established" withdrawn. Proposed (NOT approved): "reproducible without a
  link (under world type T)" (threshold to decide, e.g. ≥ 5 % of no-link fits at or above the real median) and
  "discriminates / does not discriminate between a link and no link"; outcomes per T: reproducible without a link /
  evidence for a link (conditional on T) / not explained; absence only as a detection limit.

### RL-553 — 2026-12-10 — Literature at theorem level: no contradiction; collective corollary not found in the literature (no fits)
Owner: "1. please proceed with the literature. If you think you need me to switch from opus 5.5 high to higher effort let
me know. 2. I suspect A3.3.3. can somewhat depend on whether your claims and chain of thoughts does not contradict the
literature. so we can revisit it once point 1 above is settled."
* Full texts read (arXiv HTML, scratch only): Fu, Huang, Sidiropoulos & Ma 2019 (Defs 1–3; Huang et al. 2014 theorem: both
  factors sufficiently scattered ⇒ any optimal / feasible exact NMF = truth·ΠD); Saha, Barbarino & Gillis 2025 (arXiv
  2505.12713: §4 order-2 nTD never identifiable, identity U1 G U2ᵀ = U1 I (U2 Gᵀ)ᵀ; Thm 4.1 unique among separable
  alternatives; Thm 4.2 min-|det G| with column sums 1; §2 separability ⇒ SSC; exact only, noise future work); Mao, Sarkar &
  Chakrabarti 2021 (arXiv 1709.00407, Thm 2.1, proof assumes alternative with pure nodes, rows summing to 1); arXiv
  2607.27507 (2026, sparsity, single real-valued matrices). No coupled / collective tri-factorisation identifiability found.
* Agreement: E13 = Saha §4; single-matrix uniqueness only for constrained alternatives (fits impose none → RL-503
  consistent); E15 pinning = Huang et al. 2014; last step two lines; collective corollary apparently new, short.
* Caveats: Huang et al. 2014 read via the review; Laurberg 2008 via summary; exact results only — size of the seesaw in
  approximate fits uncovered (open). Higher effort suggested only if that bound is attempted.
* A3.3.3 revisited: single-relation-facet pairs — non-discrimination holds in principle (theorem-backed); coupled pairs —
  discrimination possible in principle for exact fits; RL-552 proposals stand (not decided; threshold open).

### RL-554 — 2026-12-10 — Reference file for identifiability results; collective corollaries proven in Lean; "reach" withdrawn (= RL-528 empirical p) (no fits)
Owner: "1. … the new way to formulate the claims/theorems relying on the existing literature should be well documented on
git, including terms like separable or sufficiently scattered. 2. … some of propositions we use can be derived from what
is known in the ltierature but are not there. If so, I suppose we should have a proof. I also think that it should be
checked via lean, sympy or somehow else. 3. the reach is the new concept you have not introduced please elaborate on it
incuding the model and research levels".
* New `plans/ticket107_layer2/identifiability_results.md`: setting, literature terms, results R1–R9 with status
  (literature / derived / open), sources (theorem numbers, how read), proofs, checks, uncovered points; README pointer;
  GLOSSARY 24 (separable) and 25 (sufficiently scattered) as literature terms.
* Lean (fit/lean/AnchorsStayPure.lean): new `no_exact_absorption` (R5, two-facet collective corollary) and
  `no_exact_absorption_same_facet` (R6; off-diagonal cells only, masked diagonal irrelevant); with `anchors_stay_pure`,
  `row_at_most_one`, `rows_distinct_columns`: no sorry, axioms propext / Classical.choice / Quot.sound only. R7 (single
  same-facet, unmasked) SymPy + numerical (RL-547); R7′ (masked) open; size of the seesaw in approximate fits open.
* "Reach" = counting step of the decided per-comparison empirical p (RL-528), p_T(c) = (1 + #{w: s_w ≥ s_real})/(N + 1);
  model level: property of world type T + pipeline; resolution 1/(N+1); real median of 50 fits vs single world fits not
  like-for-like (likely conservative, not shown); single-relation facets non-discriminating by R1. Research level:
  small p = no-link T does not account for the score (RL-528 model-check reading), not evidence of a link; large p =
  reproducible without a link under T. Threshold α tied to point 2.6 (84 comparisons; RL-527 family-wise p 0.16 / 0.77).
  Proposed (NOT approved): "reach" withdrawn; reproducible without a link under T := p_T(c) ≥ α; discriminates /
  does not; constrained vs unconstrained alternative (wording).

### RL-555 — 2026-12-10 — Proof status of R4–R8; R7′ and the approximate bound not needed now (recommendation); seesaw vs absorption; reverse direction (memberships → link) proven impossible with pure entities (R10, Lean) (no fits)
Owner: "1.1 are R4-R8 alreade proven? 1.2 Do we need to prove R7 and The size of the seesaw in approximate fits? … If we
need it, then I think we should start with the proof. 2. … The seesaw imho presumes that the movement can be in both
directions … 2.1 how the concepts of seesaw and absorption are related? … 2.2 have we inspected whether we have in our
data/can have it/can mathemttically have the opposite "direction" (from factor matrices to the core tensor). So far I see
no harm in proposed concepts 2-4, but if you see a contradiction … we can revisit these concepts."
* **1.1:** R4–R6 written proofs + Lean; R7 written proof + SymPy (K 3 iff) + numerical; R8 SymPy identity. No Lean
  proposed for R7/R8 (standard algebra; R7 not our setting).
* **1.2 (recommendation, owner to decide):** R7′ not needed — article×article exists only in approach 2, where articles
  enter three other relational matrices, so R6 applies. Approximate-fit bound not started: no lower bound on the seesaw
  score can hold without extra assumptions (synthetic truth, child×article ρ 0.6: link not kept in the core, 0 of 10
  planted-pair scores toward parent×child above the no-link q95 (RL-504), communities lost, min matched cosine 0.24 vs
  0.76); a loss bound (quantitative R5) would rest on the same untestable truth assumptions as R5.
* **2.1:** absorption = interpretation (link → memberships); seesaw = measure/measurement whose two ends are two
  relational matrices; seesaw is a possible trace of absorption, neither implies the other.
* **2.2:** new **R10** (derived; Lean `no_exact_spurious_link`, axioms propext / Classical.choice / Quot.sound, no sorry;
  compiled 2 min): diagonal positive true core + pure entities in both facets ⇒ every exact non-negative alternative core
  has ≤ 1 non-zero cell per row and column (diagonal up to relabelling). Asymmetry from non-negativity: link → memberships
  multiplies by Z ≥ 0 (always allowed in one matrix); memberships → link needs an inverse with a negative cell (R9) unless
  memberships can be un-mixed. Worked K-2 example checked numerically (two mixed B-entities: link of relative strength 1/3
  exact; one pure B-entity added: one-directional link Z' = [[1, 1/4], [0, 3/4]] still exact; pure entities for both
  communities: none). Collective identity: un-mixing facet A (U_A = U_A0 M) puts M into every core of A at once. Fit
  evidence already in the record: RL-503 false detection 0.000 except start residue ≤ 0.04 in single-relation matrices and
  one dense world (child×article 0.34, community lost, loss +1.4–2.0 %); RL-513 real cores diagonal, 50 % starts close,
  random starts keep links at +25 / +35 loss; RL-512 off-diagonal gradients positive. Not inspected: whether real
  memberships could be un-mixed at equal loss (needs the near-pure entity count, A3.3, not approved).
* No tension with proposals 2–4 (RL-554). Proposed concepts (not approved): exchange between core and memberships;
  spurious community link; optional rename "seesaw" → "opposite-offset".
* Files: `plans/ticket107_layer2/identifiability_results.md` (R10, §4.5, §5 items 5–6), `fit/lean/AnchorsStayPure.lean`
  (copy of ~/lean_pilot/LeanPilot/AnchorsStayPure.lean), reply in ROLLING_NOTES "Latest output (19)".

### RL-556 — 2026-12-11 — Literature names for the RL-555 proposed concepts (no fits)
Owner: "as regards terminology question, does the literature already have any suitable names, so we wouldn't introduce
entities without necessity?" Read in full text (scratchpad, not committed): Kolda & Bader (2009), SIAM Review 51(3)
455–500, §4.3: Tucker models are not unique — "we can modify the core G without affecting the fit so long as we apply the
inverse modification to the factor matrices"; off-diagonal core elements = "interactions between … components".
Asparouhov & Muthén (2009), Structural Equation Modeling 16(3) 397–438, p. 398: "When nonzero cross-loadings are specified
as zero, the correlation between factor indicators representing different factors is forced to go through their main
factors only, usually leading to overestimated factor correlations" (factor model Σ = ΛΦΛᵀ + Ψ = same-facet form of ours:
cross-loadings ↔ mixed memberships, factor correlations ↔ community links). Seen in search results only (not read):
"rotational ambiguity" in multivariate curve resolution / NMF; "negative transfer" in collective matrix factorization
(Lan, Wang & Huan 2016, UAI). Recommendation (owner to decide): withdraw proposals 1–2 of RL-555 — use "rotational
ambiguity between the core and the factor matrices" (any invertible transformation, limited by non-negativity) and
"false detection" / "the memberships → link direction"; no literature name found for the seesaw measurement (closest:
negative transfer = an outcome, not the paired under/over pattern) → keep "seesaw" as defined; rename optional.

### RL-557 — 2026-12-11 — Terms decided: rotational ambiguity between the core and the factor matrices; false between-community link; seesaw name candidates (no fits)
Owner: "1. I approve your Withdraw proposal 1. proposal 2. for planted worlds, I think we better use false between-community
link 3. As regards the seesaw … I would consider a more standart naming involving uncertainty, or underidentifyability … You
do not need to replace the seesaw yet, you can just consider the best candidate(s)". **DECIDED:** GLOSSARY 26 (rotational
ambiguity between the core and the factor matrices; two directions) and 27 (false between-community link, planted worlds;
replaces "false detection" of RL-503). Clarified: the seesaw's two sides are two relational matrices for one community
pair (not two communities); community triads (GLOSSARY 23) concern R7, not the seesaw. Assessment: under-identifiability
is the wrong anchor (no seesaw where link and mixing are not identified, R1; a seesaw needs the coupled matrices that
identify the link, R5/R6); "uncertainty" collides with the seed/world yardstick. Candidates (bibliographic details and
abstracts checked by web search): cross-relation local misfit (SEM local fit / local misspecification: Saris, Satorra & van
der Veld 2009, SEM 16(4) 561–582; Thoemmes, Rosseel & Textor 2018, Psychological Methods 23(1) 27–41) — recommended;
opposite pair residuals; partial-identification trace (Manski 2003) — not recommended; negative transfer (Lan, Wang &
Huan 2016) — weak. Not adopted (owner: consider only). Reply: ROLLING_NOTES "Latest output (21)".

### RL-558 — 2026-12-11 — Why "rotational"; glossary entries need structure; draft structured entry for the seesaw (no computation)
Owner: "1. by the way why the ambiguity is rotational? 2. … glossary entries, including one on seesaw are often poorly
written and not properly structured. For example, I still lacked there a definition of seesaw. For it we need not only
mathematical notation but also an understanding of what is is on the model and research level. On the research level …
a. what is its class: … a property of sometinng (if a property them of what …) … b. what it means for our research (stages
3 and 4) and if needed stages before them (0-2)". (1) Historical name from factor analysis (Thurstone 1935, 1947: rotating
factor axes; orthogonal vs oblique); kept for any invertible change of axes; absorption is oblique (K-2 example: pure rows
→ (3/4, 1/4), (1/4, 3/4), angle 90° → 53°); with pure entities no rigid rotation other than relabelling keeps
non-negativity. Clarifying sentence added to GLOSSARY 26. (2) Diagnosis: term 10 mixes definition, history and dated
corrections; "seesaw" used in two senses (measured misfit pattern; the link/mixing ambiguity in the owner's RL-538
question). PROPOSED (not decided): an 11-field entry structure (status, plain definition, class, property of what, what it
is not, model level, made-up example, reading rule, role by stage, limits, records) and a draft term 10 in it (class:
observed misfit pattern measured by the seesaw score; property of one fit × one seesaw comparison; stages 0–2 no role;
stage 3 instrument for reading diagonal cores; stage 4 open). Draft in ROLLING_NOTES "Latest output (22)"; GLOSSARY
term 10 unchanged until approved.

### RL-559 — 2026-12-11 — Entry structure approved for the backstage glossary; term 10 (seesaw) restructured as the pilot; "reading" corrected (no computation)
Owner: "1. for the backstage glossary the structure is more or less ok. For later when we will work on article submission
we will need to make smaller glossary so reader could have essential definitions without too much information … in point
8 you again used "reading" however I remember you previously agreed to adjust guidelines to remove the word reading as
misleading. 2. you can apply your proposed structure my corrections to the seesaw entry in the glossary so it would be a
pilot of restructuring the entries". **DECIDED:** the RL-558 entry structure for the backstage GLOSSARY, with field 8
renamed **"Interpretation rule and yardstick"** (correction of RL-558's "reading rule"; GLOSSARY 21, RL-533 rule). GLOSSARY
term 10 rewritten in that structure (pilot): status, definition, class, property of what, what it is not, model level,
made-up example, interpretation rule, role by stage, limits, related, records; "reading" removed throughout; two
conceptual points of the old text kept (stationary-point offsets, E14; relation-level counterpart, E10); dated history
left to the records (earlier text in git history). **Future task:** a smaller glossary for the article submission
(essential definitions only). Memory index updated so the "no reading" rule is visible.

### RL-560 — 2026-12-11 — GLOSSARY terms 8, 9 and 21 restructured (no computation)
Owner: "yes, restructure terms 8, 9 and 21". Rewritten in the RL-559 entry structure (fields that do not apply say so):
term 8 absorption (class: relation between a fit's description and the truth — observed outcome in planted worlds,
hypothesis for real data; process = link → memberships direction of term 26; "how it is established" field instead of an
interpretation rule); term 9 β (class: measure; property of one fit × relational matrix × community pair; made-up example
40 → 32, β 0.80; measured values of the review left to the records); term 21 (class vocabulary for the entry field:
observed pattern, hypothesis, theorem, process added as the field's categories, as approved with the structure in
RL-559). New note "Entry structure" before the notation note. Content checked against the old text: no conceptual point
dropped; results (e.g. totals 0.987–1.007) moved out to the records they came from (RL-510). Earlier text in git history.

### RL-561 — 2026-12-11 — Which proven / unproven claims the restructured glossary entries rest on; E14 "exact" stationarity claims qualified (no computation)
Owner: "by the way were the theorems and claims whose proofs we were concerned about related to the sections whose content
we adjusted?" Mapping: term 8 ← R1 (literature identity), R5/R6 (Lean), approximate cost open; term 10 ← R1, R5/R6,
"possible, not necessary" (planted counterexample, RL-503/504), per-entity offset identity (E14 (2)); term 9 ← equal
per-matrix totals at a stationary point (E14 (1)); term 26 ← identity (Kolda & Bader 2009 §4.3), R9, and RL-558's "no
rigid rotation except relabelling keeps pure entities non-negative"; term 27 ← R10 (Lean); term 21 ← none. Finding: E14
(1) and (2), used by terms 9 and 10, were called exact, but the clamp (1e-7, `fit/model.py`) blocks scaling down for
floor cells and the stopping rule (relative change < 1e-4 over 20 epochs, `fit/solver.py`) does not reach exact
stationarity → exact only at an interior stationary point; E14 sentence "the clamp does not block these directions"
qualified with a dated note; λ_child invariance under row rescaling to be checked. Measured agreement in RL-510 (totals
0.987–1.007) and RL-512 (per-entity 0.1–0.4 %). PROPOSED (not decided): add these three claims to
identifiability_results.md as derived results with written proofs (KKT form with the floor) and the existing numerical
checks; no Lean (not central).

### RL-562 — 2026-12-11 — Proofs moved to a separate file; S1/S2 and R11 written up; glossary E13–E15 and related terms brought in line with the identifiability results (scratch checks only)
Owner: "Please actualize the glossary information on e14 and other related points, so they would not contradict our most
recent findings. For prooves I think we can make a separate md. If possible, the gloassary can mention prooves/checks and
make a hyperlink to the relevant section in the proofs and checks.md".
**New file** `plans/ticket107_layer2/proofs_and_checks.md`: one section per claim with an anchor (`#r1`–`#r11`, `#r7p`,
`#s1`, `#s2`, `#open-approx`), index table (claim, status, checks, glossary entries that use it). R4–R7 and R10 proofs moved
unchanged from identifiability_results.md §4 (two wording fixes; the R9 proof gained the missing step "M invertible, so
M_ji > 0" and a cleaner distinct-columns argument). New write-ups: R1, R8, R9 short proofs; **R11** (derived): with a pure
entity for every community, an orthogonal T with U T ≥ 0 is a permutation; **S1** (per-matrix totals) and **S2** (per-entity
relation-weighted residuals) as KKT statements with the floor term (≥ 0 for S1) and the stopping-rule caveat.
**Checks run** (`fullscale_pipeline/m1/fit/model_level_checks_rl562.py`, seconds): (1) child term along "rescale one
child's row" (300 children, K 4, random W): with differentiable column norms |derivative| median 2.63e-05, max 1.78e-04,
i.e. about 0.5 % of the median gradient-row size 5.30e-03; with norms detached median 1.08e-19 → the E14 statement "the
λ_child term adds nothing" is wrong for children (small, not zero); for non-child facets and for S1 the child term has no
gradient (column weights computed without gradient). (2) R11: SymPy K = 2 (only identity and swap); K = 3, 4: 200,000
random orthogonal matrices each, largest smallest cell −0.036 / −0.175.
**identifiability_results.md**: §4 and §6 replaced by pointers, table rows link to the anchors, R11 row added.
**GLOSSARY**: E14 retitled "How can … leave a seesaw" (possible, not necessary); stationary-point section rewritten (exact
only at an interior stationary point; floor; stopping rule; child column-norm term; links S1/S2); "Option (a) is the better
fit" for single-relation facets corrected to "the same fit, the optimisation path decides"; pinning sentence with R5/R6
and the open approximate-fit item; yardstick section restructured (decided RL-528 rule first; "seesaw comparison" instead
of "cell"; "probably conservative, not shown"; result numbers left to RL-527); approach numbers → names. E13: RL-519
same-facet correction qualified (R7 unmasked; masked diagonal open, R7′; R6 applies), R5/R6 conditions for "would have to
be negative", R2/R4–R6/R10 note on pure entities, related terms 7/8/26/27. E15: RL-551 "not formalised" marked superseded;
status note (R4, R5, R6, R9, R2, R10, open item); failure 1 with R10; failure 3 "possible, not necessary"; same-facet
sentence qualified (R7 / R7′ / R6). Terms 7, 8, 9 (totals agree only approximately, 0.987–1.007), 10 (S2 with floor and
λ_child term), 22 (triad condition assumes an observed diagonal), 25, 26 (R11, R9), 27 linked. 39 links, all anchors exist.
Earlier glossary text in git history.

### RL-563 — 2026-12-11 — Review point 2.general2: how the seesaw measurement works, why planted worlds, quality of the no-link yardstick, circularity (no computation)
Owner: "let's move to 2.general2 with the yardstick" (owner's point: "How does our method of identifying the seesaw/the
absorbed link between communities work? It appears it involves planted worlds. Why?"; plus the circularity question of
RL-545: worlds take memberships from real fits that may have absorbed real links). Reply (ROLLING_NOTES "Latest output
(27)", Tables 1–4): procedure as decided (RL-528) step by step with the {1,2} example (real median 0.071, worlds median
−0.021, max 0.065, p 0.020; family-wise 0.16 / 0.77); three jobs of planted worlds — reference (RL-505, RL-527),
sensitivity (RL-513/527: 40 / 39 / 18 of 40 vs 3.2 expected), specificity (bridge worlds, RL-538 row 3); named as a
parametric bootstrap test (Davison & Hinkley 1997, ch. 4) / posterior predictive check (Gelman, Meng & Stern 1996,
Statistica Sinica 6: 733–807); yardstick quality: reliable for exploratory per-comparison p, synthetic vs fitted pooled
q95 0.0326 vs 0.0321 (boot90 0.0306–0.0342), validity limited by tie realism (author blocks), re-estimation (RL-537;
article×article approach unchecked), median-vs-single-fit comparison. Circularity: the signal survives (worlds encode the
fitted no-link description; real data contradict it where a link was absorbed; made-up illustration); remaining channels
all toward missed links: (1) double use of data → conservative p (Robins, van der Vaart & Ventura 2000, JASA 95(452):
1143–1156; Bayarri & Berger 2000, JASA 95(452): 1127–1142; web-checked), (2) inherited mixing at the same pair may raise
the reference there, (3) planted power figures compared link worlds with worlds from the real fits, not from the link
world's own fit → overstate power of the procedure as applied. PROPOSED (not decided; new measurements): P1 truth mixing
vs world score per comparison (scratch); P2 two-generation calibration (≈ 200 fits, CSF); P3 RL-537 re-estimation check
for the article×article approach (scratch).

### RL-564 — 2026-12-11 — P1 (inherited mixing vs no-link reference) and P3 (re-estimation, article×article approach) on saved fits (no new fits)
Owner: "yes, run P1 and P3 on the saved fits". New `fit/yardstick_checks_rl564.py` (+ `_summary.py`) → `fit/results/
planted_offdiag/yardstick_checks_rl564.{json,log}` (≈ 5 min, incline33, 12 workers; counts and shares only). Inputs: 50
fitted-truth no-link worlds and 80 link worlds (child×article, article×article, ρ 0.1 / 0.3, worlds 1–20; production
start, density 1) from `community_link_readings.json`; their saved fits; source real fits (`planted_offdiag.fitted_truth`,
aligned numbering); entity tie counts from the trial data (all relational matrices, visible + hidden). Measures (approved
as P1 / P3, RL-563): tie-weighted co-membership of the comparison's shared facet on {k, l}, c = Σ d_i p_ik p_il ÷ Σ d_i
(weighted membership shares); RL-537 measures (main share < 0.9 = mixed; same main community).
**P1.** Per comparison (84), Spearman between the world's truth co-membership and its seesaw score over 50 worlds: median
0.002 (IQR −0.141 to 0.105; 51 % > 0); null (worlds' truths shuffled jointly across comparisons, 1,000×) median 90 %
range −0.033 to 0.036, p 0.45; shared facet child (12) −0.057 [null −0.103, 0.097], article (72) 0.011 [−0.034, 0.038].
Within-comparison slope −0.465 score per unit co-membership (boot90 over worlds −1.342 to 0.330; child −0.222 [−0.638,
0.215], article −0.507 [−1.477, 0.458]); within-comparison SD of truth co-membership 0.0012. Absorbed-link mixing,
link-world fit − no-link fit of the same world seed, at the planted pairs: child×article ρ 0.1 / 0.3 children +0.0050 /
+0.0085 (level 0.031), articles +0.0016 / +0.0058 (level 0.0067); article×article ρ 0.1 / 0.3 articles +0.0024 / +0.0045,
children ≈ 0. Implied reference shift (slope × Δ): −0.0008 to −0.0029, boot90 bounds −0.0085 to +0.0026 — vs reference
spread (q95 − median over worlds) median 0.021 [0.006, 0.169] and planted-pair scores 0.038–0.110. Δ extrapolates beyond
the observed within-comparison spread (±0.004).
**P3.** *[2026-12-11, RL-565: these P3 measures are argmax / threshold based (copied from RL-537), against the GLOSSARY convention for comparing the same entity across fits; soft version (overlap, JS distance, concentration) in RL-565, conclusions unchanged.]* Source real fit vs world refit (median [min, max] over 50 worlds), share mixed / same main: articles 6–20 ties
(760) 0.226 vs 0.230, 0.936; 21+ (1,350) 0.285 vs 0.211, 0.962; 3–5 (26) 0.231 vs 0.385, 0.885; children 2 ties (82,431)
0.504 vs 0.511, 0.856; 3–5 0.660 vs 0.635; 6–20 0.847 vs 0.780; 21+ 0.947 vs 0.921 (same main 0.85–0.86); organisations 1
tie (1,484) 0.156 [0.112, 0.191] vs 0.480 [0.433, 0.499], same main 0.595; 2 ties 0.363 vs 0.377; 3–5 0.592 vs 0.422;
journals 1 tie (215) 0.167 vs 0.477, same main 0.614; parents 2 ties (1,260) 0.099 vs 0.230, same main 0.744; parents 3+
within 0.06.
Interpretation (assistant; no decision): circularity channel 2 (inherited mixing raising the reference at the same
comparison) not detectable and, by the rough translation, at most a few thousandths — small against the reference spread
and planted signals; correlational and extrapolated, not a proof. Channels 1 and 3 unmeasured (P2). Re-estimation in the
article×article approach: the facets shared in all 84 comparisons (articles, children) are re-estimated like their
source fits — the RL-537 author problem has no counterpart there; low-tie organisations, journals (1 tie) and parents (2
ties) come out of refits markedly more mixed, as authors and organisations in RL-537; their effect on β of article×
affiliation, article×journal and parent×child in the worlds is not measured. Recommendation: P2 not now (lower expected
value after P1); revisit if stage-3 claims need a power statement. Plot (provisional, not committed): scratch p564_plot.png.

### RL-565 — 2026-12-11 — P3 redone with soft membership measures (saved fits, no new fits)
Owner: "In P3: re-estimation in the article×article approach you again used same main community. Haven;t we previously
discussed using measures more suitable for mixed membership or here main community is a more justifiable thing?" Reply:
not more justifiable — RL-564 copied RL-537's argmax measures (main community; "mixed" = main share < 0.9) for direct
comparability, contrary to the GLOSSARY convention "Measures on membership distributions — preferred uses" (same entity
across fits → overlap or Jensen–Shannon; main community only as a label beside a soft measure). New
`fit/yardstick_checks_rl565.py` → `fit/results/planted_offdiag/yardstick_checks_rl565.{json,log}` (≈ 5 min, incline33).
Per entity, source real fit profile p vs world refit profile q (weighted membership shares, refit columns mapped to the
truth): overlap Σ_k min(p_k, q_k) (primary), JS distance in bits beside; chance = p vs the refit profile of a random other
entity of the same facet and tie-count band; concentration Σ_k p_k² (co-membership of a profile with itself; 1 pure, 1/K
even) source vs refit. Medians over 50 worlds: articles 6–20 ties (760) overlap 0.919 [0.904, 0.932] (chance 0.290), JS
0.107 (chance 0.724), concentration 0.897 → 0.894; 21+ (1,350) 0.950 (0.277), 0.875 → 0.909; 3–5 (26) 0.847 (0.338);
children 2 ties (82,431) 0.873 (0.323), 0.733 → 0.726; 3–5 / 6–20 / 21+ 0.886 / 0.887 / 0.911 (chance 0.374 / 0.436 /
0.557), concentration within 0.04; organisations 1 tie (1,484) 0.616 [0.598, 0.646] (0.276), q10 0.194, concentration
0.920 → 0.658; 2 ties 0.708, 0.841 → 0.763; 3–5 0.767, 0.738 → 0.787 (refit more concentrated); journals 1 tie (215) 0.630
(0.278), q10 0.181, 0.909 → 0.675; parents 2 ties (1,260) 0.730 (0.259), q10 0.000, 0.957 → 0.884; parents 3+ 0.80–0.89.
Conclusions of RL-564 unchanged and sharpened: articles and children re-estimated faithfully (overlap 0.87–0.95 vs chance
0.28–0.56, concentration unchanged); low-tie single-relation entities lose about 0.26 of concentration and keep only
about 0.62 of their profile (a tenth keep less than 0.2). Offered: RL-537 (author-facet approach) redone with the same
soft measures. Concentration Σp² flagged to the owner as an application of the co-membership measure (alternative:
normalised entropy).

### RL-566 — 2026-12-11 — RL-537 redone with soft measures, plus a seed-to-seed noise yardstick for both approaches (saved fits, no new fits)
Owner: "yes, redo RL-537 with soft measures". New `fit/yardstick_checks_rl566.py` → `fit/results/planted_bridges/
yardstick_checks_rl566.{json,log}`: the 10 no-link worlds of stage planted_bridges_a1 (author-facet approach), source real
fit (fitted_truth, aligned) vs world refit (refit columns matched per facet by Hungarian assignment on cosine of weighted
membership columns); measures of RL-565 (overlap primary, JS bits, chance, concentration Σp²) with RL-537's argmax measures
beside — these reproduce RL-537 exactly (authors 1 tie mixed 0.078 → 0.453, same main 0.650), confirming the matching.
Noise yardstick added (not in RL-537/565): `fit/yardstick_checks_rl566_seed.py` → `fit/results/stage2/
yardstick_checks_rl566_seed.{json,log}`: the same entity in two REAL stage-2 K-4 fits of one hold-out group with
different seeds (source fit of world seed ws vs ws + 10; 10 groups; both approaches); same matching and measures.
Overlap, world refit vs source (median over 10 worlds) / real seed vs seed (median over 10 groups) / chance; concentration
world source → refit vs seed a / seed b. Author-facet approach: authors 1 tie (561) 0.643 / 0.745 / 0.27, concentration
0.961 → 0.681 vs 0.961 / 0.962; 2 ties (6,905) 0.735 / 0.694, 0.857 → 0.781 vs 0.857 / 0.836; 3–5 (2,444) 0.763 / 0.693,
0.818 → 0.796 vs 0.818 / 0.796; 6–20 (142) 0.793 / 0.661; articles 6–20 (754) 0.941 / 0.695 / 0.28; 21+ (1,374) 0.960 /
0.817; children 2 ties 0.879 / 0.860; organisations 1 tie (936) 0.514 / 0.681, 0.904 → 0.674 vs 0.904 / 0.888; 6–20 (496)
0.872 / 0.658; journals 1 tie 0.635 / 0.719, 0.917 → 0.697 vs 0.917 / 0.958; parents 2 ties 0.727 / 0.810, 0.958 → 0.885
vs 0.958 / 0.960. Article×article approach (world values RL-565): articles 6–20 0.919 / 0.723; 21+ 0.950 / 0.819;
children 2 ties 0.873 / 0.854; organisations 1 tie 0.616 / 0.722, 0.920 → 0.658 vs 0.918 / 0.937; journals 1 tie 0.630 /
0.715; parents 2 ties 0.730 / 0.819.
Interpretation (assistant; no decision). Caveat: truth → estimate vs estimate → estimate is not like-for-like (two
independent errors roughly √2 × one in distance; no world has two refits). (1) RL-537 refined: the systematic part is the
loss of concentration of entities with 1–2 ties in the world refits (authors 1 tie −0.28, 2 ties −0.08; organisations,
journals 1 tie −0.22 to −0.26; parents 2 ties −0.07), absent between real seeds (≤ 0.04) — consistent with the relation-
wide β mismatch of RL-536; the profile shifts (main-community changes) of authors are at the level of real seed-to-seed
variation, not a world artefact. (2) New: articles' profiles are recovered in the worlds (overlap 0.92–0.96) much more
faithfully than two real fits with different seeds agree (0.70–0.82; loss 3–4× vs √2 expected): the worlds appear easier
than the real data for articles — consistent with structure outside the K-4 model or more competing solutions in the real
data; not shown. Possible consequence for the yardstick: a no-link reference built from such worlds may understate the
fit-to-fit variability of real scores (a direction opposite to the circularity channels of RL-563); for the median-of-50
real statistic the effect is unclear. Like-for-like check offered: a second refit (other seed) of the 10 + 10 no-link
worlds of both approaches (20 fits, ≈ 2–4 CPU-hours, CSF; needs owner approval).

### RL-567 — 2026-12-11 — Second refit of no-link worlds built and checked, not submitted
Owner: "yes, prepare the 20-fit second-refit job" (proposed RL-566: like-for-like comparison of re-estimation — two refits
of the same world vs two real fits with different seeds). New `fit/world_second_refit_jobs.py` → `fit/slurm/
jobs_world_second_refit.jsonl` (20 jobs, 20 distinct new ids, none existing): the saved spec.json of the original fit of
no-link worlds 1–10 of the article×article approach (stage planted_offdiag, fitted truth, production start, density 1) and
of the author-facet approach (stage planted_bridges_a1, no bridges), unchanged except seed + 100 (101–110) and stage
world_second_refit (key second_refit_of = original job id). Checks (scratch output, 40 epochs): (1) the ORIGINAL jobs
rerun with the current code reproduce their saved data-loss history exactly (max |diff| 0.0 over 40 epochs, both
approaches; code changed since in planted_offdiag.py, run_fit.py, solver.py — RL-511 / RL-523 — without effect on these
fits); (2) the second-refit jobs build the same worlds (tie, visible and hidden counts identical per relational matrix)
and differ from the originals only through the seed (loss at epoch 40: 1,792.8 vs 1,767.8 approach 2; 2,002.8 vs 2,028.8
approach 1). Saved truth_Z differs for article×journal / article×article only in representation (truth on the data's
scale since RL-523), not in the sampled data. Submission `fit/slurm/world_second_refit.sh` (3 array tasks × 8, 24 h,
≈ 2–4 CPU-hours); owner submits. Readings `fit/world_second_refit_readings.py OUT.json` (incline, after the fits): per
world, original refit A vs second refit B per entity (overlap primary, chance, JS bits, concentration), truth → estimate
beside, against the RL-566 real seed-to-seed yardstick; plumbing tested on the 40-epoch smoke fits (source → A
organisations 1 tie 0.611, consistent with RL-565's 0.616).

### RL-568 — 2026-12-11 — Second refit of no-link worlds: results; worlds are easier than the real data; low-tie spreading explained by tie redraw (no new fits beyond the 20)
Owner: "the job is done. please report". CSF array 26300881 (`fit/slurm/world_second_refit.sh`): 20 / 20 fits with
measures.json, all converged (1,260–1,776 epochs, 497–808 s), no errors. Readings `fit/world_second_refit_readings.py` →
`fit/results/stage2/world_second_refit.{json,log}` (incline33). Per entity: original world refit A vs second refit B (other
seed, same world data) — like-for-like with two real fits of one hold-out group with different seeds (RL-566). Overlap
Σ min(p, q), medians over 10 worlds / 10 groups [world range], chance in brackets. Author-facet approach: articles 6–20
ties A–B 0.983 [0.972, 0.986] vs real seeds 0.695 [0.644, 0.742]; 21+ 0.991 vs 0.817; authors 1 / 2 / 3–5 / 6–20 ties
0.980 / 0.902 / 0.905 / 0.918 vs 0.745 / 0.694 / 0.693 / 0.661; children 0.973–0.987 vs 0.860–0.930; organisations
0.823–0.941 vs 0.644–0.687; journals 0.939–0.987 vs 0.706–0.871; parents 0.954–0.981 vs 0.810–0.866. Article×article
approach: articles 6–20 0.968 [0.951, 0.980] vs 0.723 [0.687, 0.752]; 21+ 0.992 vs 0.819; children 0.969–0.986 vs
0.854–0.924; organisations 0.979–0.989 vs 0.722–0.840; journals 0.949–0.984 vs 0.715–0.861; parents 0.947–0.979 vs
0.819–0.867. Truth → estimate: source–A ≈ source–B in every row (max difference 0.017), e.g. authors 1 tie 0.643 / 0.641.
Tie-redraw check (`fit/world_tie_redraw_check_rl568.py`, worlds 1–3 per approach, regenerated with make_world; →
`fit/results/stage2/world_tie_redraw_check_rl568.json`): real one-tie entities with 0 ties in the world (authors 237 of
561, organisations 300 / 643, journals 69–83, ≈ 40 %; Poisson mean 1 gives e⁻¹ = 0.37) come out of the refit near-uniform
(concentration 0.952 → 0.269, K = 4 even = 0.25; overlap with the source 0.27–0.30, at chance); with 1 world tie 0.958 →
0.996 (authors), overlap 0.89; with 2+ 0.975 → 0.951, overlap 0.94. Same pattern for two-tie entities and parents.
Interpretation (assistant; no decision): (1) like-for-like, two fits of a model-generated world agree far more than two
fits of the real data (disagreement 1 − overlap: articles 0.01–0.03 vs 0.18–0.31, about 10×; children 3–5×; authors
about 3×) — the worlds are easier than the real data; in the real data K-4 solutions depend on the seed (articles share
70–82 % of their profile between two seeds), consistent with competing near-equal solutions or structure outside the
model, not established which. (2) The world refits' loss against their truth is a systematic bias, not seed noise. (3)
RL-537 / RL-566 low-tie "spreading" is an artefact of world generation: tie redraw leaves about 40 % of one-tie entities
without ties, and an entity without ties gets a near-uniform profile; entities that keep ties are re-estimated faithfully.
Consequences: planted-world power and bridge-detection figures come from easier worlds than the real data (probably
optimistic); world-based calibrations for low-tie entities should exclude entities without world ties; the no-link
reference takes its 50 truths from 50 real fits, so real fit-to-fit variation enters it through the truths — whether its
spread suits the median-of-50 real statistic is not shown. Possible fix (proposal, not decided): world generation that
keeps each entity's tie count (degree-preserving draws).

### RL-569 — 2026-12-11 — Degree-preserving no-link worlds: design (PROPOSAL); finding: current worlds compress tie counts (no fits)
Owner: "yes, design degree-preserving worlds". Design: `plans/ticket107_layer2/degree_preserving_worlds.md`. No fits; not
decided. Scratch-level check while designing (`fit/world_degree_drift_rl569.py`, world 1 per approach regenerated with
make_world, no fit → `fit/results/stage2/world_degree_drift_rl569.json`): per entity, world tie count (all relations,
visible + hidden) ÷ real tie count, median [10th, 90th percentile] by real band. Articles 6–20 ties 2.40 [1.65, 3.75]
(article×article approach) / 2.40 [1.80, 3.31] (author-facet); articles 3–5 4.20; articles 21+ 1.15–1.18; parents 2 ties
1.50, 21+ 0.62–0.65; authors 6–20 0.50; children 21+ 0.81; one-tie entities median 1.00 with 34–44 % at 0. Cause: real
per-tie weights fall with the entity's tie count on one side of each relation (Pearson correlation of log tie count with
log mean weight per tie: child×article rows −0.99, parent×child rows −0.91, author×affiliation rows −0.92,
article×affiliation rows −0.87, author×article article side −1.00, article×article −0.79; other sides −0.26 to +0.18);
the fit reproduces weight totals, and the world turns weight totals into tie counts, so tie counts are compressed (few
real ties → more world ties). Articles with 6–20 ties, where RL-568 found the largest world-vs-real gap, carry 2.4× their
real tie count in the worlds. Interpretation (assistant): a second difference between worlds and real data besides the
redraw noise of RL-568, and a candidate cause of "worlds are easier". Design (proposal): world = W0's Poisson model
conditioned on every entity's real tie count in every relation, P(B | tie counts) ∝ Π_{ties} (e^λ − 1), sampled by a
Metropolis swap chain started from the real ties (bipartite interchanges, Ryser 1957 connectivity; double-edge swaps for
article×article; journal exchange for article×journal); arms W1 (zero-truncated Poisson count values) and W2 (real values
carried with the damped-side entity). Pre-fit checks C1–C4 (exact enumeration on small cases; tie counts exact; two-chain
mixing; comparison with W0). Fits proposed: W1 + W2 × 2 approaches × worlds 1–10 × 2 seeds = 80 (≈ 15 CPU-h). Proposed
concepts (owner approval pending): world / real tie-count ratio; retained real-tie share; within-dimension tie share.

### RL-570 — 2026-12-11 — Degree-preserving worlds implemented; checks C1–C4 (no fits)
Owner: "yes, implement and run checks C1–C4"; concepts: world / real tie-count ratio and retained real-tie share approved;
within-community tie share approved under that name (owner: "I'd name 'within-community tie share'"); GLOSSARY terms
28–30. Code `fit/degree_worlds.py` (swap chains, value carrying), `make_world` keys "degrees" / "values" / "sweeps" (W0
path unchanged: world 2 of both approaches identical to the committed version, ties, hidden cells and truth). Checks
`fit/degree_worlds_checks.py` (incline35) → `fit/results/degree_worlds/`.
C1 (exact enumeration, 20,000 thinned samples): total variation distance chain vs exact — bipartite 3×4 0.006 (exact
samples of the same size: median 0.008, 95th percentile 0.011); journal-like 5×3 0.013 (0.012, 0.016); undirected 6
nodes 0.015 (0.014, 0.018); all 12 / 30 / 31 allowed arrangements visited; value carrying keeps the row values ("row")
and the column values ("col") exactly. A first C1 run showed TV 0.11–0.19: the tracker recorded states only after
accepted moves (bug in the check's sampling, not in the chain); fixed, rerun as above.
C2 (worlds 1–3, both approaches, W1 and W2): every entity's tie count equal to the real one in every relation; W1 and W2
share tie locations. Generation ≈ 125–141 s per world (W0 13–14 s).
C3 (world 1, every relation, 100 sweeps; chain A from the real ties, chain B after 20 sweeps with all weights 1): both
chains reach the same levels within 10–25 sweeps, e.g. parent×child retained real-tie share 0.021 / 0.021 and
within-community tie share 0.492 / 0.492; child×article 0.075 / 0.075, 0.512 / 0.512; author×article 0.002–0.003, 0.757 /
0.758; article×article (1,107 edges) fluctuates 0.074–0.097, 0.709–0.721 in both. Default 50 sweeps is enough. The
retained share is the target distribution's own level (reached from the randomised start), not memory of the real ties.
C4 (worlds 1–3; within-community tie share under the source fit's memberships; mean [range over worlds]):
parent×child real 0.515 / 0.512, W0 0.554 [0.553, 0.554] / 0.551, W2 0.494 / 0.493; child×article real 0.506 / 0.496,
W0 0.554 / 0.540, W2 0.513 / 0.503; article×affiliation real 0.599, W0 0.640, W2 0.628; article×article real 0.672, W0
0.779 [0.765, 0.800], W2 0.714 [0.687, 0.742]; author×article real 0.764, W0 0.764, W2 0.754; author×affiliation 0.743 /
0.740 / 0.736; article×journal 0.465–0.482 / 0.475–0.488 / 0.475–0.490 (approach 1 / 2 where two values). Differences
from the real data: W0 +0.039 to +0.107 in the semantic relations, article×affiliation and article×article; W2 −0.021 to
+0.042; world-to-world ranges ≤ 0.004 except article×article (0.035–0.055). Retained real-tie share W0 0.002–0.044, W2
0.003–0.082. W2 damped-side value totals world / real: exactly 1.000 in the five carried relations; article×article
median 0.60 [10–90 %: 0.07, 2.37] (values stay with one original endpoint, so an article's value total is not kept).
Interpretation (assistant): the sampler is exact on small cases and mixes fast; W0 worlds tie entities within their
communities more than the real data do under the same memberships (another sign that W0 is easier), W2 is close to
the real data in the semantic relations and closer in the social ones. Open (owner): article×article values in W2 —
(a) accept (1,107 edges), (b) reassign values by rank of the two ends' tie-count product (real tie values depend on both
ends' tie counts, correlation −0.79), (c) counts as W1. Next (owner approval): the 80-fit job (RL-569 §7).

### RL-571 — 2026-12-11 — Swap chain explained in the world-generation design; triad findings vs current entries (discussion, no computation)
Owner: "1. in your reply you use the term chain but it is not properly defined … 2. … 1 task active … 3. … triads of
communities. Are the new findings on it reflected on git and in entries on absorbtion, seesaw, etc? … K-dimentional space
rather than pairs … Please do not edit entries in git so far"; then "you can document point 1 on the method for
generating the planted worlds". Documented: `plans/ticket107_layer2/degree_preserving_worlds.md` §3.0 (chain, step,
Metropolis rule — Metropolis et al. 1953, J. Chem. Phys. 21: 1087; Hastings 1970, Biometrika 57: 97–109, checked by web
search — stationary distribution, worked 2 × 2 example, sweep, burn-in, mixing). Active task = the assistant's waiting
loop for checks C2–C4 (self-matching process search, never ended; stopped; no information). Triads (reply only, no
entries changed): findings T1 (R7 whole-core condition), T2 (RL-546: scores at pairs sharing a community with a link,
19–26 %; open triad 17 % / 44–48 %), T3 (RL-513/527: disjoint planted links, other pairs at no-link rates), T4 (R5/R6
proofs use one positive link cell, so they hold for any number of links — not yet recorded elsewhere). Assessment: the
seesaw and absorption entries, E14 and the interpretation rule treat pairs one at a time; the no-link yardstick tests
"no links anywhere" while p is read per pair; planted links never formed triads. Adaptation under discussion with the
owner.

### RL-572 — 2026-12-11 — Existence / location split decided; existence step computed on saved fits (no fits)
Owner: "1. I approve the split into existence and location; compute the existence step 2. please elaborate on your second
proposed oncept 3. I'd use set of between community links in core tensor Z. Otherwise it can be confused woth
core-periphery models". **Decided:** link claims are split into an existence claim (the no-link description fails
somewhere in the core matrices of an ordered relation pair) and a location claim (which community pairs carry the link).
**Decided (name):** "set of between-community links in core tensor Z" replaces the proposed "link set of a core" (scope:
per relation's core matrix Z^(r) or across relations — to confirm with the owner). Concept "largest pair score of a
relation pair": elaborated, approval pending; used here as the existence statistic as approved ("compute the existence
step"). Script `fit/existence_step_rl572.py` → `fit/results/stage2/existence_step_rl572.{json,log}` (+ approach-1 world
scores cache `existence_step_rl572_a1_worlds.json`; incline36). Real statistic = largest over the 6 community pairs of
the per-comparison medians over 50 stage-2 K-4 fits; world statistic = largest single-fit score of each no-link world;
p = (1 + #≥)/(N + 1); label-free (no community matching). Approach 2 (50 worlds; floor p 0.020): article×article →
article×affiliation real 0.0708 ({1,2}), worlds median 0.0368, q95 0.0696, max 0.0859, 3 / 50 ≥, p 0.078 (per-cell p of
{1,2} was 0.020); child×article → article×journal 0.0223 ({0,1}), worlds median 0.0142, q95 0.0240, p 0.098;
parent×child → child×article −0.0223 (worlds median −0.0306), p 0.059; article×affiliation → child×article −0.0060
(worlds −0.0137), p 0.137; the other 10 relation pairs p 0.53–1.00. Whole model (largest of all 84): real 0.0708, worlds
median 0.0558, q95 0.0828, 7 / 50, p 0.157 (= RL-527 raw family-wise, reproduced). Approach 1 (10 worlds; floor p 0.091):
author×article → author×affiliation real 0.0334 ({0,2}) vs worlds max −0.0659, p 0.091 (floor); author×article →
article×journal / child×article and parent×child → child×article also at the floor with negative real statistics; in every
approach-1 world the author×article side binds (world statistics identical across its three relation pairs); whole model
p 1.000. Interpretation (assistant): no relation pair reaches p < 0.05 (threshold α open, point 2.6); a small p with a
negative largest score is a real-vs-world difference, not a seesaw; the real median over 50 fits vs single world fits
makes the comparison conservative; approach 1 limited by 10 worlds and by the author×article world/real difference.

### RL-573 — 2026-12-11 — Largest pair score approved; scope of "set of between-community links in core tensor Z" (numerical check, no fits)
Owner: "1. I approve largest pair score 2. I have not thought about the distinction you raised in point 3. Which of these
is more accurate/correct for our case?". **Decided:** largest pair score (GLOSSARY entry pending) as the existence
statistic; raw vs scaled form still open (raw used in RL-572). Scope question answered with a check
(`fit/model_level_checks_rl573.py` → `fit/results/model_level/checks_rl573.log`; K 3, facet A with pure and mixed
entities, two-facet matrices X1 = U_A Z1 U_B^T, X2 = U_A Z2 U_C^T, link {0,1} at 0.3 in Z1): changing only A's memberships
(U_A' = U_A S, S = Z1) makes Z1' diagonal; if Z2 = Z1 E (same links, columns rescaled) Z2' is diagonal too (off-diagonal
max 0.0; U_A S ≥ 0; X1, X2 unchanged, max |diff| 0.0); if Z2 is diagonal, Z2' needs a negative cell (−0.465). Algebra:
S^-1 Z1 = D1 fixes S = Z1 D1^-1 (Z1 invertible), then S^-1 Z2 is diagonal iff Z2 = Z1 E. Assessment (assistant): a link
set that is the same in every matrix a facet enters is the same model as mixed memberships of that facet; only
differences between matrices' link sets leave traces such as the seesaw; *[2026-12-11, RL-574: read "memberships of facet A's entities" for "A's memberships" / "mixed memberships of that facet".]* so the set is defined across relations, with
one slice per relational matrix. Not yet: same-facet matrices (S acts on both sides) and links shared by only some of
a facet's matrices; SymPy not run (short linear-algebra step).

### RL-574 — 2026-12-11 — "Core tensor Z" kept (owner); wording "A's memberships" corrected; forms of the largest pair score explained (no computation)
Owner: "1. … what did you mean by A's membershpis? facets per se have no memberships only eneitites belonging to facets
have 2. … original article on emtafac used core tensor; additionally our early versions of chunk 13 also used tensors for
some relations when they connected 3 - not 2 facets … matrix is a rank 2 tensor, so I would probably keep the original
terminology 3. please elaborate on the largest pair score options …". **Decided:** the name stays "set of
between-community links in core tensor Z"; core tensor Z = the collection of all relations' cores Z^(r), each of order
equal to the number of facets the relation joins (2 for every current relation: a K × K matrix; "order" = number of modes,
Kolda & Bader 2009, SIAM Review 51(3): 455–500, checked by web search — there "rank" means CP rank). Scope across
relations (RL-573). **Correction of RL-573 wording:** "A's memberships" / "mixed memberships of that facet" → the
memberships of facet A's entities (rows of the factor matrix U^(A)); U_A' = U_A S changes every A-entity's row with the
same K × K matrix S. MetaFac note (from CLAUDE.md §4.25's summary of the TKDD 2011 version, PDF not re-read): its core
is a vector z of community weights shared by the relations, i.e. links between communities are not modelled; our
per-relation K × K cores generalise it. Largest pair score forms explained (proposals): raw (RL-572); scaled by each
community pair's no-link median and 95th percentile; min-p (Westfall & Young 1993) — with 50 worlds and 6 community
pairs min-p cannot reach below ≈ (1 + up to 6) / 51 ≈ 0.04–0.14, so it needs a much larger reference. Recommendation:
raw primary, scaled beside it once approved, a positive real statistic required for an existence claim; min-p deferred.

### RL-575 — 2026-12-11 — Existence step: raw primary, scaled beside, S > 0 (decided); scaled form computed (no fits)
Owner: "yes, raw primary with scaled beside, require S > 0". **Decided:** largest pair score in raw form is the primary
existence statistic; the scaled form (each comparison divided onto its own no-link scale (s − m)/(q95 − m), then the
largest over community pairs) is reported beside it; an existence claim requires a positive real statistic (raw S > 0;
for the scaled form, a positive real score at the community pair supplying the scaled maximum). Min-p not adopted now
(recommended deferral; needs a much larger reference). `fit/existence_step_rl572.py` extended → same outputs. Approach 2,
claims allowed: article×article → article×affiliation raw p 0.078 / scaled p 0.039, both at {1,2} (scaled real 1.27,
worlds median 0.83, q95 1.19, 1 / 50 ≥); child×article → article×affiliation raw 0.529 / scaled 0.059 ({0,3}, raw 0.022);
child×article → article×journal raw 0.098 / scaled 0.412; child×article → article×article 1.000 / 0.137; child×article →
parent×child 0.941 / 0.510; article×article → article×journal raw 0.843 (scaled maximum at a negative pair, not allowed).
Not allowed (S ≤ 0 at the supplying pair) despite small scaled p: article×affiliation → child×article and
article×journal → child×article (0.020; real −0.006 vs worlds about −0.05, the RL-527 child×article β difference),
article×article → child×article (0.039, real −0.007), parent×child → child×article (raw 0.059, scaled 0.098). Approach 1
(10 worlds): only claims at the floor 0.091 (author×article → author×affiliation {0,2}; child×article → author×article and
→ parent×child {0,1} scaled). Interpretation (assistant): raw and scaled agree on article×article → article×affiliation
{1,2} as the strongest candidate; elsewhere they disagree, so those results depend on which community pairs are noisy;
threshold α open (point 2.6); scales come from all 50 worlds (each world inside its own scale).

### RL-576 — 2026-12-11 — Orientation on the diagonal-core investigation; S, p, H0/H1 explained; like-for-like and baseline questions (saved fits, no new fits)
Owner: "I think I am not a bit lost on where we are in investigating the problem with diagonality of the core matrices
… please remind me that do S and p values in this context mean … what is the H0 and the alternative hypothesis?";
then "1. what do you mean by like for like comparisent? 2. does the analysis of the seasaw presense account that some
under and overreconstruction can be explained by factors external to the model … Is it what we measure in the no-link
worlds?". Reply (assistant): five-step map (model level done; seesaw defined; W0 yardstick biased, W1/W2 built but not
fitted; existence step done on W0, location step not designed; conclusions open). p = simulation (Monte Carlo) p-value;
H0 = the real data come from the fitted model with diagonal cores everywhere, generated and refitted as the worlds are;
H1 one-sided, real S larger than no-link worlds produce (absorbed link, structure outside the model, or world/real
generation differences). Glossary update deferred by the assistant until the owner confirms this wording.
`fit/seesaw_baseline_rl576.py` → `fit/results/stage2/seesaw_baseline_rl576.log` (approach 2, 50 real fits = 10
hold-out groups × 5 seeds, 50 W0 worlds). Part 1, like-for-like form (single real fit vs single world fit,
descriptive): article×article → article×affiliation single real fits median 0.078 [q10 0.037, q90 0.106] vs world
median 0.037, q95 0.070; max of medians 0.071 (noise lift of the maximum ≈ 0.007); median per-fit p 0.039. Elsewhere the
single real fits sit below the worlds in child×article → article×article (q90 0.029 vs world median 0.049) and
article×journal → article×article / article×affiliation (world/real differences). Part 2, per-pair β baseline: no-link
worlds are not at 1 — article×affiliation 1.005–1.038, parent×child 1.024–1.046, child×article {1,3} 0.959, {2,3} 0.950,
article×article medians 0.948–1.153 with q10–q90 ranges up to 0.36 wide; real β differs from the world baseline in many
pairs (e.g. article×article {0,1} 1.306 vs 0.948, {1,2} 0.813 vs 1.021; article×affiliation {0,1} 1.158 vs 1.030).
Interpretation (assistant): the worlds measure the baseline that the pipeline itself produces (fitting, weighting of
relations, hold-outs, normalisation, starts and seeds, Poisson sampling, inherited mixed memberships); W0 does not
reproduce the real tie-count pattern or the degree-damped tie values (RL-569), nor structure outside the model; W2 targets
the first two.

### RL-577 — 2026-12-11 — Why one fit per world and the largest of 6 pair scores; like-for-like world fits proposed (saved real fits, no new fits)
Owner: "why do we take only 1 fit of the planted world and take largest of 6 pairs scores? wouldn;t it be more
principled to run more planted worlds fits if needed to receive more percise estimates?" Reply (assistant): one fit per
world was inherited from the planted-link tests (cost), not a principled choice; the largest over 6 pairs is the decided
existence statistic (RL-573/575) and is right as long as it is applied with the same recipe on both sides. Two kinds of
precision separated: N worlds sets the Monte Carlo error of p (SE ≈ √(p(1−p)/N): 0.031 at p 0.05 with N 50) and its
floor; M fits per world must equal the real recipe (like-for-like) and narrows the no-link distribution (power).
`fit/recipe_noise_rl577.py` → `fit/results/stage2/recipe_noise_rl577.log`: at article×article → article×affiliation
{1,2}, sd of s across seeds within a hold-out group 0.042 vs between groups 0.013 (seed noise dominates); S by recipe:
1 fit median 0.078 (sd 0.031), 5 seeds × 1 group 0.081 (0.017), 1 start × 10 groups 0.074 (0.008), 50 fits 0.071.
PROPOSED (not decided): W2 worlds, each fitted M = 10 times (10 hold-out draws, one start each), real statistic from a
pre-specified matching set of 10 real fits; N = 50 first (≈ 500 fits, ≈ 90 CPU-h, approach 2), more worlds only if p
lands near the threshold; the 80-fit W1/W2 job (RL-569 §7) kept as a smaller first stage to choose the arm.

### RL-578 — 2026-12-11 — Staged yardstick plan approved; glossary updated with RL-571–RL-577 (no computation)
Owner: "I approve your staged reccomendation. First please update the git (at least [terms 8, 9, 10, E14, new terms,
swap chain]) once updated you can start constructing the job(s)". **Decided (owner):** the staged plan of RL-577 —
stage 1 the 80-fit W1/W2 job (RL-569 §7) to choose the world type; stage 2 50 worlds of the chosen type × 10 fits each
(10 hold-out draws, one start each), real statistic from a set of 10 real fits fixed in advance (one start in each
hold-out group); more worlds only if p lands near the threshold. Glossary (permission given): term 8 extended to sets of
links (R5/R6 for any number of links; R7 whole-core condition; R12); term 9 (β of different pairs not independent;
no-link worlds not at β = 1); term 10 (existence before location; largest pair score raw + scaled, S > 0; H0/H1 of
RL-576; recipe); E14 note; new terms 31 existence claim, 32 location claim, 33 largest pair score (full entry structure;
scale symbols μ_kl, q_kl because m is taken), 34 set of between-community links in core tensor Z, 35 swap chain;
notation table rows β, s, S/S̃, μ/q, N. `plans/ticket107_layer2/proofs_and_checks.md`: R12 added (links identical across a
facet's matrices absorbed exactly, RL-573 algebra + numerical check); dated note on R5 (holds for any number of links,
finding T4). Still open: W2 article×article tie values ((a) / (b) / (c), RL-570); threshold α (point 2.6). Next: jobs for
stage 1 (and stage 2 code path), smoke test; the owner submits.

### RL-579 — 2026-12-11 — Staged yardstick: stage-1 jobs and the stage-2 code path built, checked and smoke-tested; not submitted
Owner (RL-578): "once updated you can start constructing the job(s)"; then "what is the statis of the tasks currintly
running?". Code (defaults unchanged): `fit/planted_offdiag.py` world keys "holdout_group" (0–9: the trial's ten disjoint
tie groups and empty-cell groups drawn inside the world with the same random numbers for every group value, group h
hidden; absent = unchanged) and "aa_values" (passed to `fit/degree_worlds.draw_relation`: "carry" = option (a), the
unchanged default; "rank" = option (b), real article×article values reassigned to world ties by rank of the two ends'
tie-count product, ties broken at random). Job builder `fit/degree_worlds_jobs.py` (stage1: 80 jobs = W1 / W2 × both
approaches × worlds 1–10 × seeds original and + 100, each the saved spec of the original W0 world fit with world type,
stage degree_worlds_s1 and seed changed; stage2: chosen type × worlds 1..N × hold-out groups 0–9, seed 10,000 + 10 × world
seed + h, stage degree_worlds_s2; ids distinct and new); submission `fit/slurm/degree_worlds_s1.sh` (10 tasks × 8,
≈ 15 CPU-hours). Checks `fit/stage_jobs_checks_rl578.py` → `fit/results/degree_worlds/checks_rl578.log` (incline, no
fits): R1 new code without the new keys = code before RL-578 for W0 and W2 (world 2, article×article approach; ties,
values, hidden cells, truth identical); R2 hold-out groups 0–2 of one world: same ties, hidden tie sets and hidden-empty
sets pairwise disjoint, sizes as the default (e.g. parent×child 19,961 / 20,055 / 20,037); R3 W2 article×article
per-article value total world / real: carry median 0.61 [q10 0.07, q90 2.40], rank 0.95 [0.27, 2.15]. Smoke test (4 jobs,
40 epochs, scratch): W1 and W2 (rank) article×article approach, W2 author-facet approach, one stage-2 job (group 3) — all
finished, every relation's world tie count equal to the real one; first run failed in the two rank jobs (assertion for
non-undirected relations), fixed and rerun. Not built: the stage-1 job file, which waits for the owner's choice of
W2 article×article values ((a) carry / (b) rank / (c) counts); stage-1 readings script (to be written while the fits run).

### RL-580 — 2026-12-11 — Author-facet arm of the staged yardstick; typicality of article×article values and what option (b) does to atypical articles (no fits)
Owner: "1. does the code also fit worlds under the approach involving the author facet? If no, we should add the arm for
it. 2. under b you mentioned that a tupical article is nbrought back. How huge is variance of thypicality in the sourse
data and what happens to the non-typical articles?". (1) Stage 1 already includes the author-facet approach (40 of 80
fits). Stage 2 now also: `fit/degree_worlds_jobs.py` template() builds author-facet worlds 11–50 from world 1's saved spec
with the world seed changed (the original specs of one approach differ only in seed and world_seed, checked for both
approaches); test: 500 author-facet stage-2 jobs, world 37 / group 9 built (all tie counts real, truth from
`truth_fit_dir`, 112 s). Stage 2 for both approaches = 1,000 fits ≈ 180 CPU-hours. (2)
`fit/aa_value_typicality_rl580.py` → `fit/results/degree_worlds/aa_value_typicality_rl580.log` (W2 worlds 1–5,
article×article only, options on the same tie arrangement): real 1,107 edges, 739 articles; tie count median 1 [q10 1,
q90 9]; value total per article q90 / q10 = 3.7; log value per tie vs log(n_i n_j) slope −0.48, R² 0.59; tie counts
explain R² 0.29 of the log totals; atypicality log(T / T_pred) sd 0.43, 12 % of articles more than 2× off. World / real
total: carry median 0.60, within ×/÷ 2 39.5 % (1-tie articles 0.29, 6+ ties 2.44); rank 0.91, within ×/÷ 2 61 % (1 tie
0.78, 6+ 1.41); under rank the lowest-10 % atypicality articles get 1.52×, the highest-10 % 0.66× their real total
(pulled towards the tie-count prediction). Scratch test (not committed; proposal): symmetric balancing of the rank values
to the real per-article totals gives 99 % within ×/÷ 2 but only 23 % within ×/÷ 1.1 (exact totals infeasible), leaves the
tie-count trend (1 tie 0.81, 6+ 1.25) and pushes some tie values near 0 (q10 per-tie 0.00 vs real 0.19).

### RL-581 — 2026-12-11 — W2 article×article values: option (b) decided; stage-1 job file written (not submitted)
Owner: "b, write the stage-1 job file". **Decided (owner):** W2 article×article tie values by option (b), "rank" (real
values reassigned to world ties by rank of the two ends' tie-count product); known limit (RL-580): atypical articles are
pulled towards their tie-count prediction. `python -m fit.degree_worlds_jobs stage1 --aa-values rank` →
`fit/slurm/jobs_degree_worlds_s1.jsonl`: 80 jobs (article×article approach W1 20, W2 rank 20; author-facet approach W1
20, W2 20; worlds 1–10; seeds = original and + 100; stage degree_worlds_s1), identical to the smoke-tested list (RL-579);
ids new. Submission: `bash fit/slurm/degree_worlds_s1.sh` (10 tasks × 8, ≈ 15 CPU-hours); owner submits.

### RL-582 — 2026-12-11 — Stage-1 job submitted (owner); stage-1 readings script written and tested on the smoke fits
Owner: "fit array job 26342147 submitted (80 fits, 10 tasks). now you can write the script. how long do you estimate
will the job be running on csf?". Tasks 0 and 1 started 21:50 / 21:52. `fit/degree_worlds_s1_readings.py OUT.json`
(incline; saved fits, worlds regenerated for β): M1 seed agreement fit A (original seed) vs fit B (seed + 100) per world
and type (overlap primary, chance, JS bits, concentration, truth → estimate) against W0 (original fit + RL-567 second
refit) and the real seed-to-seed yardstick (RL-566); M2 β baseline per relational matrix and community pair, world
median vs the median over the 50 real stage-2 fits (mean |difference| over pairs); M3 seesaw: largest pair score of
single fits by type vs the real single-fit median and max of medians, share of world fits ≥ real (descriptive), paired
|s(type) − s(W0)| per comparison vs the W0 spread. Plumbing test on the 4 smoke fits (40 epochs) + their W0 counterparts
(scratch output): all three parts run; M2 empty there by design (needs ≥ 5 world fits per type). Expected cost of the
real run: ≈ 120 world regenerations (W1/W2 ≈ 2 min each) ≈ 20–25 min on incline with 10 processes; to be run with the
owner's permission after the fits finish. Choice of world type for stage 2: proposed criterion to the owner (not decided).

### RL-583 — 2026-12-12 — Stage-1 job FINISHED; stage-1 measurements run; W1 and W2 not separable; candidate pair no longer stands out
Owner: "I agree with the selection of type whose fits look most like the real fits. It appears that job 1 is already
performed" — criterion DECIDED (owner): stage-2 world type = the type whose fits look most like the real fits (the
tie-break proposed in RL-582 is my proposal, not decided). Job 26342147: 80 / 80 fits done, no errors, tasks 21:50 →
22:26 (36 min). Measurements (incline, saved fits; `fit/degree_worlds_s1_readings.py`, output
`fit/results/degree_worlds/s1_readings_rl583.{json,log}`; summary and bootstrap `fit/s1_choice_summary_rl583.py` →
`s1_choice_summary_rl583.log`). 60 seed pairs, all fits converged.
- M1 (two-fit overlap minus real seed-to-seed median, mean over facet × tie-count band cells, per world): W0 +0.175 /
  +0.179 (approach 2 / 1, all worlds); W1 median +0.004 / +0.049, |gap| median 0.072 / 0.049; W2 +0.034 / +0.004, |gap|
  0.046 / 0.079. Real seed pairs' own spread of the same quantity: sd 0.012 / 0.017. Worlds spread far wider and
  bimodally: most worlds +0.03 to +0.11 (fits agree more than real), some −0.08 to −0.23 (approach 1 W2: worlds 1, 4, 5,
  9) where the two fits disagree; truth → estimate is 0.50–0.78 in both fits there, so neither fit simply lost the truth.
  Paired |gap W2| − |gap W1| median −0.022 [90 % bootstrap over worlds −0.048, +0.008] (approach 2; W2 closer 7 / 10),
  +0.015 [−0.017, +0.118] (approach 1; 5 / 10). Not separable.
- M2 (mean over community pairs of |world median β − real median β|): W2 − W1 between −0.039 and +0.004 per relational
  matrix; every 90 % bootstrap interval contains 0 (largest: author×article −0.039 [−0.054, +0.004]; child×article
  approach 2 −0.010 [−0.012, +0.004]). Both well below W0 for author×article (W0 0.127, W1 0.074, W2 0.035) and
  article×article (0.224 / 0.164 / 0.165).
- M3 (descriptive, single fits): article×article → article×affiliation real single-fit median 0.078, max of medians
  0.071; W0 0.037 (10 % of fits ≥ 0.071), W1 0.085 (65 %), W2 0.061 (45 %). Author-facet author×article →
  author×affiliation real 0.035 / 0.033; W0 −0.088 (0 %), W1 0.038 (55 %), W2 0.059 (80 %). Several pairs where real
  scores are ≤ 0 score above real in W1 / W2 (parent×child → child×article ≥ real in 100 % / 90–95 %).
Interpretation (provisional; the stage-2 recipe decides): under both richer no-link worlds the candidate scores are no
longer unusual, and the richer worlds produce positive scores in pairs where real data show none. Recommendation to the
owner: W2 (not decided).

### RL-584 — 2026-12-12 — Stage-2 world type W2 DECIDED (owner); approximate power of the stage-2 test
Owner: "W2 is more rigorous so I agree to use it" — DECIDED. Owner asked whether the test has enough power.
`fit/power_stage2_rl584.py` → `fit/results/degree_worlds/power_stage2_rl584.log` (saved stage-1 W2 measurements, no
fits, 27 s). Model per ordered relation pair: s = world mean + within-world residual (6 community pairs drawn jointly;
residuals × √2; world means shrunk to the between-world part); simulated 10-fit world statistic S_w = max over pairs of
the median over 10 fits; real statistic under H1 = null median + δ + the same within-world 10-fit noise; test N 50,
α 0.05, 4,000 simulated tests per δ. Results (MDE80 = δ with 80 % power):
- article×article → article×affiliation (candidate): null median +0.034, sd 0.044, q95 +0.143, sd_real 0.019, MDE80
  0.145; power 0.00 at δ 0.04. Between-world part ≈ √(0.044² − 0.019²) ≈ 0.040 dominates.
- author facet author×article → author×affiliation: null sd 0.027, MDE80 0.072, power 0.33 at δ 0.04.
- semantic pairs (child×article, parent×child, journal/affiliation → child×article): MDE80 0.015–0.043.
- MDE80 ≈ 2.4–3.9 null sd in every pair.
Planted-link scale (approach 2, RL-503 W0-type planted worlds, single fits): absorbed article×article link shifts S at
article×article → article×affiliation by +0.025 (ρ 0.1) and +0.049 (ρ 0.3); ρ 0.6 is kept in the core (no seesaw).
Child×article and parent×child links shift S by +0.04 to +0.13. Reading: valid test (size α by construction); adequate
power on the semantic side; no useful power for the candidate article×article pair at planted link sizes — the limit is
the spread between no-link worlds, which more worlds or more fits per world do not reduce. Uncertainty: between-world
spread from 10 worlds (relative SE of an sd ≈ 24 %). Multiplicity: minimum p with N 50 is 1/51 = 0.020, so any
correction below that (e.g. Bonferroni over 14 pairs, 0.0036) needs N ≥ about 280 worlds (point 2.6 open).
Proposed to the owner (not decided): build the W2 stage-2 jobs and submit worlds 1–20 first (400 fits), re-measure the
null spread and MDE, then decide on worlds 21–50.

### RL-585 — 2026-12-12 — More fits per world: power by M (owner's question)
Owner: "Wouldn't is be more simle to make more fits per world so we would be sure that the test has sufficient
statistical power?". `fit/power_by_fits_rl585.py` → `fit/results/degree_worlds/power_by_fits_rl585.log` (same noise model
as RL-584, M fits per world and the same M on the real side, N 50, α 0.05). MDE80 at M 10 / 20 / 50 / 100:
article×article → article×affiliation 0.155 / 0.135 / 0.125 / 0.120 (between-world sd 0.040 at every M; planted shifts
0.025–0.049); author×article → author×affiliation 0.075 / 0.050 / 0.040 / 0.040 (power at δ 0.04: 0.29 / 0.56 / 0.83 /
0.92); article×article → child×article 0.040 / 0.025 / 0.015 / 0.010. Simulation is rough (max of medians has a heavy
tail; null sd at M 10 differs between RL-584 and RL-585 seeds for the semantic pair: 0.012 vs 0.035, MDE80 0.037 vs
0.040). Like-for-like: real side needs M fits in the same hold-out-group × seed layout; 50 real fits exist per approach
(10 groups × 5 seeds), so M ≤ 50 needs no new real fits. Cost at about 0.18 CPU-h per fit: M 20 → 2,000 fits ≈ 360
CPU-h; M 50 → 5,000 ≈ 900 CPU-h (both approaches, 50 worlds). Reading: more fits help the author-facet candidate and the
semantic pairs, up to about M 20–50; they do not rescue the article×article candidate. Proposal to the owner (not decided).

### RL-586 — 2026-12-12 — Stage 2 at M 50 BUILT (W2, both approaches, 5,000 fits in two parts); ready for the owner
Owner: "I think we can afford M50 if this expected to give an advantage. also what do you mean by article article
candidate and author facet candidate?". Advantage of M 50 over M 20 (RL-585): MDE80 author×article → author×affiliation
0.050 → 0.040 (power at δ 0.04: 0.56 → 0.83), article×article → child×article 0.025 → 0.015, article×article →
article×affiliation 0.135 → 0.125; and the real side becomes all 50 existing real stage-2 K-4 fits (10 hold-out groups ×
seeds 1–5, checked for both approaches), so no subset of real fits has to be chosen. On the owner's condition, M 50 is
used. `fit/degree_worlds_jobs.py stage2` gains `--seeds-per-group`, `--first-world`, `--approaches`; seed of start j of
group h in world ws = 10,000 × (j + 1) + 10 × ws + h. Job files: `fit/slurm/jobs_degree_worlds_s2_part1.jsonl` (worlds
1–20, 2,000 fits) and `_part2.jsonl` (worlds 21–50, 3,000 fits); 5,000 unique job ids, 5 fits per (approach, world,
group), W2 values real, article×article values rank (approach 2), stage degree_worlds_s2; a stage-2 job differs from the
stage-1 W2 job of the same world only in seed, stage, holdout_group. Smoke test (scratch, 40 epochs): approach 2 world 1
group 7 seed 50,017 and approach 1 world 44 group 3 seed 10,443 both done, world.json records W2 / rank / hold-out group.
Submit: `bash fit/slurm/degree_worlds_s2_part1.sh` (250 tasks × 8, ≈ 360 CPU-hours) then, after the re-measurement of
the null spread on worlds 1–20, `degree_worlds_s2_part2.sh` (375 tasks, ≈ 540 CPU-hours). Real statistic per ordered
relation pair = max over community pairs of the median over the 50 real fits (fixed in advance; = the already reported
max of medians, e.g. 0.071 for article×article → article×affiliation).

### RL-587 — 2026-12-12 — Seesaw clarification: how reconstructed tie weight is obtained; pairs vs K communities (discussion, no computation)
Owner: "1. how can we see the reconstructed relational matrices … 2. … defining the seesaw only for a pair of communities,
while entities are expected to have loadings for K communities. Wouldn't it be more productive to reconsider the seesaw
mechanism in terms of more communities?". Reply: (1) X̂_r = U^(a) Z^(r) U^(b)ᵀ is determined by the fit; the dense
matrix is never formed (child×article ≈ 2 × 10⁸ cells); the membership-weighted sums are computed as K × K products,
R_r = (Pᵀ U^(a)) Z^(r) (Qᵀ U^(b))ᵀ minus hidden and diagonal cells (`fit/stage2_closure.recon_kk`); worked 2 × 2 example.
(2) Inputs are K-dimensional (each tie spread over all K × K community pairs by both ends' full membership rows; R_r, D_r
full K × K); the existence statistic already scans the whole core-matrix pair and the existence claim concerns a set of
links of any size (terms 31, 34; R5–R7); what remains pairwise is the score per community pair and the max over pairs,
which loses power when one absorption is spread over several pairs (open triad, entity mixed over 3 communities; RL-546).
Proposed (not decided, new measure): summed seesaw score of an ordered relation pair Σ_{k<l} max(0, s{k,l}), compared
with the largest pair score on saved fits (planted worlds RL-503 for detection, stage-1 W2 worlds for the no-link spread).
Stage-2 fits do not depend on the statistic; it must be fixed before stage-2 real-vs-world results are read.

### RL-588 — 2026-12-12 — Check of the reconstructed-side rearrangement (recon_kk): SymPy, random, real fits — PASS
Owner: "0. how confident are you in the correctness of the mathematical transformation? 1. do I correctly understand
that I still can submit the csf jobs you prepared before?". `fit/check_recon_kk_rl588.py` →
`fit/results/stage2/check_recon_kk_rl588.log` (saved fits only, 18 s): (a) SymPy, K 2, 2 × 3 entities, general symbols:
Σ_ij p_ik x̂_ij q_jl − [(Pᵀ U_a) Z (Qᵀ U_b)ᵀ]_kl simplifies to the zero matrix; (b) 300 random cases (K 2–5, hidden cells,
masked diagonal of a same-facet relation, unobserved rows, row / column masks) vs a brute-force dense sum: largest
relative difference 6.0e-16; (c) one real stage-2 K-4 fit per approach, every relational matrix, brute force over the
dense loss cells (parent×child on a random 3,000-row subset): largest relative difference 1.4e-16 to 7.6e-16 (float64
round-off). Scope: confirms the arithmetic of recon_kk for the cell set it uses (observed rows × all columns minus hidden
cells and the article×article diagonal); that this set equals the cells the fit's loss sees is the documented definition
(GLOSSARY term 9; RL-512), not re-checked here. Answer to 1: yes — stage-2 fits do not depend on the statistic.

### RL-589 — 2026-12-12 — Research-level meaning of the pairwise seesaw and of a K-general version (discussion, no computation)
Owner: "please explain me what the seesaw and its measures based on pairs of communities and seesaw generalized
understanding and measures adapted for any K mean on the level of research". Reply: the research question is whether
the K latent dimensions are coupled differently in different kinds of relations (social, institutional, semantic) that
the same entities enter; by R12 only such differences between relational matrices' link sets are distinguishable from
mixed loadings of entities. Pairwise seesaw = one pair of dimensions, one ordered relation pair (existence claim;
location needs planted link-set worlds). K-general view = compare the whole link sets of two relational matrices (term
34); candidate measures: summed seesaw score (proposed RL-587) and a per-dimension sum Σ_{l≠k} max(0, s{k,l}) (proposed
here, not decided; new measure). Yardstick, existence/location split and "not detectable ≠ no link" unchanged.

### RL-590 — 2026-12-12 — Concepts approved (GLOSSARY 36, 37); S vs S_Σ vs S_dim compared on saved fits
Owner: "1. why does a location claim on pairwise seesaw require planted link-set worlds and what these worlds are? how
are they different from W2 worlds we already produced? 2. I approve the concepts you proposed. Once I understand point
1, you can compare …". **Decided:** summed seesaw score S_Σ and per-dimension seesaw score s_k (S_dim = max_k s_k)
approved as measures → GLOSSARY terms 36, 37 + notation rows; role in the stage-2 test not decided. The comparison was
run in parallel with the explanation of point 1 (saved fits, 28 s; the owner's "once I understand point 1" — results
held for the reply after the explanation). `fit/seesaw_measures_compare_rl590.py` →
`fit/results/degree_worlds/seesaw_measures_compare_rl590.log`. Recipe form for all three (per-pair medians, then the
measure); (A) W2 no-link spread at M 50, N 50 (RL-584 noise model); (B) planted shifts (links at {0,1} and {2,3} of r1,
W0-type worlds: approach 2 RL-503, 16–20 fits per cell; approach 1 RL-518 author×article ρ 0.3, 10 fits) and power of
the stage-2 test for those shifts against the W2 null. Main results:
- article×article → article×affiliation: MDE80 S 0.125, S_Σ 0.135, S_dim 0.135 (same spread). Planted article×article
  link ρ 0.3: shift S +0.057 (power 0.02), S_Σ +0.137 (0.87), S_dim +0.073 (0.00); ρ 0.1: S_Σ +0.094 (0.04); ρ 0.6 kept
  in the core. The S_Σ gain uses evidence spread over several pairs; the planted set has two links, which favours a sum.
- S better where evidence is concentrated: parent×child ρ 0.1 → child×article S power 1.00 vs S_Σ 0.00; approach 1
  author×article ρ 0.3: S detects at all three r2 (shifts 0.11–0.27, power 1.00), S_Σ only at author×affiliation.
- S_dim never better than both others.
- Artefact: where every no-link pair median is negative, S_Σ and S_dim have a point-mass null at 0 (null sd 0.000);
  their power at shift 0 then reads ≈ 0.5 instead of α and MDE80 0.005 — not usable; such rows need a positive-real-
  score rule (term 33's S > 0).
- Location (single planted fits, largest pair is a planted pair; chance 2/6): 0.88–1.00 where a measure detects;
  0.20–0.24 at article×article → child×article (below chance).
Reading: no measure dominates; choice for stage 2 open (proposal to the owner).

### RL-591 — 2026-12-12 — Point A answered (which measures serve existence vs location); owner's questions B and C recorded, not yet answered
Owner, A: "are summed seesaw score … and per dimension seesaw score as well as these 3 measures S: shift [power] S_Σ:
shift [power] S_dim: shift [power] used for seesaw presence or location identification/measurement?" Answer: S, S_Σ and
S_dim are existence statistics (one value per ordered relation pair); the shift / power columns of RL-590 Table 2
evaluate them as existence statistics; per-dimension scores s_k (the K values) and per-pair scores s{k,l} are
location-type measurements, uncalibrated for location claims; the only location result so far is RL-590's planted-pair
share of the largest pair.
**Recorded for later (owner: "to be recorded but not answered yet"):**
- B. Analyse the location of the seesaw in more detail. B0: a location claim is conditional ("given the existence claim
  is correct"). B1: is the problem of presence and especially location of the seesaw discussed in the literature
  (perhaps under other names)? B2: absorbed links and their seesaw may involve more than one community pair — should
  location be binary or measured (values v1, v2 per community pair and relational matrix)? How should the K-general
  (model-level) seesaw relate to location?
- C. Relation of seesaw and absorption (later): the seesaw as evidence of absorption; (a) how likely is absorption
  without a seesaw; (b) how likely is a seesaw without absorption, and what besides noise can cause it?

### RL-592 — 2026-12-12 — Wording: "ordered pair of relational matrices" (owner)
Owner: "I think you just better write ordered pair of relational matrices, not just ordered relational pair. Once you
edit it you can move to B". **Decided (wording):** GLOSSARY now says "ordered pair of relational matrices" everywhere
(14 places, incl. terms 31, 33, 36, 37 and the notation table) and defines it in the notation note (two relational
matrices sharing a facet, order X_{r1} → X_{r2}: under-reconstruction tested in X_{r1}, over-reconstruction in X_{r2};
14 in approach 2, 10 in approach 1; not a cell). Earlier records keep their wording.

### RL-593 — 2026-12-12 — Point B answered (location of the seesaw): conditional claim, literature, binary vs measured location (discussion, web-checked citations)
B0: the location claim is conditional — on the existence claim and on the departure being a link (not structure outside
the model or a world/real generation difference; question C). Formal analogue: closure principle (Marcus, Peritz &
Gabriel 1976, Biometrika 63(3): 655–660): an elementary hypothesis ("no link at {k,l}") is rejected only if every
intersection containing it is rejected; but "no link at {k,l}, links elsewhere allowed" is a composite null that no-link
worlds do not represent (needs planted link-set worlds). B1 (web-checked; abstracts / secondary sources, full texts not
read): no source found that names the seesaw of a multi-relational factorisation; closest analogues — SEM: omitted
cross-loadings absorbed into inflated factor correlations (Asparouhov & Muthén 2009, SEM 16: 397–438; the converse
direction of the same trade-off); locating misspecification by searches over local indices often fails, especially with
several errors (MacCallum 1986, Psychol. Bull. 100: 107–120); per-parameter detection with expected parameter change,
modification index and the power of its test (Saris, Satorra & van der Veld 2009, SEM 16(4): 561–582); model checks by
simulating from the fitted model (Hunter, Goodreau & Handcock 2008, JASA 103: 248–258; Gelman, Meng & Stern 1996, Stat.
Sinica 6: 733–807); hierarchical testing from the global null to clusters to single variables when variables are
correlated (Meinshausen 2008, Biometrika 95(2): 265–278). B2: location as measured profile with uncertainty rather than
binary; hierarchy existence (S / S_Σ) → dimension (s_k) → pair (s{k,l}) relates the K-general measures to location;
spillover makes it an inverse problem — planted link-set worlds give the map link set → seesaw profile, and the claim
becomes the set of link configurations compatible with the real profile. Proposed concepts (not decided): seesaw profile;
compatible set of link configurations.

### RL-594 — 2026-12-12 — Seesaw profile and compatible set approved (GLOSSARY 38, 39); stage naming clash; correction mechanism question (discussion)
Owner: "1. I approve both proposed concepts 2. do the proposed ways … (a-c) account for the pairwise seesaw of generalized
version for any K? 3. what do you mean by stage 2 and 3 … 4. … a mechanism correcting for the seesaw/absorptions and
their inverses before we move to stage 3?". **Decided:** terms 38 (seesaw profile) and 39 (compatible set of link
configurations) → GLOSSARY. (2) (a)–(c) cover both: every link in an order-2 core matrix is a community pair, so any
link set is a set of pairs; K-general structure enters as configurations (c) and resolution levels (b); gap: profiles are
per ordered pair of relational matrices — a link in X_{r1} shows in every X_{r2} sharing the facet, so (c) should use the
profiles of all those pairs jointly (proposal). (3) Clash: "stage 1 / stage 2" of the staged no-link yardstick (RL-578)
≠ M1 pipeline stages; proposed renaming "yardstick step 1 / step 2" (not decided). Status checked: pipeline stage-3 fits
exist (352 dirs, submitted 2026-12-04), `fit/stage3_analysis.py` written and tested but not run; D1 (journal weighting)
re-check fits exist (stage2_recheck, 200 dirs) but are not measured and D1 is not decided. (4) Recommendation (not
decided): no correction mechanism before pipeline stage 3; stage 3 interprets diagonal cores with the seesaw and
single-relation measurements ("link not excluded" wording); if yardstick step 2 establishes existence for an ordered pair
of relational matrices, a sensitivity refit for that pair (link cell freed and started at the planted value) is reported
beside the production model.

### RL-595 — 2026-12-12 — Decided: rename the yardstick steps informatively; no correction mechanism before pipeline stage 3
Owner: "I agree with both. Though I'd rename more informatively so the reader would understand which yardstic is
mentioned". **Decided:** (i) the two steps of the staged no-link yardstick (RL-578) get names that say which yardstick
and which step (exact wording proposed to the owner: "seesaw no-link yardstick, step 1: choice of world type" / "step
2: existence test"; not yet confirmed); (ii) no correction mechanism for absorption / seesaw before pipeline stage 3; a
sensitivity refit only for an ordered pair of relational matrices where the existence test establishes existence.

### RL-596 — 2026-12-12 — Yardstick steps renamed (owner: option A)
Owner: "A, apply it. Once done you can move to C". **Decided:** "seesaw no-link yardstick, step 1: choice of world type"
(earlier "stage 1", 80 fits, done) and "seesaw no-link yardstick, step 2: existence test" (earlier "stage 2", 5,000 fits,
ready to submit); short forms "the seesaw yardstick's world-type step / existence-test step". Applied: GLOSSARY term 10
recipe (also brought up to date: W2, M 50, real side = all 50 real pipeline-stage-2 K-4 fits, two parts) and the
mentions in terms 10, 33 and the existence-step note; `plans/ticket107_layer2/degree_preserving_worlds.md` naming
section; comments of `fit/slurm/degree_worlds_s1.sh`, `degree_worlds_s2_part{1,2}.sh`, `fit/degree_worlds_jobs.py`,
`fit/degree_worlds_s1_readings.py`; M1_PROGRESS note. File / stage names and earlier records unchanged.

### RL-597 — 2026-12-12 — Question C (seesaw vs absorption) answered; article×article clustering lost in W2 worlds
Owner: "A, apply it. Once done you can move to C". C answered as a 2 × 2 of absorption (yes / no) × seesaw (yes / no)
with conditions and measured rates: seesaw given absorption = the planted power (RL-590: 0.00–1.00 by relation and ρ);
absorption without seesaw — certain when the link set is the same in every matrix the facet enters (R12) or the link is
absorbed by a single-relation facet's entities (article×journal links: shifts ≈ 0), likely when weak (article×article
ρ 0.1: power ≤ 0.04); seesaw without absorption — noise (α by construction), structure outside the model that differs
between matrices, world/real generation differences; P(absorption | seesaw) needs a base rate of links and is not
estimable, so conditional rates are reported. New check (`fit/clustering_check_rl597.py` →
`fit/results/degree_worlds/clustering_check_rl597.log`, 2 min): article×article transitivity real 0.768 (1,882
triangles, 1,107 ties) vs W2 world 1 0.045 (111 triangles, same 1,107 ties): the double-edge swaps destroy the
shared-author clique structure, so for ordered pairs of relational matrices involving article×article (approach 2) the
existence test's H0 includes "no clustering" and a rejection could reflect clustering rather than a link. Proposed (not
decided): article×article in the worlds generated by projecting a degree-preserving author×article world with the
decided weight Σ 1/(n_p − 1) (clique structure kept by construction); approach-1 jobs unaffected; owner to decide
whether to submit approach 1 now and hold approach 2.

### RL-598 — 2026-12-12 — Existence-test jobs submitted (owner); proposal for the approach-2 half
Owner pasted: part 1 "fit array job 26347003 submitted (2000 fits, 250 tasks)", part 2 "fit array job 26347006 submitted
(3000 fits, 375 tasks)". Status 03:26 (logs): part 1 216 tasks started, 1,454 fits done, no error lines; part 2 not
started. Job-file layout (checked): part 1 tasks 0–124 approach 2 (worlds 1–20, 1,000 fits), 125–249 approach 1; part 2
tasks 0–187 approach 2 (worlds 21–50; task 187 holds 4 approach-2 and 4 approach-1 fits), 188–374 approach 1. Proposal
(not decided): keep part 1 as is (approach-2 W2 worlds 1–20 serve as the comparison that measures how much the lost
clustering changes the no-link spread); cancel part-2 approach-2 tasks 0–186 (`scancel 26347006_[0-186]`, ≈ 1,496 fits,
≈ 270 CPU-hours) and use the budget for approach-2 worlds with article×article projected from a degree-preserving
author×article world (RL-597).

### RL-599 — 2026-12-12 — Approach-2 part-2 tasks cancelled (owner); next steps listed
Owner: "I have cancelled the job. What is next?" (`scancel 26347006_[0-186]`; squeue: 26347003 tasks 197–238 running,
239–249 pending (est. 06:36); 26347006 tasks 187–374 pending (est. 10:15)). Next steps proposed: (1) existence-test
analysis script while fits run (needs the statistic decision: S and S_Σ co-primary at α/2 with the S_Σ guard, proposed
RL-590, not decided; α open); (2) design of approach-2 worlds with article×article projected from a degree-preserving
author×article world (design questions to the owner); (3) back to the pipeline: D1 re-check measurement, then the
pipeline-stage-3 analysis (RL-544 proposal).

### RL-600 — 2026-12-12 — Co-primary S and S_Σ DECIDED (owner); existence-test analysis script written
Owner: "yes, co-primary S and S_Σ, write the script". **Decided:** the seesaw no-link yardstick's existence test uses the
largest pair score S and the summed seesaw score S_Σ as co-primary statistics, each at α/2; S_Σ is tested only where at
least 5 of the no-link worlds have S_Σ > 0; existence claim also needs a positive real statistic; S̃ (scaled) reported
beside, S_dim and the seesaw profile (term 38) descriptive; α open (point 2.6). Script `fit/existence_test_rl600.py`
(saved fits; worlds regenerated once per world × hold-out group, shared by its 5 starts; per-unit cache so reruns skip
finished units; approach 2 labelled "W2 worlds without article×article clustering", RL-597).
Smoke test (scratch, approach 2, worlds 1–2 = 20 units, 20 processes): 2 min 38 s, all 100 fits converged, all 14 ordered
pairs of relational matrices produced; real S for article×article → article×affiliation 0.071 at {1,2} (= RL-572);
statistics with 2 worlds are meaningless (p floor 0.333) and were not read. Cost of a full run ≈ 2.4 CPU-min per unit:
approach 2 200 units, approach 1 500 units ≈ 28 CPU-hours (≈ 1.5 h with 20 processes). Proposed: run approach 1 when its
fits finish; hold the approach-2 W2 analysis until the projected-authorship world design is fixed (so that design is
not chosen after seeing approach-2 p-values).
Smoke-test check of the scaled form S̃ (looked implausible: real +0.9 to +60, every world's q95 exactly +1.11). Not a code
error. (a) Numbering: each world's truth is a real stage-2 fit loaded in aligned numbering (planted_offdiag.fitted_truth,
M1_ALIGNED=1), and the real β are in aligned numbering, so pair {k,l} means the same pair on both sides. (b) With 2 worlds
and per-pair medians m1 < m2: μ = (m1+m2)/2, q95 = m1 + 0.95(m2−m1), so q95 − μ = 0.45(m2−m1) and the larger world scores
(m2−μ)/(q95−μ) = 0.5/0.45 = 1.111 on every pair — the constant seen. The real S̃ values are large because q95 − μ is the
tiny spread between two worlds. S̃ needs the full set of worlds; no change to the script.

### RL-601 — 2026-12-12 — Author-facet approach: W2 worlds lose repeat co-authorship and the co-author/organisation overlap
Owner: "yes, run the author-facet check". `fit/clustering_check_author_rl601.py` → `fit/results/degree_worlds/
clustering_check_author_rl601.log` (10 min, saved data only; real = one approach-1 K-4 fit's ties, visible + hidden; worlds =
W2 worlds 1–5 of step 1, regenerated; binary ties). Real vs W2 (mean over 5 worlds, sd): article×article projection of
author×article transitivity 0.768 vs 0.594 (0.018); co-authorship (author×author projection) transitivity 0.943 vs 0.861
(0.011); share of co-author pairs with ≥2 shared articles 0.029 vs 0.000; author×author projection of author×affiliation
transitivity 0.845 vs 0.764 (0.005); share of co-author pairs who also share an organisation 0.437 vs 0.004. Clustering
inside each matrix is mostly kept (an article's authors stay a clique), but repeat co-authorship and the entity-level
dependency between author×article and author×affiliation are destroyed, because each matrix is reshuffled separately.
The same caveat as RL-597 applies to the author-facet existence test (its H0 includes "no entity-level overlap between
co-authorship and shared organisation"), most directly for ordered pairs of relational matrices of author×article and
author×affiliation. Not decided: whether to hold the approach-1 analysis; a joint author-level world generator that
keeps the overlap could serve both approaches (approach 2's article×article and article×affiliation are projections of it).

### RL-602 — 2026-12-12 — Existence analysis of BOTH approaches held (owner); byline-world (W3) design questions drafted
Owner: "yes, hold both and draft the design questions". **Decided (owner):** the existence-test analysis
(`fit/existence_test_rl600.py`) is not run for either approach until the replacement worlds exist (so their design is not
chosen after seeing W2 p-values); the running author-facet W2 fits continue and serve as a labelled comparison. Design
questions D1–D7 for byline worlds (W3) drafted in `plans/ticket107_layer2/degree_preserving_worlds.md` (nothing decided).
Counts used: 11,131 bylines, 10,052 persons (793 with ≥ 2 articles, 582 without an organisation), 2,511 organisations,
article×article 1,107 edges (1,397 articles without one).

### RL-603 — 2026-12-12 — Byline-world design: owner's PRELIMINARY approvals; name; semantic-side check launched
Owner (preliminary, "whether to finalize them depends on what you will conclude for my question below about preserving
higher order dependencies"): D1 a (byline world), D2 person exchange, D3 a, D4 start with a, D5 a, D6 approved, D7
approved. Owner question: does the organisation-block exchange break higher-order dependencies (e.g. persons from larger
organisations publishing in certain journals, or co-authoring differently)? Name (owner): "reshuffled byline world" for
W3 (not "byline world"). Slot: owner asks whether article×organisation ties stay untouched under W3, or whether it
depends on the approach (answered in the reply). Semantic-side check launched (owner: "Please launch the check"):
`fit/semantic_dependency_check_rl603.py` (real vs W2 worlds 1–3 of each approach; measures analogous to RL-601).
Semantic-side check result (`fit/results/degree_worlds/semantic_dependency_check_rl603.log`, ≈ 15 min, 7 processes):
real vs W2 (6 worlds, 3 per approach; mean, sd): article×article projection of child×article transitivity 0.820 vs
0.825 (0.001; the projection is dense, 1.28 M of 2.28 M article pairs, so near-saturated and uninformative); share of
article pairs sharing ≥ 1 child that share ≥ 2: 0.595 vs 0.611 (0.006); share of child pairs sharing a parent that also
share an article: 0.649 vs 0.246 (0.002); share of child pairs sharing an article that also share a parent: 0.035 vs
0.014. Within-matrix structure is kept; the dependency between parent×child and child×article is largely lost (each
matrix reshuffled separately), the same kind of loss as RL-601 on the social side. Most exposed: ordered pairs of
relational matrices of child×article and parent×child. Semantic joint generator not designed.
Owner's D2 question answered (reply 2026-12-12): with person exchange alone each article keeps its real organisations in
both approaches (approach 2: X_article_affiliation = real; approach 1: frozen (article, organisation) pairs couple
author×article and author×affiliation), so organisation-block exchange is recommended in both approaches, restricted to
equal-size blocks on articles in the same team-size band (organisation size ↔ mean team size of its articles: Spearman
0.17 over 2,511 organisations; 6,051 organisation–article blocks, 3,207 of size 1, max 21). Proposed new measures J1–J3
(organisation / person same-journal shares; organisation size ↔ team size) for the checks; not approved yet.

### RL-604 — 2026-12-12 — Sequencing (owner's question): pipeline stage 3 does not need the seesaw work; D1 re-check analysis had never run (bug fixed)
Owner: "If we do not need the absorption/seesaw detection measures to select [the journal weighting] and launch step 3,
then I would propose to launch step 3 and return to the seesaw … once it is submitted"; also asked whether link measures
should judge approaches / K. Status checked: stage-3 fits complete (stage3 350 / 350, stage3_K6 450 / 450, aligned);
`fit/stage3_analysis.py` not run; D1 re-check fits complete (stage2_recheck 200 / 200, finished 2026-12-05) but the chained
analysis job (CSF 25876421) failed at once: `d1_extra.py: error: unrecognized arguments: --r-star` — the option had been
attached to the `recheck-jobs` subcommand instead of `recheck` (RL-489 code). Fixed (option moved; parse checked;
`recheck-jobs` never used it). D1 therefore not measured and not decided; stage-3 fits use J2. Proposed sequence (not
decided): owner submits the D1 re-check analysis → D1 decided → if J2 holds, stage-3 analysis K 4 and K 6 (owner submits);
seesaw / W3 work paused meanwhile. Link measures as selection criteria for approach / K: recommended against for now
(reply). Byline-world design questions "D1–D7" clash with the journal-weighting D1: renaming to W3-1 … W3-7 proposed.

### RL-605 — 2026-12-12 — D1 re-check analysis submitted (owner); W3 design questions renamed W3-1 … W3-7 (owner)
Owner: "I have submitted the job" (CSF 26379675, `d1_recheck_K4_analysis.sh`, 16 cores; started 16:02) and "I approve
renaming the worlds design questions": byline-world design questions D1–D7 → W3-1 … W3-7 (doc section retitled
"Reshuffled byline worlds (W3)"; status line added). Also renamed (naming clash with the journal arms J1–J5): the proposed
higher-order measures J1–J3 of RL-603 → H1–H3 (not approved). Owner asked whether D1 must wait for the job: yes (the D1
re-check rule reads it); estimated a few minutes (stage-1 D1 analysis: 4,500 fits in 34 min; re-check: 300 fits).

### RL-606 — 2026-12-12 — D1 re-check at K 4 READ: rule → J2 in both approaches, no contradiction
CSF 26379675 (16:02–16:07) → `fit/results/stage2/d1_recheck_K4.{json,log}` (J1 / J2 / J4 at K 4, r* 0.3, 10 hold-out
groups × 5 seeds; RL-430 rule). Both approaches: J* (stage 1) = J2, second-best J* = J4; at K 4 the rule chooses J2
("no arm adds information; remaining J2, J4 → J2, the decided default"); contradiction False. D1-M1 (Δ = arm − J1
semantic-equal held-out gain, mean ± SE over 10 groups; δ = 10 % of J1's gain): approach 1 J2 +0.00091 ± 0.00030, J4
+0.00078 ± 0.00031 (δ 0.00277, both redundant; Dunnett 95 % intervals inside ±δ); approach 2 J2 +0.00128 ± 0.00056, J4
+0.00095 ± 0.00049 (δ 0.00260, both redundant); at the stricter class_at 0.05 setting J2 is inconclusive in both.
Journal problem (D1-M4 "more" and D1-M2 "changed"): none — 0 of 10 groups, 0 % of fits above J1's group mean, M3 flag 0,
for J2 and J4 in both approaches; so the owner's RL-444 contingency (journal-shaped communities at the final K) is not
triggered. Stage-3 post-processing complete (aligned / measures 350 / 350 and 450 / 450; post jobs 25877271 / 25877274,
empty error logs). Owner to confirm D1 = J2; then stage-3 analysis K 4 and K 6 (owner submits).

### RL-607 — 2026-12-12 — Stage-3 analysis SUBMITTED by the owner (K 4: 26379854; K 6: 26379856)
Owner submitted both jobs in reply to the D1 = J2 confirmation question (no explicit wording; read as proceeding with
J2). Both started 16:11:40 (16 cores each). Estimate given: K 4 ≈ 10–20 min, K 6 ≈ 15–30 min (script estimate ≈ 10 min
was not measured on the full fit set; K 6 has 450 fits vs 350); wall limit 4 h.

### RL-608 — 2026-12-12 — Stage-3 analysis FINISHED (K 4 16:11–16:15, K 6 16:11–16:19, empty error logs) and read
`fit/results/stage3/stage3_analysis_K{4,6}.{md,log,json}`. K 4 (verdicts; K 6 beside):
3a approach 2 vs 1 at J2: S 0.1271 / 0.1258, Δ −0.0013 ± 0.0004 (−4.6 % of gain, δ 0.0028) → equivalent (inconclusive at
the 5 % margin); memberships changed (drop 0.129, p 0.0001) → spec Table 2: report both; text check (deferred) and M3
inform the owner's choice of which leads. M3: covered share 1.000 in every facet in both; placed share approach 1 / 2:
articles 0.734 / 0.637, journals 0.822 / 0.750, organisations 0.980 / 0.688. M4 (793 persons with ≥ 2 articles):
cross agreement 0.694 ± 0.003 vs seed pairs 0.755 ± 0.004 (diff −0.061 ± 0.003), chance 0.395, within approach 1 0.821.
K 6: Δ −0.0018 ± 0.0009 → inconclusive (report both, no ranking).
3b A1 vs A0: B1 c_cp +0.0054 ± 0.0001 (7 % of A0's 0.0763): reliable but below the 10 % margin → (a) fails, (b) holds,
flagged; B2 c_ca −0.0242 ± 0.0005 (−27 % of A0's 0.0909) fails non-inferiority; B3, B4 hold. Approach 2 the same
(B2 −0.0271). A1 does not meet the criteria under either B1 reading (B2); same at K 6 → A0 stays (A1 never automatic).
3c approach 2 with vs without article×article: S Δ −0.0018 ± 0.0005 (margin 0.0029) redundant; memberships changed (drop
0.096); team-shaped communities none; article×affiliation held-out gain +0.0020 ± 0.0004 (adds information, reported) →
action: keep, reported as redundant (K 6 the same).
3d semantic share 0.65 (flags): D-a 0.65 vs W1 misleads in both approaches (Δ −0.0037 / −0.0103), memberships changed,
more journal-shaped communities (+0.94 / +0.70 per fit); D-b (no journals) misleads in both; D-c journal problem at 0.65
but not at W1; D-d approach 1 better at 0.65 (differs from 3a). K 6: approach 1 D-a inconclusive, D-b redundant;
approach 2 as K 4.
Stability gate: no arm fails (0 seeds failing in every group); chance-adjusted Track A K 4 0.617–0.690, K 6 0.525–0.570.
To the owner: which approach leads (3a), the B1 flag (moot because B2 fails), the 3d flags (W1 kept).

### RL-609 — 2026-12-12 — Organisation placement vs stability tension (owner: "Check the organisation placement tension first"); saved fits only
Owner's two questions on RL-608 answered first from records: (1) stage-3 analysis took minutes because the 800 stage-3 fits ran
on 5 Dec (jobs 25877270 / 25877273, ≈ 177 CPU-h, wall 46 / 74 min) and the J2 / J1 arms are reused stage-2 fits; the analysis
jobs only read saved results. (2) Approach comparison on other measures from RL-464 / 498 / 503 / 521 / 535 / 566 / 473–475:
vetoes 0 in both; per-facet stability equal except organisations (chance-adjusted Track A 0.548 vs 0.617 at K 4) — the
model-level gap 0.651 vs 0.687 comes from approach 1's author facet (0.555) in the unweighted mean over facets.
Tension: approach 2's organisations are more stable and better recovered in planted worlds, but placed share 0.688 vs 0.980.
`fit/org_placement_check_rl609.py`, `fit/org_placement_drivers_rl609.py` → `fit/results/stage3/org_placement_{check,drivers}
_rl609.{json,log}`; K-4 J2 fits, 10 groups × 5 seeds per approach, ≈ 1.5 min on incline. Placed rule (2026-11-07): mean over
seeds of reproduced share Σmin(x̂, x)/Σx minus the degree-only share > the entity's own seed SD.
* Reproduced: placed share 0.980 / 0.688 (per-group SD 0.004 / 0.006). Of organisations live in both: placed in both 0.682,
  approach 1 only 0.299, approach 2 only 0.007, neither 0.013.
* Reproduced shares are tiny in both (0.001–0.013 by band) with coverage ≈ 1.0: a rank-4 fit spreads an organisation's
  reconstructed mass over all rows of its communities; placement compares tie-cell values with the degree-only reference.
* Approach 2 failures: 0.213 no gain over degree-only, 0.099 gain below seed SD (approach 1: 0.0001 / 0.020). Not a
  membership failure: unplaced organisations share their tied article's main community in 0.76 (no gain) / 0.78 vs 0.84 of
  placed; memberships copy the articles' (overlap Σmin(p, q) with the tie-weighted mean of their articles' memberships 0.852,
  chance 0.291; approach 1: with its authors' 0.878, chance 0.276; with its articles' 0.728).
* Driver: articles with many organisations. Organisations per tied article, median: no gain 5.0, gain below SD 4.0, placed
  3.1 (approach 2). The degree-only reference reproduces each article's organisation count; approach 2's fit hardly does —
  Spearman between fitted and observed article row totals in article×affiliation 0.09 (approach 1, author rows in
  author×affiliation: 0.41). An article's loadings are shared with its semantic relations, so its fitted organisation count
  follows its overall mass, not its organisation count; authors in approach 1 are fitted by social relations only.
  Mean log(x̂/x₀) on tie cells: no gain −0.31, placed +0.94 (approach 2).
Interpretation (assistant; no decision): no contradiction — stability / recovery concern the membership profile, placement
concerns tie-cell values against a degree-aware reference; approach 2's low organisation placed share reflects the article
degree in article×affiliation, not wrong community assignment. The placed share is therefore not comparable across
approaches for organisations and should not be counted as an approach-1 advantage (acting entity rule is coverage, where
both are 1.000). Article placed share (0.734 / 0.637) may share the mechanism — not checked.

### RL-610 — 2026-12-12 — Article placement gap (approach 1 0.734 vs approach 2 0.637): cause (owner: "yes, run the article check"); saved fits only
`fit/article_placement_check_rl610.py` → `fit/results/stage3/article_placement_check_rl610.{json,log}` (K-4 J2 fits, 10 groups
× 5 seeds per approach, 12 s). Per article and relation: Σ_ties x, Σ min(x̂, x), degree-only Σ min(x̂₀, x) (measures._row_side);
overall reproduced share equals entity.npz exactly (max diff 0.0); placed shares reproduced 0.734 / 0.637 (group SD 0.007 / 0.008).
* Failures: no gain over degree-only 0.187 / 0.260, gain below seed SD 0.079 / 0.103. Same articles: placed in both 0.604,
  approach 1 only 0.130, approach 2 only 0.034, neither 0.233.
* Shared cause, both approaches: the article's single journal tie. Relation with the most negative contribution among unplaced
  articles: article×journal 0.87 (approach 1) / 0.60 (approach 2); articles placed within article×journal 0.43 / 0.44.
  Unplaced articles have few child ties (median 7 / 9 vs 39 / 40 placed), so the journal tie weighs heavily in their share.
* Approach-specific part: placement on the shared relations only (child×article + article×journal) 0.736 / 0.682 (gap 0.054,
  ≈ 15 SE of the group-level difference) vs the full gap 0.096 → ≈ 0.042 (≈ 44 %) from approach 2's own social relations:
  article×article (articles with ties placed within the relation 0.118; contribution negative even for placed articles — cf.
  3a M3 loss share c −0.180) and article×affiliation (placed within 0.625; fitted vs observed row totals Spearman 0.09, RL-609
  mechanism). Approach 1's author×article: placed within 0.677, row totals Spearman 0.12, contributions ≈ 0 (small tie weights).
  The remaining ≈ 0.054 sits in child×article: articles placed within child×article 0.936 / 0.867 (row totals Spearman 0.98 /
  0.93); article×journal equal.
* Stability (seed-pair overlap Σmin(p, q) of article memberships): placed 0.817 / 0.841, unplaced 0.640 / 0.678.
Interpretation (assistant; no decision): unlike organisations (RL-609), the article gap is partly substantive — approach 2
reproduces articles' child ties less well than degree-only for more articles (−0.069 of articles), in line with its lower idea
coherence (RL-473); about 44 % of the gap is a degree-type effect of approach 2's own social relations. Most failures in both
approaches come from the single journal tie of articles with few child ties (shared, not approach-specific).

### RL-611 — 2026-12-12 — Owner proposes reporting both approaches after stage 4 (not yet decided); review of stage-3 triggers (no computation)
Owner: "I would actually consider reporting both approaches 1 and 2 after step 4 as both of them can be useful for different
purposes. Approach 1 can be used for the post-hoc analysis for authors metadata while approach 2 for posthoc analysis on
author collectives based on aggregated authors metadata" — recorded as the owner's proposal; confirmation asked. Consistent
with spec Table 2 (3a equivalent + memberships changed → report both); stage 4 already plans 100 seeds per approach (RL-501).
Earlier in this exchange (no computation): loss weighting of the comparison (W1: Frobenius-normalised visible matrices, GKL,
w_r = 0.5 per domain split equally, λ_child = 0.3 × basis; pull shares semantic 0.84 / 0.92, realised shares 0.81 / 1.00;
approach comparison weighting-dependent: approach 1 better at semantic share 0.65); AP is the 3a primary measure S; why AP
rather than cutoff measures (recall / precision / F1 need a cutoff; R-precision offered, not proposed).
Trigger review (owner: "were there any signals on any problems we discussed that fired?"):
* not fired: stability gate (C10); RL-444 journal contingency at W1 (0 journal-shaped communities per fit at K 4 J2); RL-430
  D1 contradiction (rule → J2); 3c "misleads" fallback (article×article as regulariser) — redundant; team-shaped none.
* fired, to the owner (no automatic action): 3a memberships changed (choice of lead → owner's proposal above); 3b B1 readings
  disagree (moot, B2 fails → A0); all 3d flags (D-a, D-b misleads + memberships changed; D-a more journal-shaped; D-c journal
  problem at 0.65 only; D-d approach comparison differs at 0.65); K 6: 3a inconclusive (report both, no ranking).
* open from stage 1: RL-403 P1 / RL-411 — a robustness arm changing memberships (≥ 5 %, Holm) triggers study B (build without
  genre hyperedges, RL-293); fired in stage 1 for J2_s065 and J1_s065 in both approaches (RL-435 flags), owner then: study A
  first. Stage 3 repeats the signal at K 4 (memberships drop D-a 0.229 / 0.266, D-b 0.073 / 0.218). No later record runs or
  drops study B → put to the owner.

### RL-612 — 2026-12-12 — Reporting both approaches after stage 4 DECIDED (owner); idea coherence restated (no computation)
Owner: "I approve reporting both approaches on stage 4" (purposes as RL-611: approach 1 for post-hoc analysis of authors'
metadata, approach 2 for author collectives from aggregated authors' metadata). Design doc entry 2026-12-12. Stage 4: 100
seeds per approach at K 4 (RL-501), both approaches, no lead ranked.
Idea coherence restated for the owner (GLOSSARY E9, FINDINGS §33, RL-468 (c), RL-476): co-membership C_ij = Σ_k p_ik p_jk of
weighted article memberships; uniform-null excess = mean C over article pairs sharing ≥ 1 child hyperedge (visible ties) −
mean C over all pairs; relative = ÷ all-pairs mean; degree-corrected variant (RL-476); idea correlation beside. Correction
to the assistant's RL-608-follow-up summaries: the "−41 %" approach difference is the uniform-null relative excess; the
degree-corrected difference is −28 % (K 4: 0.094 vs 0.068, −0.026 ± 0.001).

### RL-613 — 2026-12-12 — W1 kept after the 3d flags (owner); article×article in approach 2 presented (no computation)
Owner: "I agree to keep the w1 weighting scheme" (after 3d: 0.65 misleads in both approaches, more journal-shaped
communities) → W1 stays the main weighting for stage 4. A0 (3b) not yet confirmed in words (rule default: A1 never replaces A0
automatically). Item 2 of the RL-612 order presented from stage-3 3c (K 4, approach 2 with W vs without N article×article,
mean ± SE over groups): S −0.0018 ± 0.0005 (redundant); memberships changed (drop 0.096); team-shaped none; co-author people
coherence 0.199 → 0.401 (+0.202 ± 0.004, seed SD 0.014); article×affiliation held-out gain 0.0005 → 0.0025 (+0.0020 ±
0.0004); idea excess +0.0023 ± 0.0004; journal coherence −0.033 ± 0.002; in-sample fit of the other relations lower with W
(c: article×journal −0.030, article×affiliation −0.003, child×article −0.0026); article×article's own c −0.180 (worse than
degree-only on its cells; within-relation placement 0.118 of tied articles, RL-610); no hidden cells in article×article, so no
held-out test of the relation itself. Options put to the owner: keep (pre-registered), regulariser (fallback form, not
designed or tested), drop.

### RL-614 — 2026-12-12 — Why approach 2's fit reconstructs article×article worse than degree-only: hypothesis check (owner: "are you able to make a check for your hypothesis"); saved fits only
`fit/article_article_fit_check_rl614.py` → `fit/results/stage3/article_article_fit_check_rl614.{json,log}` (approach 2, K 4, J2,
10 groups × 5 seeds, 1.5 min). Hypothesis R (assistant, RL-613): small team-sized groups, rank 4 spreads weight over
community blocks. Rival D: the fit does not reproduce articles' article×article row totals (RL-609/610 mechanism). Reading
fixed before running (script header). Validation: loss reproduces the saved final loss (max relative diff 3e-7); c −0.180.
* Structure: 739 tied articles, 1,107 tied pairs, 207 groups (connected components): median size 2, 90th percentile 4, one of
  159; median 1 tie per tied article — R's premise holds.
* GKL vs degree-only (c = 1 − L / L_degree-only, mean ± SE over groups): fit −0.180 ± 0.001; C (observed row totals × fitted
  co-membership, GKL-optimal scale) +0.154 ± 0.001; F-dc (the fit with each article's row total corrected) +0.165 ± 0.001.
  The whole difference sits in the tie term (fit 186.8, degree-only 153.5, C 125.3, F-dc 123.2); off-tie mass ≈ 31.4–31.8
  in all (observed total 32.0).
* Share of model mass on tie cells: fit 0.25 %, degree-only 0.76 %, C 1.67 %, F-dc 1.89 %; mean log(ŷ/x) on ties −5.84 /
  −4.53 / −3.88 / −3.82 (no model reproduces individual ties: ŷ ≈ 0.3–2 % of x).
* Tied pairs vs untied pairs in the same main community, mean fitted weight ratio: fit 2.1, degree-only 14.2, C 14.2.
  Tied pairs in the same main community 0.686 ± 0.004 (Σ size² ≈ 0.26). Fitted vs observed row totals Spearman 0.29.
Interpretation (assistant; no decision): R is not the reason the fit loses to degree-only. D is: with each article's
co-author row total supplied, the fitted communities beat degree-only by 15–17 %. The fit's flatness within communities
comes from article loadings that do not track co-author degree (shared with the semantic relations), not from rank 4 as
such; rank 4 cannot reproduce individual pair ties in any of the models (R holds in that absolute sense only). Correction
to the assistant's RL-613 explanation. Possible remedy (not proposed for stage 4): a per-article degree term for
article×article (a model change).

### RL-615 — 2026-12-12 — article×article kept in approach 2 (owner); per-entity degree term approved as a concept; regulariser as a future option (no computation)
Owner: "I agree to keep article*article for approach 2. I also approve the concept you proposed. But if in the future we would
have time, I would also consider the regularizer option". Decided: article×article stays a fitted relation in approach 2 for
stage 4. GLOSSARY term 40 "Per-entity degree term d^(r)" added (approved concept; not in the model, not scheduled; notation row
added). Regulariser form (GLOSSARY section Regularisers) recorded as a possible future option, not decided. Design doc entry
2026-12-12. Still open for stage 4: A0 in words (3b); next in the RL-612 order: study B.

### RL-616 — 2026-12-12 — Study B status corrected and options sized (no fits)
Correction to RL-611: study B is not only a trigger. Standing decisions: two full studies, "whatever is tried on one should be
tried and tested on another" (RL-290, 2026-11-19); each study chooses its own K and λ_child by the same rules and is also fitted at
the other's choice (C3, RL-295); stage 1 in both studies, B after A (RL-382, 2026-11-24); robustness arms in B only if A's arm
changes a conclusion (RL-403 P1) — fired (RL-411/435); damping arm planned for B, "we still focus on study A now" (RL-435).
Done in B: stage 0 only (B_stage0_pass1–3, repeats, start tests, damping test, swap). Not run in B: stage 1 (decided), stages 2–3.
No record revises RL-290. Study B in stage 0 (RL-303–306): held-out existence lower (genre ties easier), value equal, seed
stability lower model-wide (a flatter set of solutions, not explained by each article's tie loss).
Study A compute, stages 1–3 (sum of fit seconds on RDS): stage 1 4,500 fits 2,683 CPU-h; stage 2 2,400 / 1,867; stage2_K4 500 /
62; D1 re-check 200 / 31; stage 3 350 / 58; stage 3 K 6 450 / 119 → ≈ 4,820 CPU-h; study B ≈ 10 % more per fit (RL-382).
Options put to the owner: (a) full repeat (≈ 5,300 CPU-h + stage 4); (b) B at study A's decided settings (K 4, W1, J2, A0,
article×article kept, r 0.3 with B's basis), the stage-3 comparisons + stage-4 seeds, ≈ 100–200 CPU-h; (c) (b) plus B's own K
curve (stage 2 in B, ≈ 2,000 CPU-h); (d) stop study B with a recorded reason. Assistant recommends (b) first, then decide on (c).

### RL-617 — 2026-12-12 — Study B deferred until stage 4 is submitted (owner); item 4 (3d D-c, D-d) presented (no computation)
Owner: "I propose we return to study B once we submit stage 4. Shall we now move towards the next point in study A stage 3
triggers agenda?" → study B (options a–d, RL-616) returns after the stage-4 submission. Item 4 of the RL-612 order presented:
3d D-c (journal problem at 0.65 only) and D-d (approach comparison at 0.65), with draft robustness statements for the report;
values from stage3_analysis_K{4,6}.md Table 6 / Table 1. A0 (3b) still awaiting the owner's words before stage 4 is built.

### RL-618 — 2026-12-12 — Robustness statements revised for precision (owner's comments); A0 restated (no computation)
Owner's comments on the three draft statements (RL-617): "harmless" → "do not worsen the model performance", state how effects
were measured, define "social side" and the starting value, name the actor; statement 2 accepted, reason asked; statement 3
"article membership" imprecise. Revised drafts given with the measures (C4 TOST classes, C6 drop and permutation test, C7
journal-shaped test) and values from stage3_analysis_K4.json 3d (D-c at W1: Δ +0.0009 ± 0.0003 / +0.0013 ± 0.0006, redundant;
memberships drop 0.060 / 0.085, p 0.0001 — changed at W1 too, not stated before; journal-shaped Δ̄ 0.00, p 1.0; at 0.65 +0.94 /
+0.70, p 0.0001). Social pull share at W1 (stage-3 measured, K 4): 0.16 / 0.08. Correction: the W1-vs-0.65 membership drops
are 7.3–26.6 % (D-a, D-b); the earlier "7–31 %" included the journal contrast at 0.65 (D-c 0.306). Reason for approach 2's
larger loss at 0.65: structural hypothesis (all of approach 2's social relational matrices touch the article facet; in
approach 1 two of three act through authors), not checked; check offered. A0 restated (semantic half split 0.25 / 0.25; A1
0.35 child×parent / 0.15 child×article failed B2, c_ca −27 %).

### RL-619 — 2026-12-12 — A0 confirmed; robustness statements 1 and 3 approved; why approach 2 is more weighting-sensitive (check run, saved results only)
Owner: "I approve A0" → stage 4 keeps the semantic split child×parent 0.25 / child×article 0.25. "I approve the revised
statements" → RL-618 statements 1 (journals) and 3 (weighting) approved as written. Notation (owner): facet labels of factor
matrices as subscripts (U_article, not U^(article)), "and in similar cases"; GLOSSARY notation table not yet changed (owner
asked whether Z^(r), d^(r) and the cell form U^(f)_ik follow).
Check approved ("you can run the check you proposed in 2"): `fit/weighting_sensitivity_check_rl619.py` →
`fit/results/stage3/weighting_sensitivity_check_rl619.{json,log}`; reads stage3_analysis_K4.json `_units_within` only (no fits,
no factors). Per approach, 0.65 − W1, with journal ties (J2 → J2_s065) and without (J1 → J1_s065), mean ± SE over 10 groups:
- child×article captured share c: approach 1 −0.0240 ± 0.0002 (−26 %) / −0.0158 ± 0.0001 (−18 %); approach 2 −0.0469 ± 0.0003
  (−53 %) / −0.0547 ± 0.0002 (−65 %). Ratio approach 2 / approach 1: 2.0× with journals, 3.5× without (held-out D-a / D-b:
  2.8× / 3.9×). parent×child: −7 % / −8 % vs −11 % / −12 %.
- largest gains: approach 2 article×article +0.174 ± 0.0004 / +0.183 ± 0.0005 (from −0.180 / −0.133, i.e. from worse than
  degree-only to ≈ 0 / +0.05), article×affiliation +0.026 / +0.017, article×journal +0.067; approach 1 article×journal +0.129,
  author×article +0.019 / +0.024, author×affiliation +0.005 (+3 %).
- per-facet membership drop D (chance-adjusted Track A, covered entities, C6 permutation test, all p 0.0001): approach 1
  without journals article 7.3 %, author 2.8 %, organisation 1.6 %, child 5.6 %, parent 2.7 %; with journals article 22.9 %,
  author 7.2 %, organisation 4.5 %, child 7.6 %, parent 3.9 %. Approach 2 without journals article 21.8 %, organisation 14.6 %,
  child 12.7 %, parent 6.9 %; with journals article 26.6 %, organisation 18.8 %, child 12.1 %, parent 6.9 %. Size SEs
  0.0005–0.0029.
Interpretation (mine, not decided): the structural hypothesis holds in the comparison without journal ties: approach 1's
article profiles move 7.3 % vs approach 2's 21.8 %, and authors move least (2.8 %). The earlier counter-argument (RL-618:
"similar drops 0.229 vs 0.266") was the journal arm: in approach 1 the article×journal matrix is the one social matrix that
acts on articles, and with it approach 1's article drop rises to 22.9 %. In approach 2 the largest c gain is article×article,
which at W1 is fitted worse than degree-only (RL-614); at higher weight the fit repairs it through the article loadings that
also carry child×article. Attribution of the child×article loss to article×article specifically is not tested (no
approach-2 arm without article×article at 0.65; would need ≈ 50 fits).

### RL-620 — 2026-12-13 — Stage-3 record reviewed for open flags; stage-4 jobs BUILT and smoke-tested (not submitted)
Owner: "Please check the stage 3-rlated discussions, so we would not miss any flagged things or mechanisms we need to conider.
If things are clear you can proceed with building stage 4 jobs". Reviewed: RUN_LOG RL-438, RL-497–502, RL-604–619; design doc
entries 2026-11-03 (final refit), 2026-11-09 (C4, counting rule), 2026-11-18/19 (KL, child×article requirement T1 + V1),
2026-11-28, 2026-12-04/05, 2026-12-12; staged plan `plans/ticket107_layer2/test_architecture.txt` STAGE 4; method note
`two_component_reading.md`; ROLLING_NOTES open list. Nothing found that changes the stage-4 fits. Open items (none blocks the
build or the submission):
* before the stage-4 fits are read: (1) mode-detection procedure and restart top-up rule (RL-500 (8), RL-502; the S 50
  entry pre-registered a 50-seed top-up if the Calatayud et al. 2019 stopping score < 0.9; at S 100 the check is kept, the
  top-up size not restated); (2) which vetoes the reported-model rule uses — C4 (2026-11-09) says "both vetoes", which then
  meant the ghost and alignment vetoes; the child×article veto V1 (2026-11-19) and the mono-domain veto (RL-460) came later;
  (3) a stage-4 analysis specification (reported model per approach, medoid seed, Track A / B agreement, stopping score,
  unweighted memberships beside weighted, RL-500 (6)); (4) two-component measurement still a proposal, planted check to be
  discussed; (5) reporting rules carried from stage 3: organisation placed share not comparable across approaches (RL-609),
  approved robustness statements (RL-618/619), journal-shaped communities read again at the final fits (RL-444).
* owner's call, not built: optional graded swap at the final settings (confirmation only, staged plan); K-6 reserve of
  stage 4 (200 fits, conditional; no trigger stated).
* stale in the staged plan: "re-check of the loss at K₁, K₂" (required since 2026-11-05, ≈ 100 fits) — never run; its
  premise (the stage-0 loss rule) was overridden when KL was chosen by the child×article requirement (2026-11-18: squared
  error fails it in every pass-1 and pass-2 fit); withdrawal proposed to the owner, not decided.
* after submission: study B (RL-617); paused link work; seesaw scores over the stage-4 seeds open (GLOSSARY).
Built: `fit/stage4.py` → `fit/slurm/jobs_stage4.jsonl` (200 jobs = 2 approaches × seeds 1–100, all unique ids), each a copy
of the stage-2 K-4 J2 job at (approach, r* 0.3, group 0, seed 1) with group None (all cells), stage `stage4`, seed changed:
K 4, KL, W1, J2, A0, article×article kept (approach 2), start S3 at 10 %, float32, fraction 0.03, warm-up 300, ceiling 8,000,
λ_child 702.8033 / 646.1259 (absolute, as stage 2 / 3). Launcher `fit/slurm/stage4.sh` (25 array tasks × 8 fits, then
alignment and aggregation). λ check: weighted degree-only data loss on all cells vs group-0 visible cells 1,803.0 / 1,781.3
(× 1.012, approach 1) and 1,652.8 / 1,631.1 (× 1.013, approach 2) → effective r ≈ 0.296 with λ held absolute (r grid step
0.3 → 0.45). Smoke test (scratch, 4 fits, ceiling 25 epochs, incline): run_fit, align, aggregate (fitted and aligned) all
exit 0 in 52 s; held-out fields empty as expected; group None stored. Estimate: ≈ 20–35 CPU-h (RL-499). Not submitted.

### RL-621 — 2026-12-14 — Stage 4 FINISHED (fits 26399224, post 26399225); presentation order proposed (no measurements read)
Owner submitted `fit/slurm/stage4.sh` (job ids from the logs: fit array 26399224, 25 tasks; post-processing 26399225, done
2026-12-13 03:33; error logs empty). 200 / 200 fits in `/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4`, all converged; epochs
median 1,232 / 1,145 (max 1,395 / 1,318), minutes per fit median 2.2 / 1.9, 3.6 / 3.3 CPU-h (approach 1 / 2; estimate was
20–35 CPU-h: no hidden empty cells). Code: commit 9eb06d5; manifest "dirty" only because of uncommitted result files (the
held-back job-26123985 outputs and untracked results); all 157 code files' hashes equal the commit. `_aggregate.json` and
`_aggregate_aligned.json` written. No stage-4 measurement read yet (only convergence, epochs, time). Order of presentation
proposed to the owner (reply); the three pre-read items of RL-620 (vetoes of the reported-model rule, mode-detection and
top-up rule, stage-4 analysis specification) still open, plus the loss re-check withdrawal and the optional graded swap.

### RL-622 — 2026-12-14 — Presentation order and the four vetoes DECIDED (owner); stage-4 analysis specification drafted (proposal)
Owner: "I approve the order and the vetos you proposed with drafting analysis specifications" → (1) stage-4 results are
presented in the order of RL-621 (0 rules fixed blind → 1 integrity → 2 solution landscape / modes / stopping score → 3
reported model → 4 contents → 5 entity certainty → 6 approaches side by side → 7 community contents → 8 study B, link work);
(2) the reported-model rule (C4, 2026-11-09) uses all four fit-level vetoes: ghost, alignment, child×article requirement T1,
mono-domain. Drafted `plans/ticket107_layer2/stage4_analysis_spec.md` (proposal, written before any stage-4 measurement was
computed): conventions C1–C7, steps 1–7, implementation (`fit/stage4_analysis.py`, ≈ 20–40 min on 16 cores, not written yet),
open decisions O1–O9 (O1 total vs data training loss — the aggregation so far picked the lowest-loss seed by data loss;
O2 mode procedure: average linkage on 1 − chance-adjusted Track A, silhouette ≥ 0.5, clusters ≥ 5 seeds; O3 leave-one-out
stopping score, 50-seed top-up if < 0.9; O4 reported model outside the largest mode; O5 two-part split deferred; O6 labelling;
O7 loss re-check withdrawal; O8 graded swap; O9 flag rule > 20 % of seeds). Citations checked by web search: silhouette
interpretation bands of Kaufman & Rousseeuw (1990) only via secondary sources, which disagree on the 0.25 boundary (the spec
uses only 0.5, "reasonable structure"); Calatayud et al. (2019, PRE 100:052308) confirmed as proposing a minimum number of
searches, its exact criterion not checked (full text needs a web-fetch agent, owner's permission) — the stopping score is
marked as the project's own adaptation.

### RL-623 — 2026-12-14 — O1 DECIDED (owner); O2 mode procedure revised after a simulation; O3 elaborated (proposal)
Owner: "O1 approved" → the reported model is picked by the final total training loss (data + λ_child term), data loss
beside. Owner's O2 questions (literature on the clustering technique for seed modes; relation between the number of seeds
and mode identification; correction for 100 seeds) and O3 request ("please elaborate in more details") answered.
Literature (web search, standard; full texts not read): Clumpak (Kopelman et al. 2015, Mol. Ecol. Resour.) — Markov
clustering of a similarity network of aligned replicate runs, presented as an improvement on a fixed-threshold method;
Calatayud et al. (2019, PRE 100:052308) — stream clustering of partitions with a distance threshold d_max, best-scoring
first, and an estimate of the probability that new partitions fall within existing clusters, checked on hold-out
partitions; Peixoto (2021, PRX 11:021003) — model-based multimodal populations of hard partitions; Tibshirani & Walther
(2005, JCGS 14:511) — prediction strength, cutoff 0.8 or 0.9 (secondary sources); pong (Behr et al. 2016) not found by the
search, not cited. Simulation (scratch `sil_null.py`, `ps_null.py`, not committed; 100 points per world): the first-draft
rule (average linkage, best mean silhouette over c = 2–5 ≥ 0.5, clusters ≥ 5) declared modes in 100 % of 1-D uniform
continua and 48 % of 1-D normal clouds, in 0 % of 5-D normal clouds and in 0 % of two-mode worlds (85/15, 95/5; gap 4 SD);
prediction strength (c = 2) ≥ 0.8 in 36 % / 3 % / 54 % of no-mode worlds vs 62 % / 67 % of two-mode worlds. Revised O2
(proposal; spec §3.3): same solution = no forced match (purity ≥ 0.5 for every community in every matched facet, journals
excluded); best-loss-first threshold clustering (Calatayud et al.'s scheme with this distance and threshold 0.5); modes =
clusters ≥ 5 seeds, smaller = outlier groups; no multiplicity correction (not a test), seed-level resampling for pair-level
SEs; calibration on the stage-2 K 4–9 fits of RL-497 before stage 4 is read. O3 elaborated (spec §3.4): leave-one-out
score (seed falls in if within distance 0.5 of a cluster centre found among the other 99), one top-up of 50 seeds if
< 0.9, hold-out check of seeds 101–150 against the clusters of 1–100, then the owner; reported model over all seeds.

### RL-624 — 2026-12-14 — O2 clarifications (silhouette, width, seeds vs entities); O3 literature basis (Good–Turing added)
Owner: "what is soluete - explain on the model level"; "what is meant by width?"; "in the example on no forced match you
again swallowed some parts. seeds per se do not have any weight or membership in communities. only entities within seeds have
their factor matrices weights"; "O3 clarification: on which literature is the proposal based?" Answered: silhouette and
silhouette width defined on the model level (the objects clustered are whole fitted models, one per seed; their distance is
built from the entities' weighted memberships; withdrawn rule, RL-623); the forced-match example redone with entities'
weighted memberships (7 articles, K 3; community mass table O_kl = Σ_i p_ik(s) p_il(t)). O3 basis: Calatayud et al. (2019)
(probability that new runs fall in existing clusters, hold-out check) and Good (1953, Biometrika 40:237–264, Turing's
formula; web-checked via secondary sources): the leave-one-out score ≈ Good–Turing sample coverage 1 − n₁/N; cut-off 0.9 and
top-up 50 are the project's own. Spec §3.4 updated.

### RL-625 — 2026-12-14 — Whole-solution comparison DECIDED (owner); mode-rule calibration on stage-2 fits run
Owner (on the question whole solutions vs facet-based): "I approve whole-solution comparison; run the calibration". Earlier
in the exchange: "I agree with most your proposals on O2 and O3" (which parts not, asked; O2/O3 kept as proposals except
the whole-solution comparison). Spec §3.3 updated (facet diagnostics: forced matches by facet, leave-one-facet-out, joint vs
own matching). Calibration script `fit/mode_rule_calibration_rl625.py` → `fit/results/stage2/mode_rule_calibration_rl625.
{json,log}` (saved stage-2 fits of RL-497; results below).

**Calibration result (rule as specified: raw purity, threshold 0.5) — the rule does not work as intended.** 50 fits per cell
(10 hold-out groups × 5 seeds). Same-solution share of pairs (same / different hold-out group) and pooled clusters:
approach 1 K 4 1.000 / 0.872, clusters [44, 3, 2, 1], one mode, stopping score 0.94; approach 2 K 4 1.000 / 0.707, clusters
[27, 22, 1], **two modes**, score 0.98; approach 1 K 5 0.010 / 0.001, 49 clusters; approach 2 K 5 0.050 / 0.000, 47 clusters;
K 6 (both) and approach 2 K 9: 0.000 / 0.000, 50 singletons; at K ≥ 5 even fits of one hold-out group (same data) fall into
4–5 clusters of 5. Forced share by facet at K 5–6 within a group: child 0.93–1.00, journal 0.67–0.95 (journals not used in
the distance), others 0.09–0.82. Best fit by total loss = best by data loss in all 7 cells.
**Cause (follow-up `fit/mode_rule_selfpurity_check_rl625.py` → `fit/results/stage2/mode_rule_selfpurity_check_rl625.log`):**
with soft memberships the purity of a fit compared with itself (self-purity, diag(S)/row sums, S = PᵀP) is below 1 —
K 4 median per community: child 0.70–0.71, article 0.89–0.91, author 0.85, organisation 0.85–0.90, parent 0.89–0.90 — so
the raw threshold 0.5 sits close to the ceiling (child: 0.5 / 0.70 ≈ 71 % of it). K 4 raw distances: same group 5–95 %
0.42–0.48, different group 0.45–0.52 — the threshold cuts a continuum. Approach 2's two K-4 "modes" are mixed inside hold-out
groups (8 of 10 groups contain both) and differ in median training loss by 0.05 % (1532.39 vs 1533.13): not two solutions.
**Normalised purity** (cross-fit share ÷ the fit's own self-purity; same 0.5 threshold, same clustering): K 4 one family of
50 in both approaches (every pair same solution; normalised min purity same group 0.63–0.74, different group 0.55–0.67,
5–95 %); approach 1 K 5 same-group share 0.72, clusters 15, 11, 7, 7 + small; approach 2 K 5 0.86, clusters 32, 7, 7 + small;
approach 1 K 6 0.43, 28 clusters (largest 6); approach 2 K 6 0.37, 27 clusters (6, 6, 5 + small); approach 2 K 9
0.00, 50 singletons — agreement falls with K, as RL-497 found. Stopping score (normalised): 1.00 / 1.00 at K 4, 0.90 / 0.94
at K 5, 0.62 / 0.68 at K 6, 0.00 at K 9 (approach 1 / 2). Normalisation
is a change to the measure: PROPOSED to the owner, not decided. My earlier worked example used hard (0/1) memberships, which
hid the ceiling.

### RL-626 — 2026-12-14 — O5–O9 DECIDED (owner); O4 reopened (C4 questioned); graded swap at the final settings built
Owner: O5 "now report b. the 2 part split of entity variation is good to be reported as well (bayme on later stages)" —
stage 4 reports p̄, SE over seeds and main-community share; the two-part split later. O6 "we can should posstpone the
qualitative labeling and exploration until later steps, once we see what managed to pass through vetos" — postponed. O7 "I
approve to withdraw" — the staged plan's loss re-check at K₁, K₂ is withdrawn (caveat: squared error was not fitted at K 4
itself; pass-1 grid K 3, 5, 8, 13, 20, failing the child×article requirement in every fit). O8 "I approve to run". O9 "I
approve a" (> 20 % of an approach's seeds failing a veto or the gate → owner; every count reported). **O4 reopened:** "I am
actually now sure whether we should report the best model (lowest loss) or the most representative model in terms of
mode. Because reporting the best model appears a bit of cherry picking to me." — C4 (lowest training loss, 2026-11-09) is
under reconsideration; options (lowest loss; medoid of the largest mode; consensus memberships) put to the owner, not
decided. Spec Table 7 updated.
**Graded swap built (O8):** `fit/stage4.py swap` → `fit/slurm/jobs_stage4_swap.jsonl` — the stage-4 jobs (K 4, W1, J2, A0,
λ_child 702.80 / 646.13, S3 start, all cells) with arm swap_p ∈ {0.25, 0.5, 0.75, 1}, banded swap, seeds 1–10 per approach,
stage `stage4_swap`; 80 jobs, unique ids, none shared with stage 4; p = 0 = stage-4 seeds 1–10 (same seed = same start and
same swap draw); the stage-4 job file regenerates byte-identical. Submit script `fit/slurm/stage4_swap.sh` (10 tasks × 8
fits, 12 h; post-processing align + aggregate). Smoke test (2 fits at p 1, 25 epochs, scratchpad): run_fit, align,
aggregate exit 0; 99.7–99.9 % of articles moved. Not submitted (owner submits).
**Normalised purity — literature (owner question, web search):** not found as such. Established pieces: the soft
contingency table N = U Vᵀ for fuzzy/probabilistic partitions (Anderson, Bezdek, Popescu & Keller 2010, IEEE TFS 18(5):
906–918; our O per facet is this table); the known defect that indices built on it need not reach their maximum when a soft
partition is compared with itself (Horta & Campello 2015, JMLR 16: 2949–2997, on Campello's 2007 fuzzy Rand index);
normalising a cross-comparison by self-comparison is the construction of normalised mutual information (soft version
recommended by Lei, Bezdek, Chan, Vinh, Romano & Bailey 2017, IEEE TFS 25(4): 1013–1018) and of CLUMPP's similarity, which
equals 1 for identical membership matrices (Jakobsson & Rosenberg 2007, Bioinformatics 23(14): 1801–1806). Purity ÷
self-purity per community is our construction, still a proposal.

### RL-627 — 2026-12-14 — O4 DECIDED: reported model = medoid of the largest mode; normalised-purity triangulation file
Owner: "I approve the largest mode medoid" (after "reporting the best model appears a bit of cherry picking to me"). The
reported model is now, per approach, the medoid of the largest mode (§3.3; the single family if there is one) among the
seeds that pass the four vetoes: the seed with the highest mean chance-adjusted Track A agreement with the other seeds of
the mode; if it fails a veto, flagged and the next-highest taken. Replaces the lowest-loss rule (C4, 2026-11-09); the
lowest-loss seed (O1 total loss) is reported beside it with the loss gap against the seed SD of the loss. Implementation
details proposed, not decided: mean over all other seeds of the mode (passing or not); two modes of equal size → owner.
Spec §§0, 3.5, 4 and Table 7 updated.
Owner: "normalised purity - I propose making a file for triangulating this measure on git" →
`plans/ticket107_layer2/normalised_purity_triangulation.md` (version 1; setting, use in the mode rule, raw purity and its
defect, normalised purity, calibration Table 1, 7 questions for the reviewer, sources). New in it: closed form
$\tilde\pi_k=\langle p_{\cdot k},q_{\cdot k}\rangle/\max(\lVert p_{\cdot k}\rVert^2,\lVert q_{\cdot k}\rVert^2)$ = cosine
(Tucker's congruence) × ratio of the column norms (smaller / larger); equals raw purity = Braun-Blanquet coefficient for hard
memberships; checked numerically (≤ 3e-16). Citations web-checked (Calatayud et al. 2019 PRE 100:052308; Lorenzo-Seva &
ten Berge 2006; Braun-Blanquet 1932 via the Abydos documentation).

### RL-628 — 2026-12-14 — external triangulation of normalised purity (owner added ChatGPT's review); checks on saved fits
Owner added a ChatGPT review as §8 of `plans/ticket107_layer2/normalised_purity_triangulation.md` (commit f707c0b) and asked
for an opinion. Review: closed form and properties correct (zero columns need a rule); score mixes shape (cosine) and size
(norm ratio); 0.5 has no general chance meaning for soft memberships (Dirichlet(1) example: 0.625); the minimum is fragile;
cluster centre and Good–Turing link to be specified; within-fit facet alignment must precede the joint matching;
calibration preliminary. Checks (`fit/mode_rule_null_check_rl628.py` → `fit/results/stage2/mode_rule_null_check_rl628.log`;
stage-2 within-group pairs, 100 per cell): permutation null (rows shuffled within facets, joint matching redone) gives a
whole-solution minimum of 0.12–0.22 and ≤ 0.40 (95 %) for any single community — no null pair or community above 0.5,
against observed minima 0.63–0.74 at K 4 and 0.20–0.66 at K 5; null ≈ community share ÷ self-purity (sharp memberships),
so 0.5 is conservative on these data. At the observed minimum the cosine is 0.61–0.72 and the norm ratio 0.92–0.97 (median):
shape, not size, sets the score. Organisations hold the K-4 minimum in 72–85 % of pairs. Within-fit alignment (RL-260)
permutes no facet in any of the 350 stage-2 fits. Assessment appended as §9 of the file: agreed — zero-column rule,
report cosine and norm ratio, permutation null in the stage-4 analysis, supplements to the minimum, cluster-centre rule
stated (founding = lowest-loss seed, fixed) with random-order sensitivity, rename the stopping score "leave-one-out
empirical coverage", aligned numbering in the stage-4 mode rule; not agreed — reconstruction weighting as a confound (the
weighted membership is the identified quantity, C2). All PROPOSED, not decided; score-mechanics simulation proposed, not run.

### RL-629 — 2026-12-14 — normalised purity and the seven mode-rule revisions DECIDED (owner); mechanics simulation run
Owner: "I approve the seven changes and normalised purity". Spec §3.3 (decided block) and §3.4 (name: leave-one-out
empirical coverage) updated; triangulation file status ADOPTED. Revisions: (1) cosine and norm ratio beside every score,
zero-mass column → forced and flagged; (2) permutation null of the whole procedure; (3) aligned numbering (RL-260), count of
non-identity permutations reported; (4) supplements to the minimum (facet / community holding it, communities < 0.5 and
their mass share); (5) cluster centre = founding lowest-loss seed, never updated, loss order, 100 random orders as
sensitivity; (6) stopping score renamed; (7) simulation. O2 / O3 otherwise as before (the owner agreed with "most"; parts
not agreed unspecified).
**Simulation (revision 7)** `fit/normalised_purity_simulation_rl629.py` → `fit/results/stage2/normalised_purity_simulation_rl629.log`
(one facet, n 2,000, K 4, 50 worlds per case; sharp memberships, self-purity 0.80, and diffuse, 0.58). Whole-solution
minimum normalised purity (sharp / diffuse): identical 1.00 / 1.00 (raw purity 0.79 / 0.57); seed noise 1.00 / 0.99;
unrelated 0.31 / 0.42 (every community < 0.5); half of one community's members moved to another 0.51 / 0.67 (not forced);
70 / 30 0.71 / 0.81; full merge of two communities 0.04 / 0.33 (forced); one community's membership halved in every member
0.50 / 0.50 (cosine 1.00, norm ratio 0.50: a pure size change sits at the boundary); every row mixed with the uniform row at
0.3: 0.79 / 0.83, at 0.6: 0.59 / 0.65 (not forced; via the norm ratio). Reading: the score is 1 for identical solutions
whatever the mixedness; chance lies below 0.5 but closer to it for diffuse memberships (≈ share ÷ self-purity); an even
split of a community's main members is at the boundary for sharp and below detection for diffuse memberships; a full merge
is caught. The threshold flags losses of more than half, as described; detection power is weaker in diffuse facets.

### RL-630 — 2026-12-14 — medoid details DECIDED (owner); stage-4 analysis script started
Owner: "I approve the medoid details; start writing the analysis script". Mean agreement over all other seeds of the mode
(passing the vetoes or not); two largest modes of equal size → flagged to the owner. Owner's clarification question
answered: the medoid is one fitted seed as the optimiser left it (no averaging, no consensus); the average membership over
seeds (step 5) is a separate description.
`fit/stage4_analysis.py` written (saved fits only; the owner submits `fit/slurm/stage4_analysis.sh`, 16 cores, ≤ 4 h).
Steps 1–6 of the spec (step 7 postponed, O6): vetoes and gate per seed (ghost, alignment and gate read from
`_aggregate_aligned.json`; T1 and mono-domain from each fit) with the O9 flag; Track A/B chance-adjusted for all
4,950 pairs per approach (all facets, as the gate); the decided mode rule (normalised purity, journals excluded, joint
match, founding-seed clustering in loss order, modes ≥ 5) with revisions 1–6 (cosine and norm ratio, zero-mass flag,
row-shuffle null of the whole procedure, aligned numbering with the count of non-identity permutations, supplements to
the minimum, 100 random orders, leave-one-out empirical coverage with the top-up flag); also joint-vs-own matching,
cycle consistency over 2,000 triples and leave-one-facet-out clustering; the medoid of the largest mode among seeds
passing the four vetoes, with gate status, the lowest-loss passing seed and the overall medoid beside it; step 4
contents with the distribution over seeds (c_r, p_r, s_r, community mass, domain presence, off-diagonal share, T1
margins, genre share, journal-shaped (RL-444 flag), team-shaped and closure for approach 2); step 5 entity certainty
(own matching to the reported model, p̄, SE, main-community share, weighted and unweighted, by tie-count band);
step 6 cross-approach agreement (reported pair, all 10,000 pairs, within-approach yardstick), derived person
memberships, coherence and idea correlation. Smoke test on 4 unconverged 25-epoch fits (`--test`): all steps run,
11 s. **Interpretation to confirm with the owner:** eligibility for the medoid = the four vetoes (§4); the stability
gate is reported for the medoid and flagged if failed, not used to exclude (§2.4 wording differs).

### RL-631 — 2026-12-14 — steps 4–6 reported for all seeds and for seeds passing the vetoes (owner DECIDED)
Owner asked whether the literature discusses if seeds failing a criterion should take part in other measures. Found:
filtering before combining (Degasperi et al. 2020 Nature Cancer, RTOL fit filter; Fern & Lin 2008 ensemble selection)
vs keeping all runs and describing or weighting them (Kopelman et al. 2015 CLUMPAK modes; Yao, Vehtari & Gelman 2022
stacking). None treats substantive validity vetoes; pong's (Behr et al. 2016) representative-run rule not verified.
Recommendation accepted (owner: "Yes, add the with/without veto-failing seeds column"): steps 4–6 of
`fit/stage4_analysis.py` now report every quantity over seeds twice — all converged seeds and seeds passing the four
vetoes — with the difference of means and the seed SD over all seeds as yardstick (step 5: change of p̄ per entity
against the SE; step 6: pairs of two passing seeds, SD over pairs; derived person memberships rerun on passing seeds).
Landscape (modes, medoid agreement) keeps all converged seeds; eligibility for the reported model stays the four
vetoes. Smoke-tested (one seed forced to fail T1). Gate-eligibility question (§4 vs §2.4) still open.

### RL-632 — 2026-12-14 — stability gate becomes a fifth veto for the reported model (owner DECIDED)
Owner asked whether the stage-4 gate works as before; answered: same rule and code (`measures.stability` via
`aggregate.group_checks`, read from `_aggregate_aligned.json`): a seed passes if its mean Track A and mean Track B over its
pairs both exceed the largest chance value (rows shuffled) among those pairs; only change: 99 pairs per seed instead of 4
(stages 1–3), so a less noisy mean and a slightly higher chance bar. Owner: "if a medoid fails the stability [gate], it is a
reason to think about the method quality rather than report the model, therefore I would consider having it as a veto".
Implemented in `fit/stage4_analysis.py`: eligibility = ghost, alignment, T1, mono-domain and the gate; the passing set of
steps 4–6 (RL-631) uses the same five; method-quality flag to the owner if the seed with the highest mean agreement in the
largest mode fails the gate or no seed of that mode passes. Spec §4 updated (settles the §2.4/§4 wording). Smoke-tested
with a forced gate failure (seed skipped, flag raised). Still NOT submitted.

### RL-633 — 2026-12-14 — flag behaviour confirmed; selection record of the reported model (owner DECIDED)
Owner: "When the flag fires, the script still reports the next eligible seed of the mode, with the flag beside it. - this
is the desired behaviour. At the same time, I think it is also important to know if the reported model is the one
originally selected or it was not the first choice, so we should know which models were flagged/rejected by vetos".
`fit/stage4_analysis.py` step 3 now records, per approach: first-choice seed, whether the reported model is the first
choice, its rank in the mode, the seeds rejected before it (with failing vetoes), the full ranking of the largest mode
(mean A_adj in the mode, loss rank, vetoes failed, chosen), and the lowest-loss seed overall with any veto it fails; step 1
lists the failing seeds of each check. The log prints the selection line. Spec §4 updated. Smoke-tested (forced gate
failure: "NOT the first choice (rank 2); rejected before it: seed 1 (gate)"). Still NOT submitted.

### RL-634 — 2026-12-14 — stage-4 analysis submitted (owner)
Job 26467629 (`fit/slurm/stage4_analysis.sh`, 16 cores), started 20:57. Estimate from per-part timings on the smoke fits
(same data sizes): pass 1 0.6 s per fit, pass 2 0.3 s, 0.12 s per seed pair (9,900), 0.11 s per cross-approach pair
(10,000), on 16 workers ≈ 3 min; serial parts (entity certainty ≈ 1 s per seed, derived person memberships over ≈ 15,000
seed pairs twice, random orders, coverage) ≈ 5–10 min; total ≈ 15 min, ≤ 30 min.

### RL-635 — 2026-12-14 — stage-4 analysis finished; RUN_LOG restored
Job 26467629 finished at 21:03 (≈ 6 min), error log empty; outputs in `fit/results/stage4/` (json, log, 4 figures,
pair-matrix npz). **Record repair:** the commits of RL-632 (c6b1491), RL-633 (fcc4f71) and RL-634 (c5ad867) each
replaced this file with the new entry only instead of appending it (a writing error on my side), so from c6b1491 onwards
the file held one entry. Restored: the intact file of dcb595b (RL-001 … RL-631, 9,060 lines, prefix checked identical)
followed by the RL-632, RL-633 and RL-634 entries taken from those commits, unchanged. Other record files checked over
the same commits (M1_PROGRESS, design doc, stage-4 spec, ROLLING_NOTES, the analysis script): sizes grow steadily, not
affected.

### RL-636 — 2026-12-14 — stage-4 steps 1–2 measured (job 26467629)
`fit/results/stage4/stage4_analysis.{json,log}`, figures `stage4_landscape_a{1,2}.png`; mode-centre comparison by a
scratch script on saved fits (not committed). **Step 1:** 100/100 converged per approach; failing seeds 0 for ghost,
alignment, T1, mono-domain and the gate in both approaches; within-fit alignment non-identity permutations 0. Margins:
gate, seed mean Track A 0.615–0.794 / 0.785–0.827 (approach 1 / 2) vs largest chance 0.392–0.405 (smallest margin 0.22 /
0.39), Track B smallest margin 0.29 / 0.46; alignment observed 0.533–0.551 / 0.527–0.544 vs shuffle 95th ≤ 0.265, gap
≥ 77.6 / 86.9 seed SDs; two-domain communities 4/4 in every seed; T1 minimum margin 0.499998 in every seed because
every fitted core (all relations) is diagonal (off-diagonal cells at the 1e-7 floor, share of reconstructed tie weight
≈ 1e-6; as RL-280) — T1 cannot fail for such fits. **Step 2:** A_adj (model level) median 0.659 / 0.702; article A_adj
median 0.681 / 0.699 vs stage 2 same hold-out group 0.671 / 0.681 (RL-497; different entity set and hidden ties there).
Same-solution share 0.904 / 1.000; null (rows shuffled) d 0.79–0.82 / 0.78–0.84, never ≤ 0.5, no null community ≥ 0.5.
Approach 2: one family of 100 (d max 0.401). Approach 1: clusters 95 + 5 = two modes (second: seeds 79, 89, 72, 31, 11;
loss ranks 52, 69, 73, 80, 94; 5 %, exact CI 1.6–11.3 %); d within 0.26–0.43, between 0.66–0.80; A_adj within main
0.659 (SD 0.022), within second 0.676, between 0.368 (SD 0.024); unchanged under 100 random orders and under each
facet left out. Centre 83 vs centre 79, normalised purity article 0.55/0.71/0.42/0.59, author 0.55/0.68/0.33/0.46,
child 0.65/0.77/0.39/0.68, organisation 0.49/0.68/0.31/0.41, parent 0.61/0.78/0.54/0.74, journal 0.54/0.75/0.38/0.44
(communities 0–3, main-centre numbering): community 1 is shared; community 2's child membership is split 0.48 to
community 0 and 0.27 to its partner, its author / organisation membership 0.40 / 0.41 to community 0; community 3's
author / organisation / article membership 0.43 / 0.44 / 0.38 to community 2's partner. The same pattern holds for all
five second-mode seeds. Training loss, second vs main mode: +0.71 (0.74 seed SD; 0.043 % of the lowest); Mann–Whitney
p = 0.068. Forced-match share 0.096 of pairs (exactly the 475 between-mode pairs) on article/author/child/organisation,
0.005 on parent; approach 2 0. Cycle consistency 1.000 / 1.000. Empirical coverage 1.00 / 1.00 → top-up does not fire.
**Gap:** spec §3.5 (if modes exist: entity measurements within each mode, medoid of every other mode beside the
reported one) is not implemented in `fit/stage4_analysis.py`; steps 4–6 of approach 1 therefore pool both modes.

### RL-637 — 2026-12-14 — per-mode measurements (spec §3.5) added to the stage-4 analysis (owner DECIDED)
Owner: "Yes, add the per-mode measurements to the script" (after RL-636: approach 1 has two modes, 95 + 5 seeds).
`fit/stage4_analysis.py`: helper `by_modes` (quantity within each mode, all / passing seeds of the mode; each other mode
minus the main mode with the main-mode seed SD and the SE of the difference as yardsticks; SD or SE at round-off level
→ n/a); step 3 `mode_groups`, `other_mode_medoids` (medoid by the §4 rule, reference seed if none eligible, A_adj and d
with the reported model, A_adj within / between modes, loss vs main mode); step 4 `by_mode` (every per-seed quantity)
and `other_mode_medoids` (contents as the reported model); step 5 `mode_entities` (within a mode, seeds matched on their
own to the mode's reference; between modes in the reported model's numbering: largest |Δp̄| per entity and whether the
main community of p̄ differs, against 200 draws of as many main-mode seeds vs the rest of the main mode; arrays
`…__mode_<seed>` in the RDS npz); step 6 `by_mode` (cross pairs, reference vs reference and derived person memberships
per combination of modes; within-mode A_adj as yardstick) and coherence / idea correlation by mode; figure
`stage4_mode_difference_a{a}.png`; log lines for other modes and the step-4 / step-5 mode differences. Smoke tests:
(i) 14 fits (2 smoke seeds × 3–4 perturbed copies per approach, minimum mode size 3, threshold 0.15): modes 4 + 3 in
both approaches, all blocks written, step-5 within-mode main share 1.00 vs 0.87 over all seeds, figure checked; (ii) the
earlier gate smoke test without modes: output identical except the new keys (None). First-run outputs kept in
`fit/results/stage4/job26467629/`. Expected run time ≈ 8–10 min (extra: two derived-person runs, step-5 draws).
Spec §3.5 updated. Not yet submitted.

### RL-638 — 2026-12-14 — stage-4 rerun (job 26472982) and step 3 measured
Rerun with the per-mode measurements (RL-637): 8 min, error log empty; steps 1–6 identical to job 26467629 (0 differing
values, pair matrices identical); new blocks only. **Step 3.** Approach 1: reported model seed 97 = first choice of the
95-seed mode (mean A_adj in mode 0.681, rank 1 of 95; next 0.680, 0.677, 0.675, 0.674); loss rank 33, +0.120 % over the
lowest (2.09 seed SD; seed SD 0.956), −0.034 % vs the median; mean A_adj over all 99 others 0.665 (99th percentile).
Lowest-loss seed 83 (passes the vetoes, main mode): A_adj with 97 0.669 (66th percentile of main-mode pairs), d 0.320.
Lowest data loss = lowest total loss (83). Medoid over all seeds = 97. Second mode (seeds 11, 31, 72, 79, 89): medoid
seed 31 (mean A_adj in mode 0.684; loss rank 80, +0.196 %), A_adj with 97 0.374, d 0.722; A_adj within mode 0.676,
within main 0.659, between 0.368. Loss, second minus main mode: +0.714 = 0.74 main-mode seed SD = 3.13 SE of the
difference (SE 0.228; Mann–Whitney p 0.068, RL-636) — on average slightly higher, inside the main mode's spread.
Approach 2: reported model seed 64 = first choice (mean A_adj 0.717, rank 1 of 100; next 0.716, 0.714); loss rank 15,
+0.037 % (0.82 seed SD; seed SD 0.713); lowest-loss seed 7: A_adj with 64 0.734 (98th percentile of pairs), d 0.275.
No veto rejections, no method-quality flag, no equal largest modes in either approach. Sensitivity of the medoid choice
(scratch, saved pair matrices): gap between ranks 1 and 2 in mean agreement 0.0015 / 0.0012 vs bootstrap-over-seeds SD
0.0016 / 0.0013 (rank 1 stays first in 80 % / 85 % of resamples); mutual A_adj of the top five 0.671–0.713 /
0.721–0.749, above the median pair (0.661 / 0.702).

### RL-639 — 2026-12-15 — approach 1: reported model (seed 97) vs second-mode medoid (seed 31) (scratch, saved fits)
Owner asked how far the selected main-mode solution and the most central second-mode solution differ. Scratch script
(`s4_medoid_compare.py`, not committed; ≈ 15 s, 6 workers): weighted memberships (C2), active entities; joint matching
as the mode rule (journals excluded); yardsticks 97 vs each of the 94 other main-mode seeds and 31 vs the other 4
second-mode seeds. **Agreement** (A_adj, chance from one row shuffle): model 0.378 (main 0.685, 5–95 % 0.653–0.704,
min 0.628; second mode 0.676–0.687); article 0.387 (main min 0.654), author 0.276 (0.545), organisation 0.270 (0.515),
journal 0.366 (0.590), child 0.492 (0.725), parent 0.487 (0.709). **Main community differs** (weighted / unweighted):
article 0.465 / 0.471 (main median 0.215, max 0.245), author 0.548 / 0.537 (0.298, 0.337), organisation 0.552 / 0.554
(0.296, 0.329), journal 0.484 / 0.469 (0.254, 0.310), child 0.376 / 0.394 (0.151, 0.211), parent 0.368 / 0.357 (0.154,
0.207). **Communities** (97 numbering; 31's matched columns): normalised purity article 0.50/0.70/0.43/0.56, author
0.52/0.67/0.28/0.41, organisation 0.46/0.65/0.28/0.38, journal 0.61/0.76/0.38/0.43, child 0.62/0.79/0.40/0.69, parent
0.60/0.75/0.54/0.75 (main-mode minima 0.63–0.88). Membership flow (share of 97's community k landing in 31's matched
communities): community 2 → 0: child 0.49, author 0.43, organisation 0.40, article 0.29; community 3 → 2's partner:
author 0.49, organisation 0.51, journal 0.49, article 0.40; community 1 stays 0.56–0.67. Sizes (share of membership),
97 → 31: article c2 0.23 → 0.34, c3 0.35 → 0.25; author c2 0.18 → 0.29, c3 0.31 → 0.22; child c2 0.24 → 0.13, c0 0.33 →
0.37, c3 0.19 → 0.25 (main-seed SD of each ≈ 0.01). Community mass (mean over relations) 97 0.27/0.23/0.21/0.29, 31
0.27/0.22/0.26/0.25; 31's partner of community 2: author×article 0.31, author×affiliation 0.29, article×journal 0.33,
child×article 0.17, parent×child 0.18 (SD over main seeds ≤ 0.01). Domain presence of that community: semantic 0.70 vs
0.92, social 1.24 vs 0.81 (SD ≈ 0.03). Own-facet matching gives the same permutation except organisation and does not
lift communities 2/3 above 0.5 → a recombination, not a relabelling. **Ties** (tie-weighted mean co-membership on observed
ties, 97 / 31 / main 5–95 %): parent×child 0.572 / 0.564 / 0.566–0.574; child×article 0.541 / 0.551 / 0.536–0.546;
author×article 0.772 / 0.773 / 0.757–0.778; author×affiliation 0.763 / 0.751 / 0.730–0.769; article×journal 0.468 /
0.457 / 0.454–0.478. Correlation of tie co-membership 97 vs 31 (vs 97 vs main seeds, minimum): 0.739 (0.879), 0.712
(0.839), 0.282 (0.454), 0.476 (0.527), 0.608 (0.739). **Fit per relation** (unweighted relation loss, 31 − 97, in main
seed SD): parent×child +6.31 (+4.8), child×article +2.53 (+1.3), author×article −3.33 (−2.7), author×affiliation −0.75
(−0.3), article×journal −0.49 (−0.7); total loss +1.28, data loss +1.46. Figure (provisional, not committed):
scratch `s4_medoid_97_vs_31.png`. New combination flagged to the owner: correlation of tie co-membership between two
fits (proposal, not adopted).

### RL-640 — 2026-12-15 — tie co-membership correlation adopted; change between modes by sharpness and for the top-50 loadings; stability within each mode (scratch, saved fits)
**Owner decision** (2026-12-15, verbatim): "I approve the proposed concept Correlation of tie co-membership between two
fits." Recorded in GLOSSARY.md (measures on membership distributions) and in `plans/ticket107_layer2/stage4_analysis_spec.md`
(§3.5, "Reported model vs another mode's medoid"; not yet in `fit/stage4_analysis.py`).
**Owner question 2**: does the change between modes concern sharply placed entities or already mixed ones? Scratch script
`s4_sharpness_stability.py` (not committed; ≈ 9 s; 103 comparisons), approach 1, weighted memberships (C2), active
entities, joint matching as the mode rule (journals excluded). Sharpness = an entity's largest weighted membership in the
reference seed (Gini ranks entities the same, Spearman 0.99–1.00). Per sharpness bin: share of entities whose main community
differs (and mean JS distance), reference 97 vs the 94 other main-mode seeds ("within"), 97 vs the 5 second-mode seeds
("between"), 31 vs the other 4 second-mode seeds ("second", bins from 31's sharpness). Excess = between − within mean, in
within-mode seed SD. Articles (n per bin 13/84/179/188/1672 for <.40/.40–.55/.55–.70/.70–.85/≥.85): within 0.54/0.47/0.37/
0.31/0.17, between 0.68/0.53/0.58/0.62/0.41, excess +0.14 (1.2 SD)/+0.06 (1.3)/+0.20 (7.1)/+0.32 (11.1)/+0.24 (20.6).
Authors: excess +0.11 (1.9 SD) in <.40 rising to +0.27 (17.6 SD) in ≥.85 (n 7201). Organisations: +0.02 (0.3 SD) to +0.27
(18.1 SD, n 2106). Journals: +0.05 to +0.26 (0.5–10.7 SD). Child hyperedges: +0.19 to +0.23 in every bin (8–16 SD). Parent
hyperedges: +0.13 (2.1 SD) to +0.26 (12.5 SD). JS distance excess follows the same pattern. Interpretation: the change
between modes reaches sharply placed entities at least as much as mixed ones; relative to within-mode seed noise it is
largest among the sharp entities (mixed entities already change often within a mode). **Top-50 entities by loading
(column of U) per community in seed 97**: stay = share whose main community in the other seed is the matched one;
overlap = share in that seed's top-50 for the matched community; between / within (mean). Articles c0 stay 0.71/0.90,
c1 0.79/0.85, c2 0.24/0.90 (overlap 0.20/0.86), c3 0.93/0.94 (overlap 0.48/0.82). Authors c0 0.46/0.83, c1 0.67/0.74,
c2 0.35/0.98 (overlap 0.04/0.78), c3 0.48/0.80. Organisations c2 0.28/0.72, c3 0.22/0.68 (c0 0.52/0.68, c1 0.60/0.69).
Parent c2/c3 0.82/0.94–0.95. Child hyperedges' top loadings are mixed entities (mean sharpness 0.41–0.52); their top-50
overlap stays 0.87–0.90 between modes (c2 0.68) vs 0.94–0.96 within. Community 2's leading articles and authors are
replaced in the second mode.
**Owner question 3** (stability within each mode): second-mode seeds vs 31, by sharpness bin, are as stable as main-mode
seeds vs 97 (articles ≥.85: 0.19 vs 0.17; child ≥.85 0.12 vs 0.14; authors ≥.85 0.25 vs 0.26). From the RL-638 rerun
JSON: within-mode A_adj main 0.659 (seed SD 0.022), second 0.676 (10 pairs); approach 2 (one family) 0.702; step-5 main
share within main / second mode / approach 2: article 0.787/0.811/0.801, author 0.703/0.769/–, organisation
0.707/0.772/0.746, child 0.847/0.894/0.854, parent 0.845/0.880/0.851 (second-mode values inflated: with 5 seeds the
reference counts as 1/5). Cross-approach agreement (step 6 by mode): approach-1 main mode vs approach 2 A_adj 0.642 (9,500
pairs), second mode vs approach 2 0.397 (500 pairs). Reading given to owner: two internally reproducible solutions of
near-equal fit; robust = what both share (community 1, within-community tie share, most of the parent/child hierarchy,
four two-domain communities); mode-dependent = which social group goes with which topic area in communities 0, 2, 3; the
independently fitted approach 2 sides with the main mode. Hypothesis, not tested: the ambiguity enters through the
author/organisation side. Figure (provisional, not committed): scratch `s4_sharpness_stability.png`.

### RL-641 — 2026-12-15 — medoid comparison and sharpness / top-50 breakdown added to fit/stage4_analysis.py; correction of the "parent/child hierarchy robust" wording; cross-approach numbers restated
**Owner** (2026-12-15, verbatim): "you can add medoid comparison (RL-639) and this sharpness / top-50 breakdown to
fit/stage4_analysis.py". **Code**: new block `modes_compared` (functions `mc_prepare`, `mc_task`, `modes_compared`;
constants `TOP_N = 50`, `SHARP_EDGES = (0.40, 0.55, 0.70, 0.85)`); pass 1 now keeps per seed the TOP_N active entities
with the largest loading per facet and community, and the final loss per relation. Runs only when an approach has ≥ 2
modes and a reported model. Per other mode: reported model vs the mode's reference seed (medoid) — per facet A_adj (C4
entity set, as step 2), share whose main community differs (weighted, unweighted), normalised purity (joint and own
matching), flow, sizes, argmax transitions; community mass, domain presence, total / data / per-relation loss in main-mode
seed SD; tie-weighted co-membership and the correlation of tie co-membership (DECIDED RL-640); each against the reported
model vs every other main-mode seed (value, distribution, min, max, difference in seed SD). Sharpness bins and top-50:
within main mode / between modes / within the other mode, excess in main-mode seed SD and in SE of the difference (as
by_modes). Figure `stage4_modes_compared_a{a}_{mode}.png`, log lines "modes compared". **Smoke test** (scratch, the 14
perturbed RL-637 smoke fits, modes 4 + 3 per approach, 45 s): runs; the medoid fields equal the RL-639/640 scratch
functions exactly on the same pair (main community differs, purity per community, tie co-membership correlation and
within share, all facets and relations, both approaches); steps 1–6 identical to the RL-637 smoke output (only the output
path in step 5's note differs). Not yet run on the stage-4 fits: needs a rerun of the analysis job (owner submits;
estimated + ≈ 1–2 min on the 8-min job). **Answer to owner** (seeds): within each approach seeds 1–100 were each used
once (jobs_stage4.jsonl, no repeats); no two fits are identical (smallest whole-solution distance d between two seeds
0.256 approach 1, 0.211 approach 2; largest A_adj 0.714 / 0.751). **Correction** (my reply of RL-640 said "most of the
parent/child hyperedge hierarchy" is robust between modes — too strong). Measured (RL-639/640): the share of parent×child
tie weight inside communities is the same (tie-weighted co-membership 0.572 vs 0.564, main-mode 5–95 % 0.566–0.574); the
correlation of tie co-membership on parent×child ties is the highest of the five relations between modes (0.739; others
0.28–0.71) but below every main-mode pair (min 0.879); of sharply placed parent hyperedges (≥ 0.85) 0.32 change main
community between modes vs 0.12 within (+0.20, 14.6 SD), child 0.36 vs 0.14; top-50 parents of communities 2/3 stay 0.82
vs 0.94–0.95; seed 31 fits parent×child worse (+4.8 main-mode SD). Correct wording: the parent/child side changes least
between modes and keeps the same within-community tie share, but about a third of firmly placed parent and child
hyperedges change community. **Cross-approach agreement restated for the owner** (from the RL-638 rerun JSON, step 6 by
mode; step 6 not yet presented in full): A_adj approach-1 main mode vs approach 2 (9,500 pairs) model 0.642 (SD 0.019),
article 0.607, child 0.758, organisation 0.457, parent 0.753, journal 0.563; second mode vs approach 2 (500 pairs) 0.397,
0.370, 0.478, 0.264, 0.480, 0.297; within approach 2: model 0.698 (SD 0.021), article 0.697, child 0.777, organisation
0.630, parent 0.770; within approach 1 (all seed pairs, modes mixed) article 0.654, child 0.747, organisation 0.532,
parent 0.737; reported vs reported (97 vs 64) model 0.666. Derived person memberships (793 persons with ≥ 2 articles,
1 − mean JS): main mode vs approach 2 0.700, second mode 0.593, chance 0.397, approach-1 own derivation 0.820,
approach-1 seed pairs 0.760. **Owner asked** whether to run the same analysis for other stage-4 arms: stage 4 fitted only
the two approaches (one arm each, J2, r 0.3); the graded swap arms (stage4_swap.sh) are not yet fitted. Opinion given (not
decided): approach 2 has one family, so only the within-family part applies (cheap, gives it the same yardstick); the
swap arms have 10 seeds each, too few to estimate a 5 % mode (P(≥ 1 second-mode seed in 10) ≈ 0.40), so at most
classify each swap fit to the nearest stage-4 mode; earlier-stage approach-1 fits (stages 2/3) could show whether the
second mode is a property of the data rather than of the stage-4 settings.

### RL-642 — 2026-12-15 — sharpness / top-50 breakdown extended to a single family (approach 2); approach-2 numbers from scratch
**Owner** (2026-12-15, verbatim): "yes, extend sharpness / top-50 breakdown to approach 2's single family". **Code**
(`fit/stage4_analysis.py`): `modes_compared` now also runs for a one-family approach (all converged seeds as the group,
the reported model as reference) and always writes `within_main_mode` — per facet and sharpness bin the share whose main
community differs and the mean JS distance (distribution over the reported model's pairs), per facet and community the
top-50 stay / overlap, and the correlation of tie co-membership; figure `stage4_within_family_a{a}.png`; log line
"within <mode>". Skipped when there is no reported model (equal largest modes). Smoke tests (scratch, 14 smoke fits):
two-mode case identical to RL-641 except the new block (and step 5's output-path note); its within values equal the
"within main mode" columns of the other-mode block; one-family case (minimum mode size 5 → no mode) runs and draws the
figure. **Owner asked why a rerun is mentioned**: the stored stage-4 results (job 26472982) were made by the script before
RL-641/642, so the new blocks are not in `fit/results/stage4/`; the numbers presented so far for them come from scratch
scripts on the saved fits. Recommendation given: no rerun now; one rerun when the script is final (before the report).
**Approach 2, scratch** (`s4_sharpness_a2.py`, not committed, 9 s; reported model 64 vs the other 99 seeds; same
functions as RL-640): share whose main community differs by sharpness bin (< .40 / .40–.55 / .55–.70 / .70–.85 / ≥ .85,
mean ± seed SD; n of entities): article 0.55±0.12 (12) / 0.46±0.04 (87) / 0.34±0.03 (203) / 0.28±0.03 (191) / 0.16±0.01
(1643); organisation 0.56 / 0.40 / 0.33 / 0.24 / 0.22 (n 51 / 237 / 308 / 197 / 1718); journal 0.37 / 0.37 / 0.33 / 0.31
/ 0.19; child 0.34 / 0.20 / 0.12 / 0.07 / 0.13; parent 0.53 / 0.44 / 0.28 / 0.22 / 0.11. Approach 1 main mode (RL-640):
article 0.54 / 0.47 / 0.37 / 0.31 / 0.17; organisation 0.53 / 0.46 / 0.45 / 0.37 / 0.27; child 0.34 / 0.20 / 0.12 / 0.08
/ 0.14; parent 0.53 / 0.46 / 0.30 / 0.23 / 0.12. Same pattern in both approaches (mixed entities change most); the two
approaches differ only for organisations (approach 2 lower by 0.05–0.13 in the bins ≥ .40). Child hyperedges: the ≥ .85
bin changes more than the .70–.85 bin in both approaches (0.13 vs 0.07; not examined). Top-50 (stay / overlap, mean over
99 seeds): articles 0.84–0.93 / 0.78–0.86; organisations 0.58–0.74 / 0.70–0.81; parent 0.73–0.93 / 0.73–0.91; child
0.53–0.64 / 0.93–0.97 (top-loading child hyperedges are mixed, sharpness 0.42–0.52); journal 0.48–0.53 / 0.76–0.88. Figure
(provisional, not committed): scratch `s4_within_family_a1_vs_a2.png`.

### RL-643 — 2026-12-15 — step 4 (contents of the reported models) presented, from the RL-638 rerun JSON
Owner: "yes, present step 4". Read from `fit/results/stage4/stage4_analysis.json` (job 26472982) plus one scratch check (saved
fits): joint matching of reported model 64 (approach 2) to 97 (approach 1) on article/child/organisation/parent gives the
identity permutation (normalised purity per community 0.55–0.92; main community same: article 0.735, child 0.849,
organisation 0.638, parent 0.842, journal 0.719) → community numbers correspond across approaches. All 100 seeds pass the
vetoes (passing = all; differences 0). Reported models inside the seed 5–95 % range for every seed-summarised quantity.
**c_r rep (seed mean ± SD) / p_r / s_r rep** — approach 1: parent×child 0.077 (0.076 ± 0.0005) / 0.532 / 0.480;
child×article 0.091 (0.091 ± 0.001) / 0.310 / 0.332; author×article 0.089 (0.088 ± 0.002) / 0.069 / 0.072;
author×affiliation 0.136 (0.134 ± 0.004) / 0.069 / 0.111; article×journal 0.024 (0.024 ± 0.003) / 0.020 / 0.006.
Approach 2: parent×child 0.077 (0.077 ± 0.0004) / 0.580 / 0.597; child×article 0.090 (0.089 ± 0.001) / 0.338 / 0.404;
article×affiliation 0.063 (0.064 ± 0.002) / 0.041 / 0.035; article×journal 0.030 (0.028 ± 0.003) / 0.022 / 0.009;
article×article −0.181 (−0.183 ± 0.003) / 0.019 / −0.045 (known, RL-433/614; kept RL-615). **Community mass** (reported,
c0–c3): approach 1 parent×child .297/.248/.236/.219, child×article .301/.236/.225/.238, author×article .234/.221/.207/.338,
author×affiliation .309/.226/.165/.300, article×journal .189/.229/.237/.346, mean .266/.232/.214/.288; approach 2
parent×child .296/.247/.236/.221, child×article .294/.240/.224/.242, article×affiliation .179/.256/.199/.366,
article×article .141/.284/.167/.409, article×journal .158/.257/.217/.367, mean .213/.257/.209/.321 (per-community seed
distribution not in the script output). **Domain presence** semantic / social: approach 1 1.20/0.97/0.92/0.91 /
0.98/0.90/0.81/1.31; approach 2 1.18/0.97/0.92/0.93 / 0.64/1.06/0.78/1.52; four two-domain communities in every seed, both
approaches. **Off-diagonal share** 0.0000 and **T1 margin** 0.5000 (maximum) in every seed: consequences of the diagonal
fitted Z (RL-280), not data findings. **Genre share** per community approach 1 0.084–0.087 (seed max 0.087 ± 0.001),
approach 2 0.082–0.088 (0.088 ± 0.001), corpus 0.085 → no catch-all community. **Journal-shaped** 0 in every seed (both);
reported models 2 associated communities each (largest journal 0.16 / 0.15); RL-444 contingency not fired.
**Team-shaped** (approach 2) 0 in every seed; 2 associated, largest co-author group 0.13. **Closure ratio article×article**
reported 1.000, seeds 1.03 ± 0.07 (0.93–1.17); reported model's other relations: parent×child 1.12, child×article 0.96,
article×affiliation 1.06, article×journal 0.94 (approach 1: 1.13 / 0.96 / author×article 1.06 / author×affiliation 1.18 /
article×journal 0.95). **Approach 1 by mode** (second minus main, all others < 3 seed SD): largest genre share +0.0048
(0.087 → 0.092; 8.5 seed SD, 22 SE); realised share author×article +0.0053 (4.6 SD); captured share parent×child −0.0014
(4.1 SD); captured share author×article +0.0059 (3.6 SD). Seed 31: four two-domain communities; community 3 genre share
0.092.

### RL-644 — 2026-12-15 — owner question: how the degree-only reference works and how far losses of different models can be compared (explanation; two checks)
Owner: "please remind me how does the degree only benchmark work and how the comparicent with it works on the model and
research level. to what extent can we compare these losses, given they apparently losses of different models or we still
can compare them as they compare the reconstructions against the same observed data?" Explanation given (GLOSSARY E11 +
`d1_analysis.degree_only_loss`): reference cell value s_i s_j / S on each relational matrix's weighted, normalised tie
values; loss computed by the training loss's own function (generalised KL, β = 1) on the same cells; c_r = 1 − L_r(fit) /
L_r(degree-only) is a deviance-based R² with the degree model as the null instead of a constant mean (cf. Cameron &
Windmeijer 1996, JBES 14(2):209–220: proportionate reduction in KL divergence). **Check 1** (scratch, 2-s): the degree-only
reference equals the best one-community (rank-1) fit under generalised KL when every cell is fitted (random 30 × 20 matrix:
522.349 both; multiplicative updates from a random start); at stage 4 every cell is fitted except article×article's
diagonal. **Check 2** (saved fits 97 and 64): the matrices both approaches share are identical — parent×child 231,223 ties,
Σx 447.64, L_deg 3835.04; child×article 175,086, 383.98, 2236.55; article×journal 2,132, 46.17, 214.49 — so their c_r are
comparable across approaches. Fitted losses (97 / 64): parent×child 3541.3 / 3538.3, child×article 2033.6 / 2035.7,
article×journal 209.4 / 208.0; approach-1 only author×article 681.1 (L_deg 747.5), author×affiliation 646.5 (748.6);
approach-2 only article×affiliation 383.9 (409.7), article×article 218.9 (185.3). Limits stated: raw losses not comparable
across matrices; c_r is in-sample at stage 4 (no hidden cells), so it describes the fit — held-out evidence is from stages
2–3; the reference is fitted per matrix with its own totals while the model shares memberships across matrices (hence c_r
can be negative); descriptive, no likelihood-ratio test (tie values weighted and normalised, models not nested jointly);
the word-similarity term is not part of L_r.

### RL-645 — 2026-12-15 — uniform-model loss (owner-approved reference) and step 5 (entity certainty) presented
**Owner** (2026-12-15, verbatim): "yes, compute the uniform-model loss, then present step 5". **Uniform model**: every
fitted cell = S ÷ number of fitted cells (the generalised-KL-optimal constant); loss by the training loss's own function on
the same cells as the degree-only reference. Scratch `s4_uniform_loss.py` (not committed; saved fits, seconds). Shares of
the uniform loss removed (activity = degree-only; fit = reported model; communities = (L_deg − L_fit)/L_unif; seed SD of
L_fit/L_unif): approach 1 parent×child 0.118 / 0.185 / 0.068 (0.0004); child×article 0.188 / 0.261 / 0.074 (0.0007);
author×article 0.021 / 0.108 / 0.087 (0.002); author×affiliation 0.092 / 0.216 / 0.124 (0.004); article×journal 0.219 /
0.238 / 0.018 (0.003). Approach 2 parent×child 0.118 / 0.186 / 0.068; child×article 0.188 / 0.260 / 0.073;
article×affiliation 0.098 / 0.155 / 0.057 (0.002); article×article 0.288 / 0.159 / −0.129 (0.002); article×journal 0.219 /
0.243 / 0.024. L_unif: parent×child 4346.8 (3.52e9 cells), child×article 2752.7, author×article 763.3, author×affiliation
824.6, article×journal 274.8, article×affiliation 454.4 (5,280,633 cells: 2,103 fitted rows), article×article 260.3. Not
in `fit/stage4_analysis.py`. **Step 5** (RL-638 rerun JSON): entity set = 100 % of entities in every facet. Main share
(mean; q5 / q25 / median): approach 1 all seeds article 0.775 (0.22/0.66/0.86), author 0.691 (0.17/0.53/0.76),
organisation 0.695 (0.16/0.54/0.78), journal 0.738 (0.22/0.64/0.80), child 0.836 (0.31/0.76/0.95), parent 0.835
(0.29/0.76/0.95); main mode only 0.787 / 0.703 / 0.707 / 0.749 / 0.847 / 0.845; approach 2 article 0.801
(0.21/0.69/0.91), organisation 0.746 (0.16/0.59/0.84), journal 0.760 (0.17/0.64/0.84), child 0.854 (0.32/0.79/0.98),
parent 0.851 (0.32/0.79/0.97). Largest SE of p̄ 0.014–0.034; largest p̄ 0.70–0.84 (child 0.70/0.72 with main share
0.84/0.85: mixed but stable). Placed share A1 / A2: article 0.74 / 0.67, author 0.85, organisation 0.98 / 0.60 (not
comparable, RL-609), journal 0.82 / 0.76, child 0.77 / 0.78, parent 0.44 / 0.46. Weighted vs unweighted main share ≤ 0.02
apart. By tie-count band: flat except articles with 4–7 ties (0.65 / 0.67 vs 0.78 / 0.81 with 8+). Approach 1 histograms
for authors/organisations peak just below 1 (second-mode seeds). Between modes (RL-638) main community of p̄ differs
0.33–0.47 vs draws q95 0.08–0.14.

### RL-646 — 2026-12-15 — RL-645 Table 1 re-explained (owner: columns obscure, "Fit" misleading; no dropped words)
Owner: "Please reexplain c0lumns in table 1. it is especially obscure and misleading what is behing the Fit … also please do
not drop words." Re-explanation only, no new numbers: three models predict every fitted cell of a relational matrix
(uniform: S ÷ number of fitted cells; degree-only: s_i s_j / S; fitted: Σ_k U_row[i,k] · Z_r[k,k] · U_col[j,k]), each scored
by generalised KL against the same observed cells; the RL-645 columns renamed as (a) reduction of the degree-only model's
loss relative to the uniform model's loss, (b) reduction of the fitted model's loss relative to the uniform model's loss,
(c) = (b) − (a), the further reduction from the degree-only to the fitted model in units of the uniform loss, with
c_r = (c) ÷ (1 − (a)); stated that (a)+(c) is an accounting along the path uniform → degree-only → fitted, not a split of
the fitted model into an "activity part" and a "community part" (the fitted model does not contain the degree-only model;
article×article (c) < 0). Writing rule saved for future replies.

### RL-647 — 2026-12-15 — Step 6 presented: the two approaches side by side (no computation; saved results of job 26472982)
Owner: "yes, present step 6". From `fit/results/stage4/stage4_analysis.json` step6, K 4, 100 seeds per approach.
- Cross-approach A_adj (matched on article, child, parent, organisation; journal scored): reported vs reported 0.666; approach-1
  main mode × approach 2 (9,500 pairs) model 0.642 ± 0.019; per facet child 0.758, parent 0.753, journal 0.563, article 0.607,
  organisation 0.457. Against within-approach values (approach-1 median over seed pairs / approach-2 mean ± SD): child 0.776 /
  0.777 ± 0.026, parent 0.766 / 0.770 ± 0.028, journal 0.608 / 0.621 ± 0.027, article 0.681 / 0.697 ± 0.021, organisation
  0.559 / 0.630 ± 0.022 → gaps −0.8 / −0.6 / −1.9 / −4.0 / −6.3 approach-2 SD (hyperedges reproduce across approaches; articles
  and organisations, whose relational matrices differ, less). Second mode × approach 2 (500 pairs) 0.397 ± 0.026.
- Derived person memberships (793 persons ≥ 2 articles; 1 − mean JS): main mode cross 0.700, chance 0.397, approach-1 own
  derivation 0.820, approach-1 seed pairs 0.760; chance-adjusted 0.503 vs 0.602 (84 %); second mode cross 0.593 (adj 0.346);
  tie-value weighting changes nothing (≤ 0.001). SD over pairs not stored (noise yardstick n/a).
- Coherence, reported model, degree-corrected excess (relative): approach 1 author 0.178 (+68 %), journal 0.055, organisation via
  authors 0.024, idea 0.022 (+8 %); approach 2 co-author tie 0.405 (+143 %; same 1,107 pairs, fitted directly as article×article
  cells, so not a fair quality comparison), journal 0.058, organisation 0.055, idea 0.017 (+6 %). Seeds: idea main mode 0.0221 ±
  0.0008 vs approach 2 0.0160 ± 0.0008 (≈ 7.5 SD); idea correlation 0.162 ± 0.005 vs 0.130 ± 0.004 (6–7 SD); journal 0.057 ±
  0.005 vs 0.069 ± 0.006 (≈ 2 SD). 56 % of all article pairs share a child hyperedge, so idea excesses are small by construction.
- Approach-1 second minus main mode: idea uniform excess −0.0144 (−10.5 main-mode seed SD), degree −0.0059 (−7.1), idea
  correlation −0.023 (−4.4); journal −0.8, author +0.5, organisation +0.2 SD. Second mode differs on the semantic side only; its
  idea coherence equals approach 2's level but it does not reproduce approach 2's memberships.
- Robustness statements RL-618 1 and 3 (approved RL-619) and statement 2 (accepted RL-618) restated unchanged; notation
  U_article only. Stage 4 consistent with statement 2.
Next offered: finalise the script (uniform-model loss, SD over pairs for person agreement), then one owner-submitted rerun.

### RL-648 — 2026-12-15 — Step-6 questions answered; uniform-model loss and person-agreement SD added to the stage-4 script (no fits)
Owner's questions on RL-647: (1) derived person memberships use approach 2's fitted article memberships (U_article weighted by
community mass, fitted on all four approach-2 relational matrices) averaged over each person's articles with the observed
author×article tie values as weights; no other relational matrix enters the derivation step. (2) "idea correlation … more
informative" withdrawn (not measured); stated instead: uniform-null excess = (1 − s)(L − M), s = 0.561 the idea pairs' share of
all article pairs, so linked-minus-unlinked co-membership L − M = 0.066 (approach 1) / 0.041 (approach 2); idea excess and idea
correlation order approaches and modes the same way. (3) "less alike" = second-mode vs main-mode fits: degree-corrected idea
excess 0.0162 vs 0.0221 (−7.1 main-mode seed SD); idea correlation 0.139 vs 0.162. (4) "−4 SD" = gap (cross-approach minus
mean within-approach A_adj) ÷ SD over approach-2 seed pairs of that facet's A_adj (articles −0.083 / 0.021); spread of one pair,
not an SE. (5) Table 2 has all / main-mode / second-mode rows (9,900 / 9,405 / 495 pairs; same-seed-number pairs skipped, from
stage 3); the "84 %" is the main-mode row.
Owner: "you can add the extra reporting as you proposed" → `fit/stage4_analysis.py`: step 4 block `uniform_model` (L_unif per
relational matrix; (a) 1 − L_deg/L_unif, (b) 1 − L_fit/L_unif per seed and reported, (c) = (b) − (a)) and a summary log line;
step 6 person agreement with SD over pairs/seeds (`fit/stage3_analysis.py` `author_readings(..., sd=False)`, stage-3 output
unchanged). Smoke test (12 test fits): (a) equals RL-645, c_r = (c)/(1 − (a)) to 6 decimals, all other output identical.
Spec §5 item 1 and §7 item 2 noted. Proposed (awaiting approval): linked-minus-unlinked co-membership difference as a step-6
measure. Final rerun: `fit/slurm/stage4_analysis.sh` (owner submits; current outputs of job 26472982 to be moved first).
