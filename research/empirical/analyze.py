import sys, json, random, collections, csv
import numpy as np
import bt
from bt import *
TAG='dropbulk' if bt.DROP_BULK else 'main'
W=agg(pickers); d=fit(W); n=ncomp(W)
rng=random.Random(1); B=200; boots=[]
for _ in range(B):
    s=[rng.choice(pickers) for _ in pickers]; Wb=agg(s); fb=fit(Wb); fb[ncomp(Wb)==0]=np.nan; boots.append(fb)
boots=np.array(boots)
ok=n>=10
def ci(v): return np.nanpercentile(v,2.5),np.nanpercentile(v,97.5)
res={}
# H1
idx=[i for i,l in enumerate(locks) if ok[i] and l in LDS]
lv=np.array([LDS[locks[i]] for i in idx])
r1=spearman(d[idx],lv); b1=[spearman(bb[idx][~np.isnan(bb[idx])],lv[~np.isnan(bb[idx])]) for bb in boots]
res['H1']=dict(n_locks=len(idx),rho=r1,ci=ci(b1))
# H2
idx2=[i for i,l in enumerate(locks) if ok[i] and D[l]['belt'] in bo]
bv=np.array([bo[D[locks[i]]['belt']] for i in idx2])
r2=spearman(d[idx2],bv); b2=[spearman(bb[idx2][~np.isnan(bb[idx2])],bv[~np.isnan(bb[idx2])]) for bb in boots]
res['H2']=dict(n_locks=len(idx2),rho=r2,ci=ci(b2))
# also exploratory: LDS vs LPU belt on same locks
res['explore_LDS_vs_belt']=dict(n=len(idx),rho=spearman(lv,np.array([bo.get(D[locks[i]]['belt'],np.nan) for i in idx])))
# H3
T={'Yale 5 lever sashlock':['fb3daa70'],'Chubb Definitive':['72215ba4','2db935ea'],
   'Fichet 450':['340154fa','4abcb403','03cbfaa5','58cbc037','93871dad'],'NATO Mersey':['f29a212f','4f2ed774']}
h3={}
for nm,ids in T.items():
    for l in ids:
        h3[l]=dict(group=nm,in_data=l in li,comparisons=int(n[li[l]]) if l in li else 0,
                   d=float(d[li[l]]) if l in li else None, ci=ci(boots[:,li[l]]) if l in li else None, LDS=LDS.get(l), belt=D[l]['belt'])
yale='fb3daa70'
pairs={}
if yale in li and n[li[yale]]>=10:
    for l,v in h3.items():
        if l!=yale and v['comparisons']>=10:
            x=boots[:,li[yale]];y=boots[:,li[l]];m=~(np.isnan(x)|np.isnan(y)); pairs[l]=float(np.mean(x[m]<y[m]))
res['H3']=dict(locks=h3,P_yale_easier=pairs)
# H4 held-out pickers
rr=random.Random(1); hold=set(rr.sample(pickers,int(round(0.2*len(pickers))))); train=[p for p in pickers if p not in hold]
Wt=agg(train); dt=fit(Wt); nt=ncomp(Wt)
# LDS prior variant: beta from training fit on scored locks
sc=[i for i,l in enumerate(locks) if l in LDS]
z=np.zeros(L); lds_arr=np.array([LDS[locks[i]] for i in sc],float); zz=(lds_arr-lds_arr.mean())/lds_arr.std(); z[sc]=zz
wt=nt[sc]>=10; beta=float(np.polyfit(zz[wt],dt[sc][wt],1)[0]) if wt.sum()>2 else 0.0
prec=np.full(L,1.0); dp=fit(Wt,prior_mean=beta*z,prior_prec=prec)
dt_unpen=dt
def pred(score,defined,a,b):
    if not(defined[a] and defined[b]) or score[a]==score[b]: return 0.5
    return 1.0 if score[a]>score[b] else 0.0
defBT=nt>0; defLDS=np.array([l in LDS for l in locks]); lds_s=np.array([LDS.get(l,-1) for l in locks],float)
defB=np.array([D[l]['belt'] in bo for l in locks]); belt_s=np.array([bo.get(D[l]['belt'],-1) for l in locks],float)
acc=collections.defaultdict(list); accall=collections.defaultdict(list)
for p in hold:
    for a,b in PP[p]:  # a was later (harder)
        r={'BT':pred(dt,defBT,a,b),'LDS':pred(lds_s,defLDS,a,b),'LPU belt':pred(belt_s,defB,a,b),'BT+LDS prior':pred(dp,np.ones(L,bool),a,b)}
        for k,v in r.items(): acc[k].append(v)
        if defBT[a] and defBT[b] and defLDS[a] and defLDS[b] and defB[a] and defB[b]:
            for k,v in r.items(): accall[k].append(v)
res['H4']=dict(held_out_pickers=len(hold),pairs=len(acc['BT']),beta=beta,
    accuracy={k:float(np.mean(v)) for k,v in acc.items()},
    pairs_all_defined=len(accall['BT']),accuracy_all_defined={k:float(np.mean(v)) for k,v in accall.items()})
res['data']=dict(pickers=len(pickers),locks=L,locks_ge10=int(ok.sum()),comparisons=int(sum(W.values())))
json.dump(res,open(f'results_{TAG}.json','w'),indent=1,default=float)
with open(f'empirical_difficulty_{TAG}.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['lpu_id','lock','lpu_belt','LDS','comparisons','pickers','d','ci_lo','ci_hi'])
    npk=collections.Counter(l for p in pickers for _,l in byp[p])
    for i in np.argsort(-d):
        l=locks[i]; lo,hi=ci(boots[:,i])
        nm=' / '.join((m.get('make','')+' '+m.get('model','')).strip() for m in D[l]['makeModels'])+(f" ({D[l]['version']})" if D[l].get('version') else '')
        w.writerow([l,nm,D[l]['belt'],LDS.get(l,''),int(n[i]),npk[l],round(d[i],3),round(lo,3),round(hi,3)])
print(json.dumps(res,indent=1,default=float))
