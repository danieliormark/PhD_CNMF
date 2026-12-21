"""RL-681: parse the owner's marking form (study_1A_results/qualitative_analysis/marking_owner.md) into JSON.
A box counts as ticked when anything (x or 1) is inside the brackets; [] and [ ] are not ticks.
Usage: python fit/marking_parse_rl681.py OUT.json [FORM.md]   (RL-685: optional form path)   (run from the repo root)"""
import re,json,sys
L=open(sys.argv[2] if len(sys.argv)>2 else 'study_1A_results/qualitative_analysis/marking_owner.md').read().split('\n')
sec=None; cur=None; out={}; odd=[]
for i,l in enumerate(L):
    m=re.match(r'^## (\w+)',l)
    if m: sec=m.group(1); continue
    m=re.match(r'^\*\*\d+\. ([ET]\d+)\*\*',l)
    if m: cur=m.group(1); continue
    if l.lstrip().startswith('[') and cur:
        boxes=re.findall(r'\[([^\]]*)\]\s*(TT\d|[A-Z]\d[ab]?|none)',l)
        ticked=[lab for v,lab in boxes if v.strip()!='']
        vals=set(v.strip() for v,lab in boxes if v.strip())
        note=l.split('/',1)[1].strip() if ' / ' in l or '/ note' in l else ''
        # trailing text after last box label
        tail=re.split(r'\]\s*none',l)[-1].strip() if 'none' in l else ''
        key=(sec,cur)
        if key in out: odd.append(('dup',key))
        out[key]={'t':ticked,'note':tail,'vals':sorted(vals),'line':i+1}
json.dump({f'{a}|{b}':v for (a,b),v in out.items()},open(sys.argv[1],'w'),indent=0)
from collections import Counter
print(Counter(a for a,b in out)); print('values used',Counter(v for x in out.values() for v in x['vals']))
for (a,b),v in out.items():
    flag=[]
    if not v['t']: flag.append('EMPTY')
    if 'none' in v['t'] and len(v['t'])>1: flag.append('NONE+TRAIT')
    if v['note'] or flag: print(a,b,v['t'],flag,'|',v['note'][:300])
