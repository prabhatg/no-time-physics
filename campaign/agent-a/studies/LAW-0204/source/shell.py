from pair import *
from sympy import symbols, cancel
from z3 import Reals,SolverFor,unsat
a,b,z=symbols('a b z')
assert cancel(-1/((a-z)*(b-z))-1/((a+z)*(b+z))-(2*a/(a*a-z*z)-2*b/(b*b-z*z))/(a-b))==0
assert cancel(-1/(a-z)**2-1/(a+z)**2-2/(a*a-z*z)+4*a*a/(a*a-z*z)**2)==0
x,y,g,h=Reals('x y g h')
s=SolverFor('QF_NRA')
s.add(g!=h,x!=0,x*g==x*h)
assert s.check()==unsat
from sympy import limit
A1,A2,B1,B2,U,VV=symbols("A1 A2 B1 B2 U V")
t=symbols("t")
expr=A1/t+A2/t**2-B1/t-B2/t**2+(U+t*VV)/t
assert limit(t*t*expr,t,0)==A2-B2
assert cancel(expr.subs({B2:A2,U:B1-A1}))==VV
assert cancel((a*b)**2*(1/a)*(VV/a)-b**2*VV)==0
print("partial fraction, Laurent, equal-shell scaling and nonzero residue identities passed")
def pieces(P,sea):
    n=10
    D,C,T,f=get(n,26,P,0,2)
    V=C+T
    if sea:
        for i,row in enumerate(lines(n,26,P,4)):V[i,i]+=sum(row,A(0))
    es=diag(D)
    size=len(es)//n
    out=[]
    for r in range(n):
        I=range(r*size,(r+1)*size)
        d=es[I[0]]
        for i in I:near(d,es[i])
        B=C1=C2=A(0)
        for i in I:
            B+=2*d*at(f,i)**2
            for j,e in enumerate(es):
                v=at(f,i)*V[i,j]*at(f,j)
                if j in I:
                    C1+=2*v
                    C2-=4*d*d*v
                else:
                    C1+=4*d*v/(d-e)
        assert B>0
        out.append((d*d-P*P,B,C1,C2))
    for tag in [150,199]:
        x=(A(tag)/100)**2
        E=(x+P*P).sqrt()
        b,d,j,l,u=linear(D,V,f,E)
        near(b,sum(B/(a-x) for a,B,_,_ in out))
        near(l,sum(t/(a-x)+w/(a-x)**2 for a,B,t,w in out))
        near(u,sum(t/(a-x)**2+2*w/(a-x)**3 for a,B,t,w in out))
    return out
for sea in [0,1]:
    rest=pieces(0,sea)
    for P in [1,2,3]:
        moving=pieces(P,sea)
        for i,((a,b,c,d),(w,y,z,t)) in enumerate(zip(rest,moving)):
            near(a,w); near(b,y)
            delta=(c-z)/(2*b)
            near(z+2*y*delta,c)
            if sea:assert (t-d)/b < -A('0.0001')
            else: near(t,d)
            print("shell",sea,P,i,*ticks(delta,(t-d)/b),flush=True)
        for tag in (150,199):
            x=(A(tag)/100)**2
            D=sum(b/(a-x)**2 for a,b,_,_ in rest)
            J=sum(2*b/(a-x)**3 for a,b,_,_ in rest)
            deltaB=sum((n[3]-r[3])/(r[0]-x)**2 for n,r in zip(moving,rest))
            deltaD=sum(2*(n[3]-r[3])/(r[0]-x)**3 for n,r in zip(moving,rest))
            X=-deltaB/D
            R=-(deltaD+J*X)/D
            W=sum(edge(P,4)) if sea else A(0)
            E=(x+P*P).sqrt()
            S=(W-X/(2*E))/((4+A(P)**2).sqrt()-E)
            if not sea: assert abs(S)<A('1e-22') and abs(R)<A('1e-22')
            print("corrected",sea,P,tag,*ticks(S,R),flush=True)
