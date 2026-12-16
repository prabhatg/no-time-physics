from sympy import symbols, expand, factor, simplify, Rational
b,s,t,h,c,y,z=symbols('b s t h c y z')
# y=1/(R+1), z=1/(1+b)
class E(dict):
    def __add__(self,q):
        r=E(self)
        for a,v in q.items():r[a]=r.get(a,0)+v
        return r
    def __neg__(self):return self*(-1)
    def __sub__(self,q):return self+(-q)
    def __mul__(self,q):
        if not isinstance(q,E):return E({a:v*q for a,v in self.items()})
        r=E()
        for a,v in self.items():
            for d,u in q.items():
                n=sum((d & ((1<<(i+1))-1)).bit_count() for i in range(3) if a>>i &1)
                r[a^d]=r.get(a^d,0)+v*u*(-1)**n
        return r
    def dag(self):
        return E({a:v*(-1)**(a.bit_count()*(a.bit_count()+1)//2) for a,v in self.items()})
I,X,Y,Z=[E({i:1}) for i in [0,1,2,4]]
V=I*b+X*s+Y*t
H=(X*s+Y*t)*z
U=-I
A=I*h+X*c
L=(A-V*A.dag()*U)*y
rho=(L.dag()*L)[0]*z/2
def anti(x):return x-x.dag()
def term(d):
    dA=(I*c-X*h)*Rational(1,2) if d==X else E()
    dL=(dA-V*(A.dag()*d+dA.dag()*U))*y
    # derivative of U^dag A2 − h.c. = −d + delta_mu_nu d
    w=anti(dL.dag()*A+L.dag()*dA)+dL.dag()*H*L+L.dag()*H*dL
    return (w[next(iter(d))]-int(d!=X))/2
expr=rho+(term(X)+term(Y)+2*term(Z))/4
if __name__=='__main__':
    # Reducing each direction first avoids replacing correlated moments separately.
    u,R,W=symbols('u R W')
    res=expand(expand(expr).subs(t**2,1-b**2-s**2))
    assert not res.has(t)
    reduced=res.subs({c**2:(1+u)/2,h**2:(1-u)/2,c*h*s:(1-u*u)/(2*R)})
    assert not reduced.has(c,h,s)
    assert reduced.as_poly(u).degree()<=2
    const,linear,quadratic=[expand(reduced).coeff(u,k) for k in range(3)]
    total=4*const+(4-W)*linear+(4-R*R+(W-1)**2)*quadratic
    x=total.subs({y:1/(R+1),z:R/(R+W-1),b:(W-1)/R})
    from contact import value
    num,den=value(W,R)
    from sympy import cancel
    assert cancel(x+num/den)==0
    print('Clifford average gives',factor(x))
