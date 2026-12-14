"""Independent exact stability and charge calculator for the rank-four and rank-five chambers."""
from itertools import combinations, product
from fractions import Fraction as Q
import z3 as z
L=[(-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1)]
B=[L[0],(-1,-1,2,2),(-1,-1,2,2),L[2],(1,1,0,0),(1,1,0,0)]
C=[(-1,1,2,2),(1,1,0,2)]
I=range(4)
def tri(x,y,v):
    return sum(2*x[i]*y[j]*v[k] for i,j,k in product(I,repeat=3) if len({i,j,k})==3)
u=[[int(i==j) for j in I] for i in I]
def add(x,y):return [a+b for a,b in zip(x,y)]
def ch(lines):
    return [len(lines)]+list(map(sum,zip(*lines)))+[sum(tri(x,x,t) for x in lines)//2 for t in u]+[sum(tri(x,x,x) for x in lines)//6]
V=ch(L)
assert V==[a-b for a,b in zip(ch(B+[L[4]]),ch(C))]
assert V[:5]==[5,0,0,0,0]
c2=[-x for x in V[5:9]]
res=[24-x for x in c2]
assert res==[2*tri(u[0],u[3],t)+6*tri(u[0],u[2],t) for t in u]
wedge=ch([add(x,y) for x,y in combinations(L,2)])
assert V[-1]==wedge[-1]==-12 and wedge[1:5]==[0]*4
print("c2 c3 residual",c2,2*V[-1],res)
print("indices fundamental / wedge / quotient",V[-1],wedge[-1],V[-1]//4)
def slopes(x):
    J=[7,6,8,(21+x)/4]
    return [tri(i,J,J) for i in L]
def flows(x):
    return {(1,2):53+17*x,(1,4):45-31*x,(3,4):98+2*x,(5,2):16*x}
def compact(v):return ' '.join(map(str,v))
for x in [Q(0),Q(1,2),Q(1)]:
    w=flows(x)
    m=slopes(x)
    assert m==[sum((int(a==i)-int(b==i))*f for (a,b),f in w.items()) for i in range(1,6)]
    print("parameter",x,"degrees",compact(m),"flows 21 41 43 25",compact(w.values()))
t=z.Real('t')
m=slopes(t);f=flows(t)
def test(expect,*args):
    s=z.Solver();s.add(*args)
    assert s.check()==expect
bad=[m[i-1]!=sum((int(a==i)-int(b==i))*v for (a,b),v in f.items()) for i in range(1,6)]
test(z.unsat,z.Or(*bad))
for rank in [4,5]:
    side=z.And(t>0,t<=1) if rank==5 else t==0
    test(z.sat,side)
    E=[(a,b) for (a,b) in f if a<=rank]
    test(z.unsat,side,z.Or(*[f[e]<=0 for e in E]))
    closed=[]
    for k in range(1,rank):
        for idx in combinations(range(1,rank+1),k):
            val=sum(m[i-1] for i in idx)
            test(z.unsat,side,val>200)
            if all(a not in idx or b in idx for a,b in E):
                test(z.unsat,side,val>=0)
                closed.append(''.join(map(str,idx)))
    print("rank",rank,"nonempty proper subsets",2**rank-2,"closed",compact(closed),"violations UNSAT")
H=[1]*4
assert all(tri(l,H,H)==0 for l in L)
assert all(tri(i,H,H)==12 for i in u)
test(z.unsat,t>=0,t<=1,12*5**2<=200)
print("nonzero divisor penalty >=300, possible degree <=200")
# Positive rivals, deleted 43 isolates destabilizing 3, and at the wall U has degree zero.
test(z.sat,t>0,t<=1,m[2]>0)
test(z.sat,t==0,sum(m[:4])==0)
test(z.sat,t<0,t>=-1,sum(m[:4])>0)
print("deleted 43, unbroken wall, opposite chamber controls SAT")
