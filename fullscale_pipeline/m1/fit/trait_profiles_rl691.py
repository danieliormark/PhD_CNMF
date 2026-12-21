"""RL-691: protocol step 4 (study_1A_results/qualitative_analysis/protocol.md §4) — trait counts per community after the key was opened.
Owner 2026-12-18: "yes, approve the 0.6 rule and open the key".
Inputs: key (RDS, KEY_do_not_open.json), assistant's final excerpt marks (RL-690, R7 dropped; owner-corrected round-3 values coincide with
them), assistant's title topic marks TT1-TT4 (RL-679/680), agents' Place/Framing majority codes (study_1A_results/qualitative_analysis/titles_coded_agents.md).
Shared: >= 5 articles in the community (excerpts out of 40, titles out of 20). Characteristic: shared, share higher than in the other three
communities together, 95% interval of the difference excluding 0, and the trait reliable (0.6 rule, RL-691: kappa >= 0.6 after the owner's
corrections; titles TT1-TT4 kappa from RL-681). Interval: Newcombe (1998) hybrid score interval for a difference of two proportions
(Wilson limits per side); the protocol's planning half-widths assumed the Wald interval, which fails at 0 % or 100 %.
Usage (PhD_CNMF): python fullscale_pipeline/m1/fit/trait_profiles_rl691.py OUT_DIR"""
import json, math, sys, re, os
R = '/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/'
key = json.load(open(R + 'qualitative_key_rl664/KEY_do_not_open.json'))['items']
comm = {x['id']: x['community'] for x in key}; sset = {x['id']: x['set'] for x in key}
marks = {}
for l in open(R + 'qualitative_marks_rl686/assistant_marks_final.txt'):
    e, r = l.split(' ', 1); marks[e] = set(r.replace('|', ' ').split()) - {'-'}
for l in open(R + 'qualitative_marks_rl679/assistant_marks_titles.txt'):
    t, *r = l.split(); marks[t] = set(r) - {'-'}
for l in open('study_1A_results/qualitative_analysis/titles_coded_agents.md'):
    m = re.match(r'^\| (T\d\d) \|[^|]*\| ([^|]*) \| ([^|]*) \|', l)
    if m:
        marks[m.group(1)] |= {'TP:' + m.group(2).strip()} | {'TF:' + v.strip() for v in m.group(3).split(';')}
EX = ['N1', 'N2', 'N3', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'P1', 'P2', 'P3', 'P4', 'C1', 'C2', 'C3', 'C4',
      'J1', 'J2', 'J3', 'J4', 'J5', 'J6a', 'J6b', 'J7']
TI = ['TT1', 'TT2', 'TT3', 'TT4'] + ['TP:' + v for v in ('subject', 'means', 'AI', 'none')] + \
     ['TF:' + v for v in ('capacity', 'neutral', 'promise', 'comparison', 'risk', 'question')]
RELIABLE = {'R4', 'R5', 'P1', 'P2', 'P3', 'P4', 'C3', 'J1', 'J3', 'J5', 'TT1', 'TT2', 'TT3', 'TT4'}
def wilson(x, n, z=1.959964):
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h
def newcombe(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2; l1, u1 = wilson(x1, n1); l2, u2 = wilson(x2, n2); d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
out = {}; lines = []
for kind, traits, ids in (('excerpts', EX, [i for i in comm if i[0] == 'E']), ('titles', TI, [i for i in comm if i[0] == 'T'])):
    N = {k: sum(comm[i] == k for i in ids) for k in range(4)}
    lines += [f'\n## {kind} (n per community: {N})', '| trait | ' + ' | '.join(f'c{k}' for k in range(4)) + ' |', '|---' * 5 + '|']
    for t in traits:
        row = []
        for k in range(4):
            x1 = sum(t in marks[i] for i in ids if comm[i] == k); n1 = N[k]
            x2 = sum(t in marks[i] for i in ids if comm[i] != k); n2 = sum(N.values()) - n1
            d, lo, hi = newcombe(x1, n1, x2, n2)
            shared = x1 >= 5; char = shared and lo > 0 and t in RELIABLE
            out[f'{kind}|{t}|{k}'] = dict(x=x1, n=n1, x_rest=x2, n_rest=n2, diff=d, lo=lo, hi=hi, shared=shared, characteristic=char,
                                         reliable=t in RELIABLE)
            row.append(f'{x1}/{n1} {d:+.0%} [{lo:+.0%},{hi:+.0%}]' + (' **C**' if char else ' s' if shared else '') + ('' if t in RELIABLE else ' (u)'))
        lines.append(f'| {t} | ' + ' | '.join(row) + ' |')
# sets A and C separately (excerpts)
lines += ['\n## excerpts by set (A parents out of 30, C children out of 10)', '| trait | ' + ' | '.join(f'c{k} A / C' for k in range(4)) + ' |', '|---' * 5 + '|']
for t in EX:
    lines.append(f'| {t} | ' + ' | '.join(f"{sum(t in marks[i] for i in comm if i[0]=='E' and comm[i]==k and sset[i]=='A')} / "
                                         f"{sum(t in marks[i] for i in comm if i[0]=='E' and comm[i]==k and sset[i]=='C')}" for k in range(4)) + ' |')
os.makedirs(sys.argv[1], exist_ok=True)
json.dump(out, open(os.path.join(sys.argv[1], 'trait_profiles_rl691.json'), 'w'), indent=0)
open(os.path.join(sys.argv[1], 'trait_profiles_rl691.md'), 'w').write('\n'.join(lines) + '\n')
nc = sum(1 for k, v in out.items() if v['reliable']); nchar = sum(v['characteristic'] for v in out.values())
print('\n'.join(lines)); print(f'\ncomparisons on reliable traits: {nc}; characteristic: {nchar}; expected by chance at 2.5% each: {0.025*nc:.1f}')
