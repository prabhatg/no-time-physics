"""Post-score coefficient of q^2 and its independent large-density limit."""
import trace as h
import numpy as np
import sympy as s
t,y,p=s.symbols('t y p',positive=True)
I=[s.log((1+s.sqrt(1-y))/s.sqrt(y)),s.sqrt(1-y)]
for n in range(2,6):
    I.append((s.sqrt(1-y)+(n-1)*y*I[n-2])/n)
b=[];c=[]
for f in [4*(t*t-y)/3,4*(3*t*t-2*y)/15,(t*t+y)/15]:
    poly=s.Poly((1-t)*(t*t-y)*f/2,t)
    H=sum(poly.nth(i)*I[i] for i in range(6))
    series=s.series(H,y,0,4).removeO().expand()
    b.append(series.coeff(y,2).coeff(s.log(y)))
    c.append(series.coeff(y,3))
def weight(v,P):return v[0]-P*v[1]+P*(P+1)*v[2]
print('log and cubic',b,c)
M=-s.gamma(p)*(p-1)*(2*p-3)*(2*p-1)/3
pre=16*s.pi/s.sqrt(6)
k=s.pi/24
z=s.Rational(3,2)
lead=s.simplify(pre*weight(b,z)*s.diff(M,p).subs(p,z)/(4*k**z))
sub=s.simplify(pre*weight(c,2)*M.subs(p,2)/(2*k**2))
print('leading',lead,'next',sub)
assert lead==z and s.simplify(sub-144/(5*s.sqrt(6)*s.pi))==0
a,w=h.rule(320);T=a[:,None];r=T*a[None,:]
for rho in [4096,65536]:
    v=rho*np.pi/24*(T*T-r*r)**2
    F,G,H=h.kernel(v)
    d=16*np.pi*rho**1.5/np.sqrt(6)*np.sum(w[:,None]*w[None,:]*T*(1-T)*r*r*(4/3*r*r*F+4/15*(T*T+2*r*r)*G+(2*T*T-r*r)*H/15))
    print('rho, q2 coefficient and asymptote',rho,'%.8f %.8f'%(d,float(lead+sub/s.sqrt(rho))))
