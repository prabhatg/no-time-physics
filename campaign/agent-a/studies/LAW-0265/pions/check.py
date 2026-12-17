"""Exact charge/textures plus interval arithmetic. Intended for fixed-background stress tests."""
from itertools import product
from collections import Counter
from sympy import Matrix,diag,symbols,factor,eye,zeros,simplify
from flint import arb as A,ctx
import z3 as z
ctx.prec=160
def query(name,want,*terms):
    s=z.Solver()
    s.add(*terms)
    a=s.check()
    print(name,a)
    assert a==want
    if a==z.sat:print('  ', sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
R=Matrix([[1,1,1,2,2],[0,0,0,1,1],[2,8,8,1,1]])
C=Matrix([[0,1,0,0,1],[0,0,1,1,0],[1,0,0,0,1]])
A1,A2,A3,A4,A5=z.Ints('D Up Um Qp Qm')
alpha=(A1,A2,A3,A4,A5)
def constraints(M):
    return [sum(int(a)*b for a,b in zip(row,alpha))==0 for row in M.tolist()]
query("other_diagonal",z.unsat,*constraints(R),z.Or(A1!=0,A2+A3!=0,A4+A5!=0))
for i in range(4):
    rc=R.col_join(C[:i,:])
    print("links",i,"rank",rc.rank())
    query('rotation_'+str(i), z.sat if i<3 else z.unsat,*constraints(rc),z.Or(*[v!=0 for v in alpha]))
assert R.nullspace()==[Matrix([0,-1,1,0,0]),Matrix([0,0,0,-1,1])]
# Allowed charged Higgs Yukawas by hypercharge (sixths) and PQ.
# Each Q^c is distinct. Q^c has Y=-1/6 and PQ charge -s.
assert [(x,i,j) for x,y,ys in [('U',4,[1,-1]),('D',-2,[1])] for i in ys for j in (1,-1)
        if i+j==0 and abs(y-1)==3]==[('U',1,-1),('U',-1,1),('D',1,-1)]
x,y,q,u,d,h,t=symbols('x y q u d h t',real=True)
p=symbols('p:9',real=True)
# Q+ Q- U+ U- or Q+ Q- D+ on both sides
U=Matrix([[q*x,0,p[0],p[1]],[0,q*y,p[2],p[3]],[0,p[6],u*x,0],[p[7],0,0,u*y]])
D=Matrix([[q*x,0,p[4]],[0,q*y,p[5]],[0,p[8],d*x]])
assert factor(D.det()-q*x*(q*d*x*y-p[5]*p[8]))==0
assert simplify(U.det().subs({x:x*t,y:y/t})-U.det())==0
u0=U.subs({x:0,y:0}); d0=D.subs({x:0,y:0})
# Enumerate generic ranks by nonvanishing minors over polynomial ring.
def ranks(M,allowed):
    masks=[]
    for a in range(1,M.rows+1):
        from itertools import combinations
        for l in combinations(range(M.rows),a):
            for r in combinations(range(M.cols),a):
                e=M.extract(l,r).det().expand()
                for term in e.as_ordered_terms():
                    if term!=0:masks.append((a,term.free_symbols))
    return max([0]+[k for k,m in masks if m<=allowed])
def generic(M):
    return {tuple(g):ranks(M,set(g)) for g in subsets(sorted(M.free_symbols,key=str))}
def subsets(s):
    return ([j for j,a in zip(s,mask) if a] for mask in product([False,True],repeat=len(s)))
a=generic(u0);b=generic(d0)
rc=Counter(i+j for i in a.values() for j in b.values())
print("512 textures total ranks",sorted(rc.items()))
assert sum(rc.values())==512 and max(rc)==6 and rc[6]==21
print("volume squared",factor((u0.T*u0).det()),factor((d0.T*d0)[1:,1:].det()))
w=dict(zip(p,[0,-h,-h,0,0,-h,h,h,h]))
T=diag(U,D).subs(w)
assert factor(T.det()-q*x*(q*u*x*y+h**2)**2*(q*d*x*y+h**2))==0
print("paired determinant",factor(T.det()))
T0=T.subs({x:0,y:0})
assert T0.T*T0==diag(h*h,h*h,h*h,h*h,0,h*h,h*h)
B=T.subs({h:0,x:1,y:1})
P=(T0.T*T0*B.T*B).trace()+((T0.T*B+B.T*T0)**2).trace()/2
print("P times f^2",factor(P))
# For 2 by 2 block with entries q x, -h, h, u x, the minimum squared
# singular value is bounded by 4qu h^2/(q+u)^2 from below.
F=Matrix([[q*x,-h],[h,u*x]])
S=F.T*F-4*q*u*h**2/(q+u)**2*eye(2)
assert factor(S.det()-(q*u*x*x-(q-u)**2*h*h/(q+u)**2)**2)==0
print("lower gap",factor(S.det()))
def out(k,*vals): print(k,*[A(a).str(10) for a in vals])
M=A('2.435e18'); f=(M*A('.938272')).sqrt();H2=A(1555850)**4/(3*M*M)
g=A('.052662'); B0=16*A.pi()**2; goal=A('2.0071e-15')
r=A(45000)/f; s=A(300000)/f
Pmax=g*H2*B0/12
hmax=(Pmax/6/((r*r+s*s-r*s)**2*r*r).root(3)).sqrt()
def scale(l7,hh):
    return (l7**19*hh**12).root(31)
def amplitude(l7,hh):
    return scale(l7,hh)**3*r/goal
paired=2*(r*r+s*s+(r-s)**2)+2*r*r
hp=(Pmax/paired).sqrt()
out('H f r s Pmax hmax hp',H2.sqrt(),f,r,s,Pmax,hmax,hp)
for l in ['1.048e-5','1.578e-5','1.728e-5','3.462e-5']:
    l7=A(l); hreq=((goal/r)**(A(31)/3)/l7**19).root(12)
    out("L7 L1_upper K10fraction L1_paired K10paired",l7,scale(l7,hmax),10*amplitude(l7,hmax),
        scale(l7,hp),10*amplitude(l7,hp))
    out("h_K1 sqrt2h/v U_min U_paired",hreq,A(2).sqrt()*hreq/246,g*(hreq/hmax)**2,g*(hreq/hp)**2)
    out('h_K10 U_min U_paired',hreq/10**(A(31)/36),g*(hreq/hmax)**2/10**(A(31)/18),g*(hreq/hp)**2/10**(A(31)/18))
for m in ['.001','.002','.005']:
    l7=A('1.048e-5')
    out('X abs_m2_over_H2 if Sigma=L7^3 F=L7',m,2*s*A(m)*l7/H2,2*r*A(m)*l7/H2)
l7upper=(A('.4')**27*(A('.003')*A('.006')*A('.12')/(A(45000)**5*A(300000)**2))**2).root(19)
out('DUUQQL L7 box high K10 global fraction',l7upper,10*amplitude(l7upper,hmax))
# link pair cost at fixed |a| and |b| is smallest for opposite real signs
a,b=symbols("a b",real=True)
assert factor(a*a*u*u+b*b*q*q+(q*a-u*b)**2-(u*u+q*q-q*u)*(a*a+b*b)-q*u*(a-b)**2)==0
assert hmax<A('.001936') and 10*amplitude(l7upper,hmax)<A('.18233')
# AM–GM extremizer, up and down link scales. Check against EFT domains.
W=r*r+s*s-r*s
a=(Pmax/(6*W)).sqrt()
b=(Pmax/(6*r*r)).sqrt()
best=(a**4*b**2).root(6)
assert (best-hmax).contains(0)
out('optimal hup hdown one-flavor scale ratio minimum gap/L1',a,b,scale(l7upper,hmax),a/scale(l7upper,hmax))
out('optimal link cold fractional determinant shift', (1+(a/A(45000))*(a/A(300000)))**2*(1+(b/A(45000))**2)-1)
