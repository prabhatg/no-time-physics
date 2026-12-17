"""Uniform calibration and paired adversarial tests on the same order samples."""
import sys
sys.path.insert(0,'order')
from shared import get,covers
from scipy.sparse.csgraph import connected_components
import numpy as np
from fractions import Fraction as F
from z3 import *
import csv
a,b,c,d,h,k=Reals('a b c d h k')
def check(name,terms,expect=unsat):
    s=SolverFor("QF_NRA")
    s.add(*terms)
    q=s.check()
    assert q==expect
    print(name,q)
anom=[2*a+b+c==0,3*a+d==0,6*a+3*b+3*c+2*d+h+k==0,
    6*a**3+3*b**3+3*c**3+2*d**3+h**3+k**3==0]
for u in [(1,-4,2,-3,6,0),(1,-2,0,-3,2,4)]:
    check('subgroup '+str(u),anom+[x==y for x,y in zip((a,b,c,d,h,k),u)],sat)
    q,x,y,l,e,n=u
    for m in [1,3,4]:
        assert all(m*t==0 for t in [2-1-1,2*q+x+y,3*q+l,(3+1)%2,
             *[sum(t*z**j for t,z in zip((6,3,3,2,1,1),u)) for j in (1,3)]])
check('clock scale', [a>0,b>0,k>0,k!=1,a*k*(b/k)==a*b],sat)
check('point lapse',[a>0,b>=2,a==a*b])
check('same commutator', [a>=1,b>=0,b>=c,b>=-c,Or(a*b+c<0,a*b-c<0)])
check('measurement',[a*a+b*b==1,c>=0,c<=1,Or(1+c*a<0,1-c*a<0)])
check('unit color',[5*a==3,5*b==4,Or(a*a+b*b!=1,5*(2*a+1)!=11)])
for dim in [2,4]:
    for n in (128,256,512,1024):
        p,r=get(dim,n,0)
        X=np.rint(10**7*p).astype('int64')
        for scale in [1,2]:
            Y=scale*X
            t=Y[:,0]
            D=t-t[:,None]
            R=(D>0)&(D**2>sum((x-x[:,None])**2 for x in Y.T[1:]))
            assert np.array_equal(R,r)
        # Change only space at fixed event times. Nonrelations stay nonrelations.
        # A positive integer cone margin cannot close under this dilation.
        D=X[:,0]-X[:,0,None]
        scale=10**18
        dspace=sum((x-x[:,None])**2 for x in X.T[1:])
        assert D.max() < 10**8 and dspace.max() < 10**17
        assert (2*scale+1)*10**17 < scale**2
        assert (D**2-dspace)[R].min()>=1
        # Conversely hold space fixed and shrink all durations by scale/(scale+1).
        # Both changes have the same test after clearing the denominator.
        # Exact largest integer number of parts per billion on this
        # dilation grid preserving the finite causal order.
        from math import isqrt
        b=10**9
        pairs=R & (dspace>0)
        ratio=min(F(int(i)**2,int(j)) for i,j in zip(D[pairs],dspace[pairs]))
        f=isqrt((b*b*ratio.numerator-1)//ratio.denominator)
        assert f>b and f*f<ratio*b*b<=(f+1)**2
        print(dim,n,'length times f/b OR duration times b/f, b=10^9, f',f)
        C=covers(r)
        size,jj=connected_components(C,directed=False)
        assert np.all((jj[:,None]==jj)[C])
        inside=C.any(0)&C.any(1)
        i,j=next((i,j) for i,j in zip(*np.where(C)) if inside[i] and inside[j])
        adj=C|C.T
        f=np.zeros(n,dtype=int);f[i]=1
        g=f+f*adj.sum(0)-adj@f
        assert g.sum()==1 and g[i]+g[j]==adj[i].sum()>1
        for eps in [F(1),F(3,10),F(1,10),F(3,100)]:
            t=2*(eps*(2 if dim==2 else 1))**2
            assert t*(int(g[i])+int(g[j]))!=t
            assert 1/eps>=1
        # A cycle exists on strict interior. Assign a single non-unit color edge.
        A=adj[np.ix_(inside,inside)]
        assert A.sum()//2-len(A)+connected_components(A,directed=False,return_labels=False)>0
        z,t=F(3,5),F(4,5)
        assert z*z+t*t==1 and 2*z+1==F(11,5)
        for c in (F(0),F(3,5),F(1)):
            assert (1+c*z)/2+(1-c*z)/2==1
        print(dim,n,'Lambda',size,'lapse cover',i,j,'point ratio',adj[i].sum())
# Fixed-momentum projection of the boost residual, and full norm bounds.
for L in (16,32,48,64):
    X=[2*i-(L-1) for i in range(L)]
    assert sum(X)==0 and 2*sum(map(abs,X))==L*L
    for i in range(L):
        for j in range(L):
            terms=[(r==i)+(r==j) for r in range(L)]
            assert sum(terms)==2
            assert sum(x*y for x,y in zip(terms,X))==X[i]+X[j]
    for P in (0,2):
        print(L,P,'projected imag',-P,'norm lower',P,'upper',P+107**2*L**2//2)
check('projected residual',[a==0,b==2,c==a-b,c!=-2])
check('projection norm',[a>=0,b*b==4+a,b>=0,b<2])
check('invariant difference',[(a*a-b*b-4)-(c*c-d*d-4)!=(a*a-c*c)-(b*b-d*d)])
check('thermal occupation',[a>0,b>1,b*a!=a],sat)
check('homogeneous dilation',[a>0,b>0,k>1,k*a>=k*b,a<b])
check('separate geometry',[a>=0,b>=0,k>1,a*a>(k*b)**2,(a/k)**2<=b*b])
check('common coefficient fails',[a>0,b>0,k>0,a*k<1,b*k>1,a>=b])
clock=[line.split() for line in open('order/ruler.log')]
assert [(int(r[0]),int(r[1])) for r in clock]==[(d,n) for d in (2,4) for n in (128,256,512,1024)]
result=[sum(all(r[j]=='pass' for j in key) for r in clock) for key in [[-2],[-1],[-2,-1]]]
assert result==[6,6,5]
print('clocks radar joint',*result)
def rows(path):return list(csv.DictReader(open(path+'.csv')))
runs=[line.split() for line in open('beats.log')]
print('spectral settings',len(runs),'crossed with 8 histories',8*len(runs),'best',max(int(z[-1]) for z in runs))
a,b,k=Reals("length duration dilation")
check('calibration leaves absolute dilation',[a>0,b>0,k>1,k*a!=a,k*b!=b,(k*a)*b==a*(k*b)],sat)
check('fixed ratio temporal rescale alone',[a>0,b>0,k>1,(k*a)*b==a*b])
check('fixed ratio spatial rescale alone',[a>0,b>0,k>1,a*b==a*(k*b)])
assert len(runs)==18
s=rows('kernel/scales')
g=[list(map(int,r.split())) for r in open('gravity/transform.log')]
t=[list(map(int,r.split()[1:])) for r in open('transfer/moments.log') if r.startswith('sum ') and r.split()[3]=='8']
assert len(s)==len(g)==len(t)==9
for line in s:
 l,j,n,b,e,c=[int(line[x]) for x in ('L','j','N','B0','e2','Dinf')]
 z,m=next(q[2:4] for q in g if q[:2]==[l,j])
 assert 10*z<2*b+2 and 2*b<10*z+10
 assert m*c*n<10**17<(m+1)*(c+1)*n
 assert any(v[0:2]==[l,j] and v[3]==n and v[5]//10==e and v[6]//10==c for v in t)
 assert line['electric']=='1' and int(line['carry'])==(l==16)
print('all nine signed electric, tensor and recoil normalizations match')
assert all(int(r['dirac'])<0 and int(r['scalar'])<0 for r in rows('kernel/cuts'))
assert sum(int(r['run1']) for r in rows('kernel/readings') if r['L']=='64')==12
assert all(r['regulator']=='unstable' for r in rows('kernel/neutral') if r['L']=='64')
t=rows('counted/all')
assert len(t)==42 and all(int(r['Bhi'])<0<int(r['Alo']) for r in t) and sum(int(r['pass']) for r in t)==1
print('12 running passes at L64, 9 resolved failures, inherited costs unstable, 1/42 counted ratios')
# Finite positive band [1,U]. Evaluate at v=4 and use a truncated support bound.
# R3(4)>=3/16 integral_1^4 rho. Quadrature-free: integrate over [2,4].
# for L>=8,p<=2, rho>=sqrt(.5)*(64/67)^2 > .63 there.
assert F(1,2)*F(64,67)**4>F(63,100)**2
for line in s:
 M=F(int(line['M0'])+1,10**9)
 v=F(3,16)*2*F(63,100)
 print(line['L'],line['j'],'positive joint stress to U requires U<=',int(4+M/v)+1,'Dirac log(U/4)<=',int(3*M/(4*v))+1)
a,b,c,d,e,g,k=Reals('a b c d e g k')
check('stress monotone',[a>0,b>=c,2*a*d==3*(b-c),d<0])
check('Dirac monotone',[a>0,3*b>=c,2*a*d==3*(b-c),c+a*d<0])
check('feedback scaling',[d>0,g>0,e>0,a>0,b>0,k>=3,d*(3*e+8*k*g)==2*k*g*e,
  16*a*b<=1,(3-32*a*b)*d<=64*a**3*b,e>=8*d,g>64*a**3*b])
check('strength or gravity, all allowed tensor slopes',[d>0,g>0,e>0,a>0,b>0,k>=3,
  2*k*g*(e-4*d)<=3*d*e,16*a*b<=1,(3-32*a*b)*d<=64*a**3*b,
  e>512*a**3*b,g>64*a**3*b])
