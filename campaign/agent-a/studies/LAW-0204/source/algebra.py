from z3 import *
def check(label, bad, *hyp):
    s=SolverFor("QF_NRA")
    s.add(*hyp,bad)
    r=s.check()
    print(label,r)
    assert r==unsat
a,b,c,d,e,f,g,h,k,p,q,t,v,x,y,m,z=Reals("a b c d e f g h k p q t v x y m z")
check("C-even plus spectator forbidden",a!=0,a==-a)
check("single source minor",a*d!=b*c,k*b==a,k*d==c)
check("symmetric cloud contraction",2*(a-x)-(b-x)-(c-x)!=(a-b)+(a-c))
check("pole score",2*e*g*t*d!=2*e*d*v+b-a,
      d*x+b==a,2*e*g*t==2*e*v-x)
check("residue ratio",d*y!=a-b-x*c,d*y+b+x*c==a)
check("boost defect integrated",x!=a-b,a==x+b)
check("positive sea blocking",b/(c+d)<=0,b>0,c>0,d>0)
s=Solver()
s.add(k!=0,p!=0,f!=0,(1+k*p*p)*f!=f,(1+k*0)*f==f)
assert s.check()==sat
print("rival",s.model())
from sympy import symbols,simplify,diff,sqrt
D,E,x,V,z=symbols('D E x V z',positive=True)
plus=1/(D+z*V-sqrt(x))
minus=1/(D+z*V+sqrt(x))
B=plus+minus
assert simplify(diff(B,z).subs(z,0)+V*((D-sqrt(x))**-2+(D+sqrt(x))**-2))==0
assert simplify(diff(B,x,2).subs(z,0)-4*D/(D**2-x)**3)==0
assert simplify(diff(B,z,x).subs(z,0)+V*((D-sqrt(x))**-3-(D+sqrt(x))**-3)/sqrt(x))==0
print('both frequency derivative identities exact')
