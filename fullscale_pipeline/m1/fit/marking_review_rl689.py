"""RL-689: owner's corrections to the round-3 marks (owner 2026-12-18) and recomputed agreement.
Owner: "where I made an error/oversight you can correct my evaluation and recompute". Corrections applied only where the owner said so:
  Comparison: E139 C2 -> C1 ("my oversight your choice was correct"); E106, E039, E066 C2 removed ("no benchmark named indeed"). E128 kept ("not sure").
  Role: R4 added where the assistant ticked it ("R4 - my oversights, your selections were correct"); nothing removed.
  People, layer 1 (evidence in the main sentence: "if true positives were in the main sentence - this is likely my oversight"): E051 P2, E124 P2,
    E083 P2, E050 P3, E098 P4.
  People, layer 2 (evidence only before/after: "likely I disregarded before and after context"): E013 P2, E124 P3, E050 P1, E106 P4, E139 P2,
    E019 P2, E039 P1, E005 P4.
Writes owner_marks_round3_corr1.json (layer 1) and _corr2.json (layers 1+2) next to OWNER.json.
Usage: python fit/marking_review_rl689.py OWNER_ROUND3.json"""
import json, sys, copy, os
own = json.load(open(sys.argv[1]))
A = json.load(open(sys.argv[1]))  # unchanged copy for checks
def setv(d, k, add=(), remove=(), to=None):
    t = [x for x in d[k]['t'] if x != 'none']
    if to is not None: t = list(to)
    t = [x for x in t if x not in remove] + [x for x in add if x not in t]
    d[k]['t'] = t or ['none']
c1 = copy.deepcopy(own)
setv(c1, 'Comparison|E139', to=['C1'])
for e in ('E106', 'E039', 'E066'): setv(c1, f'Comparison|{e}', remove=['C2'])
for e in ('E013', 'E124', 'E050', 'E127', 'E145', 'E160', 'E019'): setv(c1, f'Role|{e}', add=['R4'])
for e, p in (('E051', 'P2'), ('E124', 'P2'), ('E083', 'P2'), ('E050', 'P3'), ('E098', 'P4')): setv(c1, f'People|{e}', add=[p])
c2 = copy.deepcopy(c1)
for e, p in (('E013', 'P2'), ('E124', 'P3'), ('E050', 'P1'), ('E106', 'P4'), ('E139', 'P2'), ('E019', 'P2'), ('E039', 'P1'), ('E005', 'P4')):
    setv(c2, f'People|{e}', add=[p])
b = os.path.splitext(sys.argv[1])[0]
json.dump(c1, open(b + '_corr1.json', 'w'), indent=0); json.dump(c2, open(b + '_corr2.json', 'w'), indent=0)
n = lambda d: sum(d[k]['t'] != A[k]['t'] for k in d)
print('changed lines: layer1', n(c1), 'layers1+2', n(c2))
