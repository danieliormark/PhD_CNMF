import numpy as np, sys
from scipy.stats import hypergeom as H, binom as B, beta
z=np.load('/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage4/stage4_pair_matrices.npz')
D=z['a1_Dm']; seeds=z['a1_seeds']; sec=np.isin(seeds,[11,31,72,79,89])
iu=np.triu_indices(100,1); same=sec[iu[0]]==sec[iu[1]]; d=D[iu]
print('within-mode d max',d[same].max(),'between min',d[~same].min())
d2=z['a2_Dm'][iu]; print('approach2 d max',d2.max())
def cl(o):
    c=[]
    for i in o:
        if not c or D[i,c].min()>.5: c.append(i)
    return c
rng=np.random.default_rng(655); Rn=int(sys.argv[1]) if len(sys.argv)>1 else 4000
print('n  loo:mean P>=.9 | holdout: mean P(>.9) | P(>.9 & 0 second) P(>.9 & <2 second) | seen>=1 >=2 >=5 (subsets) ')
for n in [4,6,10,16,20,30,40,50,60,75,90]:
    L=[];Hh=[];m=[]
    for r in range(Rn):
        s=rng.choice(100,n,replace=False); m.append(sec[s].sum())
        # structure is exact (within<=.5<between) so seed order cannot matter
        fall=sum(D[i,cl([j for j in s if j!=i])].min()<=.5 for i in s) if r<400 else None
        loo=1-(1/n if m[-1]==1 else 0)
        if fall is not None: assert abs(fall/n-loo)<1e-12
        L.append(loo)
        pv=n//2; sc=[]
        for _ in range(100):
            p=rng.permutation(s); v,t=p[:pv],p[pv:]
            k=sec[v].sum(); sc.append(1-(k/pv if not sec[t].any() else 0) if not sec[t].all() else k/pv)
        Hh.append(np.median(sc) if 0 else np.mean(sc))
    L,Hh,m=map(np.array,(L,Hh,m))
    print(n, '%.3f %.3f | %.3f %.3f min %.3f| %.3f %.3f | %.3f %.3f %.3f'%(L.mean(),(L>=.9).mean(),Hh.mean(),(Hh>.9).mean(),Hh.min(),((Hh>.9)&(m==0)).mean(),((Hh>.9)&(m<2)).mean(),H.sf(0,100,5,n),H.sf(1,100,5,n),H.sf(4,100,5,n)))
print('binomial detection')
for f in (.0164,.033,.05,.1,.113):
    print(f,[(n,*(round(B.sf(k-1,n,f),3) for k in (1,2,5))) for n in (10,20,30,50,75,100,150,200)])
for f in (.033,.05,.1):
    print('n for .95',f,[next(n for n in range(1,2000) if B.sf(k-1,n,f)>=.95) for k in (1,2,5)])
cp=lambda k,n:(beta.ppf(.025,k,n-k+1),beta.ppf(.975,k+1,n-k)); print('CP 5/100',cp(5,100),'5/150',cp(5,150))
print('95% upper, unseen single solution after n:',{n:round(1-.05**(1/n),4) for n in (10,29,30,50,59,75,100)})
# clean-run n for <10%
print('n0',[ (u,int(np.ceil(np.log(.05)/np.log(1-u)))) for u in (.1,.05,.03)])
print('threshold sensitivity at n=50 and n=100 (random seed orders): hold-out mean score; clusters at n=100')
for a in (1,2):
    DD=z[f'a{a}_Dm']
    def cl2(o,t):
        c=[]
        for i in o:
            if not c or DD[i,c].min()>t: c.append(i)
        return c
    for t in (.25,.30,.35,.40,.45,.5,.6,.65):
        out=[]
        for n in (50,100):
            sc=[]
            for _ in range(400):
                p=rng.permutation(rng.choice(100,n,replace=False)); c=cl2(p[n//2:],t)
                sc.append(np.mean([DD[i,c].min()<=t for i in p[:n//2]]))
            out.append(round(float(np.mean(sc)),3))
        k=[len(cl2(rng.permutation(100),t)) for _ in range(100)]
        print(a,t,out,'clusters median',np.median(k))
