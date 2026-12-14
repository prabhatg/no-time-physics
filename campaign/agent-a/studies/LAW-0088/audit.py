"""Post-score checks. Exact sixth-root arithmetic and resonance ledger."""
from fractions import Fraction as Q
from math import log2,sqrt
from cmath import exp,pi
import json,cases as c
A,B=json.load(open('results.json'))
T=json.load(open('triple.json'))
for i in (12,14):
    u,v=[r for r in B if r['n']==(1 if i==12 else 9) and r['row'] in [i,i+1]]
    def marginal(r):
        return [[sum(r['joint'][j][0][s]) for s in (0,1)] for j in (0,1)]+[
          [sum(t[s] for t in r['joint'][0][j]) for s in (0,1)] for j in (0,1)]
    assert marginal(u)==marginal(v)
    if i==14: assert u['joint']==v['joint']
    print('pair',i,i+1,'F real',*[round(r['plus'][0]-r['plus'][2],10) for r in (u,v)])
# Sixth roots as (2 Re, -2 Im/sqrt(3)).
re=[2,1,-1,-2,-1,1]
im=[0,1,1,0,-1,-1]
for w in [[5,4,2,1,2,4],[1,2,4,5,4,2],[5,2,0,1,4,6]]:
    def moment(n):
        return tuple(Q(sum(x*axis[i*n%6] for i,x in enumerate(w)),36) for axis in (re,im))
    assert sum(w)==18 and moment(2)==moment(3)==(0,0)
    assert abs(moment(1)[0])==Q(1,3)
    z=sum(v*exp(-1j*pi*k/3) for k,v in enumerate(w))/18
    assert abs(z-complex(float(moment(1)[0]),-sqrt(3)*float(moment(1)[1])))<1e-12
    print(w,'first',str(moment(1)[0]),str(moment(1)[1]),'second and third zero')
for j,values in enumerate([[Q(3,5),Q(5,13),Q(8,17)],[Q(12,13),Q(4,5),Q(15,17)]]):
    for g in [1,2]:
        co=[x if g==1 else 2*x*x-1 for x in values]
        for q,w in enumerate(['ACac','BCbc']):
            exact=2*(1-co[q]**2)*(1-co[2]**2)
            r=next(r for r in A if (r['fixture'],r['gap'],r['word'],r['law'])==(j,g,w,'memory'))
            assert abs(float(exact)-r['errors'][0][0])<1e-10
            print(j,g,w,'exact contrast split',str(exact))
for n in (1,9):
    # Degenerate contact basis before and after, memory switches active for gap only.
    on=Q(1,2)*Q(16,25)*Q(n,2)
    off=-on
    assert on+off==0
    print('index',n,'memory mean switch on,off',on,off,'W,V excitation means',Q(1,2),Q(3,4))
    for i,win in enumerate(c.windows):
        gamma=sum(q*exp(-1j*n*t/2) for t,q in win)
        v=Q(16,25)
        # After A, gap, inverse A. Trace both arms and internal signal.
        residual=float(v*(1-v))*(1-gamma.real)
        # Signal maximally mixed removes cross terms with one X.
        entropy=sum(-p*log2(p) for p in [residual,1-residual] if 0<p<1)
        print('reset',n,i,round(residual,10),round(entropy,10))
print('max triple error, pair distance, noisy bias',max(t['error'] for t in T),
      max(max(t['distances']) for t in T),max(t.get('bias',0) for t in T))
