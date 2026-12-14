"""Solve the finite-state Poisson equation on actual directed edges."""
import sympy as s
from itertools import product
import csv
Q=s.Rational
def test(e,swap):
    P=s.zeros(8);b=s.zeros(8,1);edges=[]
    for i in range(8):
        for d,w in zip([4,5,6],[e/2,1-e,e/2]):
            if not w:continue
            j=(i+d)%8
            h=int(j<i)
            j=7-j if swap else j
            P[i,j]+=w
            b[i]+=w*(h-Q(5,8))
            edges.append((i,j,h,w))
    assert P.T*s.ones(8,1)==P*s.ones(8,1)==s.ones(8,1)
    assert sum(b)==0
    g=(s.eye(8)-P+s.ones(8)/8).inv()*b
    cost=0
    rows=[]
    for i,j,h,w in edges:
        xi=h-Q(5,8)+g[j]-g[i]
        cost+=w*xi**2/8
        rows.append([e,swap,i,j,h,w,g[i],xi,w*xi**2/8])
    assert P*g+b==g
    if not swap:
        assert cost==e/64 and all(g[i]==Q(2*i-7,16) for i in range(8))
    # Simple cycle with non-multiple length. For swap, d=5 has a self-loop at r=1.
    path=[1] if swap else [0,4]
    q=[next(row for row in rows if row[2]==i and row[3]==j) for i,j in zip(path,path[1:]+path[:1])]
    bound=(sum(row[4] for row in q)-Q(5,8)*len(q))**2/sum(8/row[5] for row in q)
    assert cost>=bound>0
    print('eps',e,'swap',swap,'rate',cost,'single-cycle lower bound',bound)
    return rows
with open('poisson.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('eps swap r r_next H p g residual contribution'.split())
    for e,sw in product([Q(1,16),Q(1,4),Q(1,2),Q(3,4)],[False,True]):
        out.writerows(test(e,sw))
