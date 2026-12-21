"""RL-692: protocol step 5 (study_1A_results/qualitative_analysis/protocol.md §4, step 5 "Describe, then label") — one reading file per community.
Owner 2026-12-18: "Please prepare the step-5 reading file per community on GitHub. Each community's excerpts and titles with their
traits, now with the community shown".
Inputs: key (RDS), assistant's final excerpt marks (RL-690) and title topic marks (RL-679/680), agents' Place/Framing majority codes
(study_1A_results/qualitative_analysis/titles_coded_agents.md), step-4 profiles (RDS, trait_profiles_rl691.json), the owner's own free-text codes
(coding_excerpts_1-4.md, coding_titles.md), trait names (traits.md), all article titles (fit/results/descriptives/titles.json).
Writes study_1A_results/qualitative_analysis/reading_community_{0..3}.md. Nothing is computed that RL-691 did not compute; the files only arrange material.
Usage (PhD_CNMF): python fullscale_pipeline/m1/fit/reading_files_rl692.py"""
import json, re, glob
R = '/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/'
Q = 'study_1A_results/qualitative_analysis/'
key = json.load(open(R + 'qualitative_key_rl664/KEY_do_not_open.json'))['items']
prof = json.load(open(R + 'trait_profiles_rl691/trait_profiles_rl691.json'))
alltitles = json.load(open('fullscale_pipeline/m1/fit/results/descriptives/titles.json'))['titles']

marks = {}
for l in open(R + 'qualitative_marks_rl686/assistant_marks_final.txt'):
    e, r = l.split(' ', 1); marks[e] = r.strip()
tt = {}
for l in open(R + 'qualitative_marks_rl679/assistant_marks_titles.txt'):
    t, *r = l.split(); tt[t] = ' '.join(x for x in r if x != '-') or '–'
agents = {}
for l in open(Q + 'titles_coded_agents.md'):
    m = re.match(r'^\| (T\d\d) \|[^|]*\| ([^|]*) \| ([^|]*) \|', l)
    if m: agents[m.group(1)] = (m.group(2).strip(), m.group(3).strip())
own_t = {}
for l in open(Q + 'coding_titles.md'):
    c = [x.strip() for x in l.split('|')]
    if len(c) > 6 and re.fullmatch(r'T\d\d', c[1]): own_t[c[1]] = c[3:7]   # topic, place, framing, note
own_e = {}; cur = None
for f in sorted(glob.glob(Q + 'coding_excerpts_*.md')):
    for l in open(f):
        m = re.match(r'^### (E\d{3})\s*$', l)
        if m: cur = m.group(1); own_e[cur] = []; continue
        if cur and re.match(r'^- (Name|Role|People|Comparison|Judgement|Note):', l): own_e[cur].append(l.rstrip()[2:])
        if l.startswith('## '): cur = None
assert len(own_e) == 160, len(own_e)
names = {}
for l in open(Q + 'traits.md'):
    c = [x.strip() for x in l.split('|')]
    if len(c) > 3 and re.fullmatch(r'[NRPCJ]\d[ab]?|TT\d', c[1]): names[c[1]] = re.sub(r' \((new|split)[^)]*\)', '', c[2])
for v in ('subject', 'means', 'AI', 'none'): names['TP:' + v] = 'Place in the title: ' + v
for v in ('capacity', 'neutral', 'promise', 'comparison', 'risk', 'question'): names['TF:' + v] = 'Framing of the title: ' + v

esc = lambda s: (s or '').replace('|', '\\|').replace('\n', ' ')
SETNAME = {'A': 'parent hyperedge (set A)', 'C': 'longer child hyperedge with an LLM term (set C)'}

for k in range(4):
    ex = {s: sorted([x for x in key if x['community'] == k and x['set'] == s], key=lambda x: -x['loading']) for s in 'AC'}
    ti = sorted([x for x in key if x['community'] == k and x['set'] == 'T'], key=lambda x: -x['loading'])
    t_of = {x['pmcid']: x['id'] for x in ti}; e_of = {x['pmcid']: x['id'] for s in 'AC' for x in ex[s]}
    L = [f'# Community {k} — reading file (protocol step 5)', '',
         f'**What this is.** The material selected for community {k} of the reported fit (approach 1, seed 97, Psychology data set, K = 4): '
         f'{len(ex["A"])} parent hyperedges (set A), {len(ex["C"])} longer child hyperedges with an LLM term (set C), each from a different article, '
         f'and the titles of the {len(ti)} strongest articles (set T). Selection (protocol §3): membership share in community {k} of at least 0.5, '
         f'community {k} the main community in at least 80 % of the other 94 fits of the dominant mode, ranked by loading (the value in column {k} '
         'of the factor matrix of the facet). The material is the **core** of the community, not its average member. The community is a latent '
         'dimension on which hyperedges and articles load together, not a set of texts. Community, set, rank and article are now shown.', '',
         '**What to write (protocol step 5).** In the boxes below, in this order: a description (up to 200 words) built from the shared traits, '
         'with at least three quotations from different articles; the excerpts that contradict it; the label, last. Edit on GitHub with the '
         'pencil, as with the coding forms. My own sketch is left out so that it does not steer the description.', '',
         '## Your description and label', '',
         '**Description** (up to 200 words):', '', '> ', '',
         '**Quotations** (at least three, from different articles; give the excerpt ID):', '', '1. ', '2. ', '3. ', '',
         '**Excerpts that contradict the description** (ID and why):', '', '- ', '',
         '**Label** (written last):', '', '> ', '',
         f'## Table 1. Trait profile of community {k}', '',
         '*How to read.* *Here*: number of excerpts (out of 40) or titles (out of 20) of community '
         f'{k} with the trait, by the assistant\'s marks (final cards, RL-690). *Other three*: the same count in the other three communities '
         'together (out of 120 excerpts or 60 titles). *Difference*: share here minus share in the other three, in percentage points, with its '
         '95 % interval (Newcombe hybrid score interval). *Shared*: the trait occurs in at least 5 articles here. *Reliable*: owner–assistant '
         'agreement kappa of at least 0.6 after the owner\'s corrections (0.6 rule, RL-691); "not tested" for Name, which was not marked in the '
         'forms. *Characteristic*: shared, reliable, and the interval lies above 0. Traits that are not reliable are only counts; they cannot '
         'be called characteristic. Title Place and Framing are the majority codes of three agents and were not tested either.', '',
         '| Trait | Name | Here | Other three | Difference [95 % interval] | Shared | Reliable | Characteristic |', '|---|---|---|---|---|---|---|---|']
    for kind in ('excerpts', 'titles'):
        for kk in [x for x in prof if x.startswith(kind + '|') and x.endswith(f'|{k}')]:
            t = kk.split('|')[1]; v = prof[kk]
            rel = 'yes' if v['reliable'] else ('not tested' if t[0] == 'N' or t[:3] in ('TP:', 'TF:') else 'no')
            ch = '**yes**' if v['characteristic'] else ''
            tag = f'**{t}**' if v['characteristic'] else t
            L.append(f'| {tag} | {esc(names.get(t, t))} | {v["x"]}/{v["n"]} | {v["x_rest"]}/{v["n_rest"]} | '
                     f'{100*v["diff"]:+.0f} [{100*v["lo"]:+.0f}, {100*v["hi"]:+.0f}] | {"yes" if v["shared"] else ""} | {rel} | {ch} |')
    L += ['', 'Full cards: [traits.md](traits.md).', '',
          '## Excerpts', '',
          '*How to read each card.* *Rank*: position by loading within the set (1 = strongest). *Article*: PMCID and the article\'s title; '
          '"also in the titles" when the same article\'s title is one of the 20 below. *Hyperedge*: the words the model worked with (groups '
          'separated by ·); for set C, the number of articles it occurs in. *Traits*: the assistant\'s final marks, in the order Name | Role | '
          'People | Comparison | Judgement (`-` = none); these are the marks counted in Table 1. *Your codes*: what you wrote in the coding forms.', '']
    for s in 'AC':
        L += [f'### Set {s}: {SETNAME[s]}', '']
        for r, x in enumerate(ex[s], 1):
            ttl = alltitles.get(x['pmcid'], '(title not found)')
            also = f' — also in the titles as {t_of[x["pmcid"]]}' if x['pmcid'] in t_of else ''
            na = f' (occurs in {x["n_articles"]} article{"s" if x["n_articles"] != 1 else ""})' if s == 'C' else ''
            L += ['---', '', f'#### {x["id"]} · set {s}, rank {r}', '',
                  f'**Article:** {x["pmcid"]} — *{ttl}*{also}', '',
                  f'**Hyperedge:** {x["hyperedge"]}{na}', '',
                  f'> *Before:* {x["before"] or "(none)"}', '>', f'> **Sentence:** {x["sentence"]}', '>', f'> *After:* {x["after"] or "(none)"}', '',
                  f'- **Traits:** {marks[x["id"]]}',
                  '- **Your codes:** ' + ' · '.join(own_e[x['id']]), '']
    L += ['---', '', f'## Table 2. The 20 titles of community {k}', '',
          '*How to read.* Titles of the strongest articles, ranked by article loading (1 = strongest). *Topic*: the assistant\'s TT marks '
          '(TT1 care and support; TT2 detecting states and traits; TT3 human cognition and language, and the LLM\'s own mind; TT4 interaction '
          'with AI in everyday life, learning and robots). *Place / Framing*: the majority codes of three agents (RL-674). *Your codes*: '
          'topic / place / framing as you wrote them in the title form (you coded 19 of the 80; the others say "not coded"). *Excerpt*: the excerpt in this file from the same article, if any.', '',
          '| Rank | ID | Title | Topic | Place / Framing | Your codes | Excerpt |', '|---|---|---|---|---|---|---|']
    for r, x in enumerate(ti, 1):
        o = own_t.get(x['id'], ['', '', '', '']); a = agents.get(x['id'], ('', ''))
        oc = (' / '.join(v or '–' for v in o[:3]) if any(o[:3]) else 'not coded') + (f' (note: {o[3]})' if o[3] else '')
        L.append(f'| {r} | {x["id"]} | {esc(alltitles.get(x["pmcid"], x.get("title", "")))} | {tt[x["id"]]} | {esc(a[0])} / {esc(a[1])} | '
                 f'{esc(oc)} | {e_of.get(x["pmcid"], "")} |')
    open(Q + f'reading_community_{k}.md', 'w').write('\n'.join(L) + '\n')
    print(k, 'excerpts', len(ex['A']), len(ex['C']), 'titles', len(ti), 'title-excerpt same article', sum(p in e_of for p in t_of))
