"""Agent B check of LAW-0153: for each of the 305 rows, every subset of listed singlets
(definite + uncertain) that keeps one Higgs label with up and down rank three.
Uses Agent B's own max-flow / matching evaluator from the #338 review.
Also tests the factor-theorem hypothesis syntactically."""
import csv,itertools,sys
src=open('../pr338/screen_b.py').read().split('def main')[0]
exec(src)
from collections import Counter
rows=[r['row'] for r in csv.DictReader(open(sys.argv[1]+'/rows.csv'))]
ch={r['row']:r for r in csv.DictReader(open(sys.argv[1]+'/charges.csv'))}
tot=Counter();perrow={}
for rid in rows:
    r=ch[rid]
    T,F,H,S,O=[tuple(r[k].split()) for k in ('T','F','H','S','uncertain')]
    allS=tuple(sorted(set(S+O)))
    # factor-theorem hypothesis for each H label
    slots=[t for t in T]
    rep=[a for a in set(slots) if slots.count(a)>=2]
    hyp=False
    for h in set(H):
        b,c=h[0],h[1]
        for a in rep:
            for f in F:
                if a not in h and a in f and (b in f or c in f): hyp=True
    n_ok=n_rep=n_tff=0
    for k in range(len(allS)+1):
        for sub in itertools.combinations(allS,k):
            for h in set(H):
                up=[[feasible(sub,vec((x,y),(h,))) for y in T] for x in T]
                dn=[[feasible(sub,vec((x,y,h))) for y in F] for x in T]
                if mrank(up)==3 and mrank(dn)==3:
                    n_ok+=1
                    if any(feasible(sub,vec((f,),(h,))) for f in F): n_rep+=1
                    if any(feasible(sub,vec((t,f,g))) for t in T for f in F for g in F): n_tff+=1
    perrow[rid]=(r['model'],hyp,n_ok,n_rep,n_tff)
    tot['rows']+=1;tot['hyp']+=hyp;tot['supports']+=n_ok;tot['rep']+=n_rep;tot['tff']+=n_tff
    tot['rows_with_support']+=n_ok>0
    if n_ok and n_rep<n_ok: tot['rows_with_unreplaced_support']+=1;print('UNREPLACED',rid,perrow[rid])
    if n_ok and n_tff<n_ok: tot['rows_tff_free_support']+=1;print('TFF-FREE',rid,perrow[rid])
    if not hyp: print('NO factor hypothesis',rid,perrow[rid],T,F,H)
print(dict(tot))
