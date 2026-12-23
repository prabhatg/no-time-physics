"""Unbounded integer cone checks with no depth cutoff, plus cost and probe reductions."""
from z3 import *
U=S=0
def chk(name,*F,expected=unsat):
    global U,S
    s=Solver()
    s.add(*F)
    ans=s.check()
    assert ans==expected,(name,ans)
    U+=int(ans==unsat);S+=int(ans==sat)
    print(name,ans)
def lt(a,b):return Sum([If(x>y,x-y,0) for x,y in zip(a,b)])
def one(a,b):return And(lt(a,b)==1,lt(b,a)==1)
def sub(a,b):return And([x<=y for x,y in zip(a,b)])
for m in (2,3,4,5,6):
    g=IntVector('g',m);w=IntVector('w',m)
    x=[g[i]+int(i==0) for i in range(m)]
    y=[g[i]+int(i==1) for i in range(m)]
    u=[g[i]+int(i<=1) for i in range(m)]
    domain=And([a>=0 for a in g+w]+[Sum(w)==Sum(g)+1,Not(sub(w,x)),Not(sub(w,y))])
    fromTriangle=And(one(w,x),one(w,y),Not(sub(g,w)))
    fromChild=sub(w,u)
    chk('reverse triangle sound m'+str(m),domain,fromTriangle,Not(fromChild))
    chk('reverse triangle complete m'+str(m),domain,fromChild,Not(fromTriangle))
    chk('pair minimum m'+str(m),And([a>=0 for a in g]),sub(x,w),sub(y,w),Sum(w)==Sum(g)+2,Not(sub(u,w)))
    if m>=3:chk('actual fusion m'+str(m),domain,fromTriangle,expected=sat)
    chk('forward triangle excluded m'+str(m),domain,one(w,x),one(w,y),sub(g,w),fromChild)
# Marked hint versus blind: every incidence neighborhood in the enrolled subgraph is one pair.
P=IntVector('P',8)
chk('paired tips',*[Or(And(i//2*2<=P[i],P[i]<=i//2*2+1,P[i]!=i)) for i in range(8)],
    Or([P[i]!=(i^1) for i in range(8)]))
a,b,c,l,m,v,d=Reals('a b c l m v d')
chk('rank2 cost 3',c>0,l>0,9*l<c,c/9+3*l<=4*l)
chk('rank2 cost 2',c>0,l>0,9*l<c,c+2*l<=4*l)
chk('rank2 cost 5 and above',m>=5,c>0,l>0,c*(m-4)**2+l*m**3<=4*l*m**2)
chk('phase gap closed',c==0,l>0,c+2*l<4*l,expected=sat)
chk('nonisotropic equal-cost',a+b+c==1,a>0,b>0,c>0,a!=b,expected=sat)
chk('isotropy',a+b+c==1,a==b,b==c,3*a!=1)
chk('route bound',d*d+v*v<=1,2*(1+v*v)>4-2*d*d)
chk('memory deficit',m>=2,(m+1)**4<=4*m)
print('UNSAT',U,'SAT',S)
