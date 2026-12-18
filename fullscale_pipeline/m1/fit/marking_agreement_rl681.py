"""RL-681: owner vs assistant trait agreement. Per trait: 2x2 counts, % agreement, Cohen kappa with 95% bootstrap
interval (items resampled, 2000 draws, seed 680), positive agreement 2a/(2a+b+c); pooled = all item x trait cells of a question.
Modes: certain_only drops items the owner marked as unsure (>=2 ticks with a note, or a trait ticked with none); literal keeps all.
Usage: python fit/marking_agreement_rl681.py OWNER.json MARKS_DIR [round2|round3]   (RL-685: round2 = revised traits, round-2 marks; RL-688: round3 = final traits)   (assistant marks stay on RDS)"""
import json,random,sys
own=json.load(open(sys.argv[1])); M=sys.argv[2]
R2=len(sys.argv)>3 and sys.argv[3] in ('round2','round3'); R3=len(sys.argv)>3 and sys.argv[3]=='round3'
Q={'Role':['R1','R2','R3','R4','R5'],'People':['P1','P2','P3'],'Comparison':['C1','C2','C3'],'Judgement':['J1','J2','J3','J4','J5'],'Titles':['TT1','TT2','TT3','TT4']}
if R2: Q={'Role':['R1','R2','R3','R4','R5','R6'],'People':['P1','P2','P3'],'Comparison':['C1','C2','C3','C4'],'Judgement':['J1','J2','J3','J4','J5','J6','J7']}
if R3: Q={'Role':['R1','R2','R3','R4','R5','R6','R7'],'People':['P1','P2','P3','P4'],'Comparison':['C1','C2','C3','C4'],'Judgement':['J1','J2','J3','J4','J5','J6a','J6b','J7']}
if 'dropR7' in sys.argv: Q['Role'].remove('R7')   # RL-689: sensitivity, R7 abandoned
qi={'Role':1,'People':2,'Comparison':3,'Judgement':4}
me={}
for l in open(M+('/assistant_marks_round3.txt' if R3 else '/assistant_marks_round2.txt' if R2 else '/assistant_marks_excerpts.txt')):
    e,r=l.split(' ',1); parts=[p.split() for p in r.split('|')]
    for q,i in qi.items(): me[(q,e)]=set(parts[i])-{'-'}
for l in (open(M+'/assistant_marks_titles.txt') if not R2 else []):
    t,*r=l.split(); me[('Titles',t)]=set(r)-{'-'}
def kappa(a,b,c,d):
    n=a+b+c+d; po=(a+d)/n; pe=((a+b)*(a+c)+(c+d)*(b+d))/n/n
    return (po-pe)/(1-pe) if pe<1 else float('nan')
def stats(cells):
    a=sum(1 for o,m in cells if o and m); b=sum(1 for o,m in cells if o and not m)
    c=sum(1 for o,m in cells if m and not o); d=len(cells)-a-b-c
    pa=2*a/(2*a+b+c) if a+b+c else float('nan')
    return a,b,c,d,(a+d)/len(cells),kappa(a,b,c,d),pa
def boot(items,fn,B=2000):
    rnd=random.Random(680); v=[]
    for _ in range(B):
        s=[items[rnd.randrange(len(items))] for _ in items]
        k=fn(s)
        if k==k: v.append(k)
    if not v: return float("nan"),float("nan")
    v.sort(); return v[int(.025*len(v))],v[int(.975*len(v))-1]
res={}
for mode in ['certain_only','literal']:
    print(f'\n=== {mode} ===')
    for q,T in Q.items():
        keys=[k for k in own if k.startswith(q+'|')]
        unsure=lambda v:(len([t for t in v['t'] if t!='none'])>=2 and v['note']) or ('none' in v['t'] and len(v['t'])>1)
        use=[k for k in keys if mode=='literal' or not unsure(own[k])]
        items=[(set(own[k]['t'])-{'none'}, me[(q,k.split('|')[1])]) for k in use]
        print(f'{q}: items {len(use)} of {len(keys)}')
        for t in T+['pooled']:
            if t=='pooled': f=lambda s:[(x in o,x in m) for o,m in s for x in T]
            else: f=lambda s,t=t:[(t in o,t in m) for o,m in s]
            a,b,c,d,po,k,pa=stats(f(items))
            lo,hi=boot(items,lambda s:stats(f(s))[5])
            print(f'  {t:6s} both {a:2d} owner-only {b:2d} me-only {c:2d} neither {d:3d} | agree {po:.0%} kappa {k:5.2f} [{lo:5.2f},{hi:5.2f}] posagree {pa:.2f}')
            res[(mode,q,t)]=(a,b,c,d,po,k,lo,hi,pa)
# unsure items: is my mark within owner's alternatives?
print('\n=== unsure items ===')
for k,v in own.items():
    q,e=k.split('|')
    if (len([t for t in v['t'] if t!='none'])>=2 and v['note']) or ('none' in v['t'] and len(v['t'])>1):
        print(q,e,'owner',v['t'],'me',sorted(me[(q,e)]) or ['none'])
print('\n=== certain disagreements ===')
for k,v in own.items():
    q,e=k.split('|')
    if (len([t for t in v['t'] if t!='none'])>=2 and v['note']) or ('none' in v['t'] and len(v['t'])>1): continue
    o=set(v['t'])-{'none'}; m=me[(q,e)]
    if o!=m: print(q,e,'owner',sorted(o) or ['none'],'me',sorted(m) or ['none'],'| note:' if v['note'] else '',v['note'][:80])
