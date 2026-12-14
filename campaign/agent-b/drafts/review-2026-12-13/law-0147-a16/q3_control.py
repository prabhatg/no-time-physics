"""Control for q2: rank of c -> [kappa(c)] on all invariant H^1(End) directions at a special geometry.
Directions that are limits of the generic 16-dim family extend off the special locus, so the kernel
should have dimension at least 16."""
import sys
from obstruction import *
f=tuple(int(c) for c in sys.argv[1]); m=f.index(0)
M=Model(f); f1=list(f); f1[m]=1; M1=Model(tuple(f1))
E,dec=compute(M,True)
A=[u for u in E[1] if char(u)==0]
S=Span();K=[];img={}
for i,u in enumerate(A):
    v={}
    for z,c in E[1][u].items():add(v,M.transfer(z,True),c)
    k=M1.delta(v);add(k,M.delta(v),-1)
    z=cech(k);add(z,M.delta(k));assert not z
    w,r=dec[2].reduce(M.retract(k),{});assert not w
    img[i]=r
    left,coef=S.reduce(r,{i:1})
    if left:S.push(left,coef)
    else:K.append(coef)
print('f',f,'H1 inv',len(A),'rank of kappa',len(S.piv),'kernel',len(K))
print('directions with nonzero kappa class',[i for i in img if img[i]])
# Linear mass ranks on the directions that extend off the special locus (ker kappa) vs all directions
import csv, random
from fractions import Fraction as Fr
key=''.join(map(str,f))
ent=defaultdict(dict)
for r in csv.DictReader(open('couplings.csv')):
    if r['f']==key:ent[int(r['sector'])][int(r['eta']),int(r['row']),int(r['col'])]=Fr(r['entry'])
def mrank(vec):
    out={}
    for h in range(3):
        cols=defaultdict(dict)
        for (e,i,j),x in ent[h].items():
            if vec.get(e):cols[j][i]=cols[j].get(i,0)+vec[e]*x
        T=Span();n=0
        for c in cols.values():
            c={i:x for i,x in c.items() if x}
            if c and T.push(c,{}) is None:n+=1
        out[h]=n
    return out
random.seed(1)
def rnd(basis):
    v=defaultdict(Fr)
    for b in basis:
        r=Fr(random.randint(-50,50),random.randint(1,50))
        for i,x in b.items():v[i]+=r*x
    return dict(v)
names={0:'L',2:'Q',1:'Qc'}
for label,bas in [('all directions',[{i:1} for i in range(len(A))]),('ker kappa (extend off locus)',K)]:
    rk=mrank(rnd(bas))
    print(label,'generic linear ranks', {names[h]:rk[h] for h in (0,2,1)})
