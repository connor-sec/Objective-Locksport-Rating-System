"""Bradley-Terry on within-picker recording order (pre-registered in preregistration.md)."""
import json, csv, collections, random, sys
import numpy as np
import os
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.normpath(os.path.join(HERE,'..','..'))
D={x['id']:x for x in json.load(open(os.path.join(ROOT,'data','lpu_snapshot.json'),encoding='utf-8'))}
BELT=['White','Yellow','Orange','Green','Blue','Purple','Brown','Red','Black 1','Black 2','Black 3','Black 4','Black 5','Black 6']
bo={b:i for i,b in enumerate(BELT)}
LDS={}
for f in ['olrs_scores.csv','olrs_scores_other_belts.csv']:
    for r in csv.DictReader(open(os.path.join(ROOT,'data',f),encoding='utf-8')):
        if r['status']=='SCORED': LDS[r['lpu_id']]=int(r['LDS'])
# Not included in the repo (2.9 MB third-party dump with picker handles). Download it first, see README.md in this folder.
ev=json.load(open(os.path.join(HERE,'raw','allUnclaimedEvidence.json'),encoding='utf-8'))
DROP_BULK = '--drop-bulk' in sys.argv
# inclusion
rows=[x for x in ev if x['projectId'] in D and x.get('modifier')!='Non-Picking Defeat' and len(x.get('date',''))==10 and x['date'][:2]=='20']
first={}
for x in rows:
    k=(x['tabName'],x['projectId'])
    if k not in first or x['date']<first[k]: first[k]=x['date']
byp=collections.defaultdict(list)
for (p,l),dt in first.items(): byp[p].append((dt,l))
dayc=collections.Counter((p,dt) for p,v in byp.items() for dt,_ in v)
if DROP_BULK:
    byp={p:[(dt,l) for dt,l in v if dayc[(p,dt)]<5] for p,v in byp.items()}
byp={p:sorted(v) for p,v in byp.items() if len(v)>=5}
pickers=sorted(byp)
locks=sorted({l for v in byp.values() for _,l in v}); li={l:i for i,l in enumerate(locks)}; L=len(locks)
def pairs_of(p):
    v=byp[p]; out=[]
    for i in range(len(v)):
        for j in range(i+1,len(v)):
            if v[i][0]<v[j][0]: out.append((li[v[j][1]],li[v[i][1]]))  # (harder=later, easier=earlier)
    return np.array(out,dtype=np.int32).reshape(-1,2)
PP={p:pairs_of(p) for p in pickers}
def agg(plist):
    W=collections.Counter()
    for p in plist:
        for a,b in map(tuple,PP[p]): W[(a,b)]+=1
    return W
def fit(W, prior_mean=None, prior_prec=0.1, iters=50):
    if not W: return np.zeros(L)
    ab=np.array(list(W.keys())); w=np.array(list(W.values()),float)
    a,b=ab[:,0],ab[:,1]; d=np.zeros(L)
    m=np.zeros(L) if prior_mean is None else prior_mean
    pp=np.full(L,prior_prec) if np.isscalar(prior_prec) else prior_prec
    for _ in range(iters):
        x=d[a]-d[b]; s=1/(1+np.exp(-x))
        g=np.zeros(L); np.add.at(g,a,w*(1-s)); np.add.at(g,b,-w*(1-s)); g-=pp*(d-m)
        h=w*s*(1-s); H=np.zeros((L,L))
        np.add.at(H,(a,a),-h); np.add.at(H,(b,b),-h); np.add.at(H,(a,b),h); np.add.at(H,(b,a),h)
        H[np.diag_indices(L)]-=pp
        step=np.linalg.solve(H,-g); d=d+step
        if np.abs(step).max()<1e-6: break
    return d
def ncomp(W):
    n=np.zeros(L)
    for (a,b),c in W.items(): n[a]+=c; n[b]+=c
    return n
def spearman(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y)); return np.corrcoef(rx,ry)[0,1]
