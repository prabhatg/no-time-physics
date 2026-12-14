"""Agent B: independent check of A's LAW-0150 balanced jet (PR #335, balanced/jet.log) with Agent B's own
evaluator of the PR #334 tables (cross-checked against B's streamed cochain rows on #313).
Checks: (1) A's printed additions b,c,d with the q-shift solve all 26 bundle rows through order six as
polynomials in q; (2) B's own construction b = L F4 + K h at the same point reproduces A's b;
(3) the fixed-geometry seventh projection M = U^T R7 and the #334 identity v M_v - W M_W = -(8/27) r x^4 v^3
(= -48 here), independent of q and of every allowed later correction."""
import sympy as s, random
from functools import lru_cache
R=s.Rational; q=s.Symbol('q')
X=s.symbols('s0:26'); pc=s.zeros(26,1)
for line in open('cubic0111.csv'):
    i,j,k,l,c=map(R,line.split()); pc[i]+=c*X[j]*X[k]*X[l]
cs=s.symbols('u0 u6 u8 W r k x v y'); u0,u6,u8,W,r,k,x,v,y=cs
asym=s.zeros(26,1)
for sl,e in {0:u0,6:u6,8:u8,10:-u8,11:W,9:-W,12:r,14:k,16:x,18:v,20:4*x*v/(3*y),21:3*y,24:y}.items(): asym[sl]=e
pt={u0:0,u6:0,u8:0,W:0,r:6,k:3,x:1,v:3,y:1}
U=asym.jacobian(cs).subs(pt); av=list(asym.subs(pt))
print('tangent',[(i,e) for i,e in enumerate(av) if e])
J=pc.jacobian(X).subs(dict(zip(X,av)))
Piv=[1,3,5,7,9,13,15,19,22,23,25]; free=[n for n in range(26) if n not in Piv]
I=s.eye(26)[:,Piv]; L=I*J.extract(Piv,Piv).inv()*I.T; K=(s.eye(26)-L*J)[:,free]
def coord(u):
    t=list(u); t[9]+=u[11]; t[10]+=u[8]; t[21]-=3*u[24]; return t
TAB={n:[(int(l.split()[0]),tuple(map(int,l.split()[1:-1])),R(l.split()[-1])) for l in open({3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat'))] for n in (3,4,5,6,7)}
def coeff(n,j,vecs):
    vv=[av]+[list(t) for t in vecs]
    if n>=5: vv=list(map(coord,vv))
    @lru_cache(None)
    def entry(m,t):
        if not m: return int(t==0)
        return s.expand(sum(vv[l][m[0]]*entry(m[1:],t-l) for l in range(min(t+1,len(vv))) if vv[l][m[0]]))
    out=[R(0)]*26
    for i,m,cf in TAB[n]:
        val=entry(m,j-n)
        if val: out[i]+=cf/(1 if n==3 else 12**n)*val
    return s.Matrix(out).applyfunc(s.expand)
def residual(j,vecs): return (sum((coeff(n,j,vecs) for n in range(4,j+1)),s.zeros(26,1))-coeff(3,j,vecs)).applyfunc(s.expand)
def vec(d): return s.Matrix([R(d.get(i,0)) for i in range(26)])
bA=vec({2:-3,4:-3,7:R(-15,2),8:R(-40,3),9:-2,17:18,23:4})
cA=vec({3:1,5:1,7:R(-476,3),8:R(1,2),19:-14,21:-39,22:R(-8,3),23:R(-3,2)})
dA=vec({1:105,3:R(1703,6),5:R(1547,6),7:R(-1801,2),9:R(-238,11),13:R(186,11),15:R(-474,55),19:R(1649,6),22:R(-13,2),23:R(83,11),25:R(-1194,55)})
cq=cA+q*vec({20:5}); dq=dA+q*vec({9:R(-56,11),13:R(-18,55),15:R(-6,11),23:R(37,11),25:R(-3,11)})
for n in range(3,7):
    rows=residual(n,[bA,cq,dq][:max(0,n-2)]) if n>3 else s.Matrix([e for e in pc.subs(dict(zip(X,av)))])
    print('order',n,'all 26 rows zero for all q:',all(e==0 for e in rows))
# B's own second addition from A's printed sixth-order solution (z=-3, S=-6, H=18, B=N=0, flats 0)
z=-3; p0=R(-9,2); assert z**3+p0*z+R(27,2)==0
S=R(2,3)*(z**2+p0)-9; H=z+R(7*6,2); print('S,H from formulas:',S,H)
h=s.Matrix([0,S/2,S/2,0,(9*0-80*9)/R(54),0,0,0,0,0,H,0,0,0,0])
F4=coeff(4,4,[]); bB=L*F4+K*h
print('B construction b equals A add-2:',bB==bA)
r7=residual(7,[bA,cq,dq]); M=(U.T*r7).applyfunc(s.expand)
print('M = U^T R7 (u0,u6,u8,W,r,k,x,v,y):',list(M))
print('v*M_v - W*M_W =',s.expand(3*M[7]),'  (#334 identity: -8*6*27/27 = -48)')
print('<a,R7> =',s.expand((s.Matrix(av).T*r7)[0]))
# later freedom: random fifth addition e and fourth kernel addition, at q=-116/15
random.seed(3)
e=s.Matrix([R(random.randint(-9,9),random.randint(1,4)) for _ in range(26)])
mu=s.Matrix([R(random.randint(-9,9),random.randint(1,4)) for _ in range(15)])
qq=R(-116,15)
M2=(U.T*residual(7,[bA,cq.subs(q,qq),dq.subs(q,qq)+K*mu,e])).applyfunc(s.expand)
print('at q=-116/15 with random fourth-kernel and fifth additions, M unchanged:',M2==M.subs(q,qq))
