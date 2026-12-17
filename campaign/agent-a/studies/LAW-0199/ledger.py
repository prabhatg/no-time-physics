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
shell=rows('photon/shell')
assert len(shell)==6 and all(int(z['edgeLo'])>7680000 and int(z['edgeHi'])<7820000 for z in shell)
print('outer shell above 76.8 percent',len(shell))
for g,n in [('1',7),('2',3)]:
 p=[z for z in rows('photon/scores') if z['mode']=='9919' and z['type']=='ret' and z['g']==g]
 assert len(p)==9 and sum(int(z['pass']) for z in p)==n
 print('Wilson calibrated',g,n,'of',len(p))
b=rows('bulk/neutral')
assert len(b)==112 and len(rows('bulk/scores'))==114
for w in [32,48,64]:
 t=[z for z in b if z['b']=='2' and z['m']=='1.50' and int(z['W'])==w and int(z['L'])==4*w]
 assert len(t)==3 and all(int(z['chargeLightNeutral'])*int(z['localized']) and int(z['gap'])==int(z['P']!='0.25') for z in t)
 print('three speeds pass, gap misses at odd first index and passes at 1 and 2',w)
assert all(z['gap']=='0' for z in b if z['m']=='1.99' and z['P']=='2.00' and z['b']=='2')
runs=[line.split() for line in open('beats.log')]
assert all(int(z[-1])<8 for z in runs)
print('spectral settings',len(runs),'crossed with 8 histories',8*len(runs),'best',max(int(z[-1]) for z in runs))
a,b,k=Reals("length duration dilation")
check('calibration leaves absolute dilation',[a>0,b>0,k>1,k*a!=a,k*b!=b,(k*a)*b==a*(k*b)],sat)
check('fixed ratio temporal rescale alone',[a>0,b>0,k>1,(k*a)*b==a*b])
check('fixed ratio spatial rescale alone',[a>0,b>0,k>1,a*b==a*(k*b)])
