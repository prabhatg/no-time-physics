"""Series at fixed conserved ratio through fourth order, symbolic p, k."""
import sympy as s
p,k,b=s.symbols('p k b')
c=p/(1-2*p)
class Jet:
    def __init__(self,x):
        if isinstance(x,Jet): self.d=x.d
        else:self.d=x if isinstance(x,list) else [x,0,0,0,0]
    def __add__(self,x):return Jet([a+b for a,b in zip(self.d,Jet(x).d)])
    __radd__=__add__
    def __sub__(self,x):return self+(-Jet(x))
    def __rsub__(self,x):return -self+x
    def __neg__(self):return Jet([-a for a in self.d])
    def __mul__(self,x):
        a,b=self.d,Jet(x).d
        return Jet([sum(a[j]*b[m-j] for j in range(m+1)) for m in range(5)])
    __rmul__=__mul__
    def __pow__(self,n):
        return Jet(1) if n==0 else self*(self**(n-1))
    def coeff(self,n):
        return s.factor(self.d[n])
D=Jet([0,1,0,0,0])
u,v,F=Jet(1),Jet(1),Jet(0)
def equations():
    return [F*u**2*(1-2*p)-p*(u**3+v**3-2+k*((u-1)**3+(v-1)**3)),
            (F-D)*u**3+3*(u-1)*u**2+k*(u-1)**3,
            F*u**2*v**2+3*(v-1)*v**3+k*(v-1)**3*v-b*D*u**4]
for n in range(1,5):
    H,L,R=[eq.coeff(n) for eq in equations()]
    F.d[n]=s.factor(-H-p*(L+R))
    u.d[n]=s.factor((-L-F.d[n])/3)
    v.d[n]=s.factor((-R-F.d[n])/3)
    for eq in equations():assert eq.coeff(n)==0
    print('F coefficient',n,F.d[n])
assert F.d[1]==p*(1+b)
assert F.d[2].subs(b,1)==0
assert all(k not in x.free_symbols for x in F.d[1:4])
print('k coefficient',s.factor(s.diff(F.d[4],k)))
assert s.diff(F.d[4],k,2)==0
q=s.symbols('q')
p0=s.Rational('.0086543123993')
coeffs=s.Poly(s.diff(F.d[4],k).subs({p:p0,b:q+1}),q).all_coeffs()
assert all(a>0 for a in coeffs)
print('positive k coefficients descending in (b-1)',*[float(a) for a in coeffs])
print('equal split cubic',s.factor(F.d[3].subs(b,1)))
assert F.d[3].subs({p:p0,b:1})!=0
