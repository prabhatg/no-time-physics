"""Independent arithmetic attack. Shares polynomial generators, no drift.py import."""
from bench import monad,shape,relations,orbit,rot,mul,deg,basis
from geometry import v,w
from itertools import combinations,product
from sympy import isprime
import quartic as m
p=100003
assert isprime(p) and p%3==1
R=p*p
# Hensel lift a primitive third root.
z0=next(i for i in range(2,p) if pow(i,3,p)==1)
z=(z0-(z0*z0+z0+1)*pow(2*z0+1,-1,R))%R
assert (z*z+z+1)%R==0
dv=list(v);dv[8]+=p
dw=list(w);dw[0]-=p*(86158993446*pow(150133,-1,p)%p)
m.p=shape(dw);m.v=dv;m.f=monad(dv);m.q=R
def accum(a,b,k):
    for key,val in b.items():
        t=(a.get(key,0)+k*val)%R
        if t:a[key]=t
        else:a.pop(key,None)
def clean(a,rows):
    a={k:v%R for k,v in a.items() if v%R}
    for k,r in rows.items():
        if k in a:accum(a,r,-a[k])
    return a
def matrix(rows):
    piv={}
    for row in rows:
        r=clean(row,piv)
        if not any(x%p for x in r.values()): continue
        j=max(k for k in r if r[k]%p)
        c=pow(r[j],-1,R)
        piv[j]={k:t*c%R for k,t in r.items()}
    return piv
F=matrix(relations(1,dv,None))
assert len(F)==18
def family(a,b):
    # Leave raw orbit sums unreduced so the frame is pure for every deformation.
    chosen=[]
    for i,n in basis(1):
        if deg(n)[1]!=b or n!=min(orbit(n)):continue
        t={(i,rot(n,j)):pow(z,-j*a,R) for j in range(3)}
        if len(matrix([*F.values(),*chosen,t]))>18+len(chosen):
            chosen.append(t)
    assert len(chosen)==3
    return chosen
u,d,e,N=(family(*h) for h in [(1,1),(1,2),(0,2),(0,1)])
def pair(a,b):
    c={}
    for (i,m1),t in a.items():
        for (j,m2),s in b.items():
            accum(c,{(i+j,mul(m1,m2)):t},s)
    assert all(deg(n)[1]==0 for i,n in c)
    return c
# Restrict to phase zero. Tags track a lift through f and P.
def pair_rows():
    for label,row in zip(m.labels(),relations(2,dv,m.p),strict=True):
        if not all(deg(n)[1]==0 for i,n in row): continue
        yield {**row,(-1,label):1}
P={}
for relation in pair_rows():
    t=clean(relation,P)
    keys=[k for k in t if k[0]>=0]
    if not any(t[k]%p for k in keys):continue
    h=max(k for k in keys if t[k]%p)
    P[h]={k:x*pow(t[h],-1,R)%R for k,x in t.items()}
assert len(P)==sum(deg(n)[1]==0 for _,n in basis(2))
H=matrix(m.syz())
assert len(H)==933 and all(not clean(row,H) for row in m.syz())
print('prime',p,'root',z,'ranks',len(F),len(P),len(H))
def product_cycle(a,b,c,d):
    t=clean(pair(a,b),P)
    assert all(i<0 for i,label in t)
    right=pair(c,d)
    result={}
    for (_, (j,i,n)),s in t.items():
        if j<0:continue
        for (k,n2),g in right.items():
            accum(result,{m.coin(j,k+i,mul(n,n2)):-s},g)
    return result
line=None
for name,X,Y,Z in [('uude',u,d,e),('uddN',d,u,N)]:
    score=[]
    for i,k in combinations(range(3),2):
        row=[]
        for j,l in product(range(3),repeat=2):
            a,b,c,f=X[i],Y[j],X[k],Z[l]
            # Reverse both primitive choices relative to drift.py
            t=product_cycle(c,f,a,b)
            accum(t,product_cycle(c,b,a,f),-1)
            residual=clean(t,H)
            assert all(x%p==0 for x in residual.values())
            vector={k:x//p for k,x in residual.items()}
            if line is None and vector:
                key=min(vector)
                line={k:t*pow(vector[key],-1,p)%p for k,t in vector.items()}
            val=vector.get(key,0) if line else 0
            if line:
                assert all((vector.get(i,0)-val*line.get(i,0))%p==0 for i in set(line)|set(vector))
            row.append(val)
        score.append(row)
    # Use explicit first nonzero minor as rank witness.
    for cols in combinations(range(9),3):
        (a,b,c),(d1,e1,f),(g,h,i)=[[row[k] for k in cols] for row in score]
        determinant=(a*(e1*i-f*h)-b*(d1*i-f*g)+c*(d1*h-e1*g))%p
        if determinant:break
    assert determinant
    print(name,'key',key,'rows',score,'minor',cols,determinant)
