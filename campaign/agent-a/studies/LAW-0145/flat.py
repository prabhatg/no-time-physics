"""Finite cohomology blocks for the extension proof. No sampled mass fits."""
from itertools import product
import csv
import sympy as s
from math import comb
a,b,c,d=s.symbols('a b c d')
# Columns are mixed (5), two invariant cubic deformations per surface.
# Rows are two ambient anti-classes (B,A), then four primitives.
ML=s.zeros(6,9);ML[0,5]=a;ML[0,6]=b;ML[1,7]=c;ML[1,8]=d
MQ=s.zeros(4,7)
print('L sector',ML)
print('two color blocks',MQ)
assert ML.rank()==2
det=s.factor((ML*ML.T)[:2,:2].det())
print('formal real two-row Gram determinant',det)
assert det==(a*a+b*b)*(c*c+d*d)
assert ML[:,5:9].subs({a:1,b:0,c:0,d:1}).rank()==2
# Complex case: use minors, no spurious real-norm assumption.
D=[s.expand(ML.extract([0,1],[i,j]).det()) for i,j in product((5,6),(7,8))]
assert D==[a*c,a*d,b*c,b*d]
print('mixed minors',D)
# Quotient singlets: 12 diagonal zeros, then a,b,c,d. D-term gauge-neutral.
for p in [a,b,c,d]:
    assert ML.diff(p).rank()==1
assert s.Matrix.hstack(*[ML.diff(p).reshape(54,1) for p in (a,b,c,d)]).rank()==4
# Effective rival: W=s sum_j z_j zbar_j, rectangular identity in each sector.
def ftest(m):
    x=s.Matrix(s.symbols('x:'+str(m.cols)))
    y=s.Matrix(s.symbols('y:'+str(m.rows)))
    fields=list(x)+list(y)
    eq=(y.T*m*x)[0]
    origin={v:0 for v in fields}
    assert all(eq.diff(p).subs(origin)==0 for p in fields+[a,b,c,d])
    assert s.Matrix(len(y),len(x),lambda i,j:eq.diff(y[i],x[j]))==m
ftest(ML)
for i,j in [(6,9),(4,7)]:ftest(a*s.eye(j)[:i,:])
print('mixed F derivatives vanish at charged origin; pure singlet F-flatness separately by holomorphic construction')
def beta(p):
    l,q,h=p
    # b = -9 + 3/2 * (6+2p_i+2p_j)
    counts=[3+2*k for k in (l,q,h)]
    B=[-9+3*(counts[i]+counts[j])//2 for i,j in [(1,2),(1,0),(2,0)]]
    C,L,R=B
    assert [L+R-C,L+C-R,R+C-L]==[6*l,6*q,6*h]
    return B
rows=[]
for v in [(0,0,0,0),(1,0,0,0),(0,0,0,1),(1,s.I,0,1),(1,2,3,4)]:
    m=ML.subs(dict(zip([a,b,c,d],v)))
    j=m.rank()
    assert j==sum(int(any(u!=0 for u in V)) for V in [v[:2],v[2:]])
    assert sum([9-j,7,7])==23-j and sum([6-j,4,4])==14-j
    print('VEV',v,'rank',j,'families',[9-j,7,7],'partners',[6-j,4,4],'b CLR',beta((6-j,4,4)))
for l,q,h in product(range(7),range(5),range(5)):
    B=beta((6-l,4-q,4-h))
    rows.append([l,q,h,6-l,4-q,4-h,*B,int(l<=2 and q==h==0)])
with open('ranks.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['rL','rQ','rQc','pL','pQ','pQc','bC','bL','bR','local_model']);w.writerows(rows)
print('kinematic rank triples',len(rows),'local',sum(t[-1] for t in rows))
print('equal running cases',[(t[:3],t[6]) for t in rows if len(set(t[6:9]))==1])
assert beta((0,0,0))==[0]*3 and beta((4,4,4))==[24]*3
