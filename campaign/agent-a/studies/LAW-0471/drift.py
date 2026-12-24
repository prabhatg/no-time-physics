"""A robust consequence of the local-reference calibration equations."""
from private import equations, F, linprog, np, lil_matrix
from scipy.sparse import hstack,vstack
from pathlib import Path
from math import lcm
rows=list(equations('local'))
# 8 inputs x 2 parities x 4 flags x 2 slots, then 8 x 4 x 4 x 2.
I=list(range(128,384))
J=sorted(set(range(len(rows)))-set(I))
A=lil_matrix((len(rows),1025),dtype=int)
for j,(row,_) in enumerate(rows):
    for i,v in row.items(): A[j,i]=v
A=A.tocsr()
b=np.array([v for _,v in rows])
c=np.zeros(1025,dtype=int)
c[-1]=-1
R=hstack([A.T,-A.T])
cost=[4*int(i in I) for i in range(len(b))]*2
aux=linprog(cost,A_ub=R,b_ub=c,A_eq=[list(b)+list(-b)],b_eq=[-5/9],method='highs')
assert aux.success
fit=linprog(c,A_ub=vstack([A[I],-A[I]]),b_ub=np.r_[b[I],-b[I]]+3/8,A_eq=A[J],b_eq=b[J],method='highs')
assert fit.success
assert abs(aux.fun-20/27)<1e-8 and abs(fit.fun+5/8)<1e-8
fn=Path('drift.cert')
if not fn.exists():
    data=[]
    for vec in (fit.x,aux.x[:len(b)]-aux.x[len(b):]):
        qs=[F(float(t)).limit_denominator(10**6) for t in vec]
        den=lcm(*(i.denominator for i in qs))
        data.append(' '.join(map(str,[den]+[int(i*den) for i in qs])))
    fn.write_text('\n'.join(data)+'\n')
(h,*p),(g,*y)=[list(map(int,line.split())) for line in fn.read_text().splitlines()]
assert h>0 and g>0 and len(p)==1025 and min(p)>=0 and len(y)==len(rows)
dual=[0]*1025
for j,((row,rhs),weight) in enumerate(zip(rows,y)):
    r=sum(val*p[i] for i,val in row.items())-h*rhs
    assert (8*abs(r)<=3*h if j in I else r==0)
    for i,val in row.items():dual[i]+=weight*val
assert max(dual[:-1])<=0 and dual[-1]<=-g
assert F(p[-1],h)==F(5,8)
assert -F(sum(w*r for w,(_,r) in zip(y,rows)),g)==F(5,9)
assert F(4*sum(abs(y[i]) for i in I),g)==F(20,27)
print('v <= 5/9 + (20/27) delta, endpoint (3/32,5/8)')
