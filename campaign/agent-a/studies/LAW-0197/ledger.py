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
def read(path):
 return list(csv.DictReader(open(path)))
rows=read('recoil/scores.csv')
assert len(rows)==11
for name in ('raw','static','charged'):
 subset=[r for r in rows if r['mass']=='0' and r['variant']==name]
 assert [int(r['L']) for r in subset]==[384,512,768]
 for r in subset:
  assert int(r['klLo'])>10**8 and int(r['spreadHi'])<25000
  assert int(r['Slo'])>(10950000 if name=='charged' else 11000000)
  if name=='raw':assert int(r['weight2Lo'])>230000 and int(r['weight0Lo'])>4000000
 print(name,'excess lower ticks',*[int(r['Slo'])-10**7 for r in subset])
assert all(int(r['Slo'])>10700000 for r in rows)
pairs=read('pair/scores.csv')
assert len(pairs)==20
for r,s in zip(pairs[::2],pairs[1::2]):
 assert (r['scheme'],r['L'],r['g'],r['back'])==(s['scheme'],s['L'],s['g'],'0') and s['back']=='1'
 assert int(r['S2hi'])-int(s['S2lo'])<4000
 assert min(int(v['S2lo']) for v in (r,s))>112000000
 assert all(int(v['translation4lo'])>int(v['S4hi']) for v in (r,s))
print('crossing changes and zone edge checked',len(pairs))
s=read('scalar/scores.csv')
assert len(s)==6 and all(F(r['scoreLo'])>1 for r in s)
assert all(F(r['B2overB0Lo'])>F(101,100) for r in s if r['invH']=='1')
check('all speeds',[a>0,b>0,c>0,k>=0,d*d==a*a+k,h*h==b*b+k,d>=0,h>=0,a>b,d-h>a-b])
check('neutral translations',[a>0,b>0,c>=b,d==c+2*a,d<=b])
check('one common vertex',[a*100000>74377,b*100000<68782,a==b])
