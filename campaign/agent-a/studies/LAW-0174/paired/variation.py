from sympy import symbols, Rational as Q, expand, Poly
t,r=symbols("t r")
T,R=Q(1,2),Q(49,100)
f=(1-(t/T)**2)**4
g=(1-(r/R)**2)**3*(1-Q(11,3)*(r/R)**2)
h=f*g
def radial(poly):
    return sum(c*R**(i+3)/(i+3) for (i,),c in Poly(poly,r).terms())
def integral(poly):
    return sum(c*R**(j+3)/(j+3)*2*T**(i+1)/(i+1) for (i,j),c in Poly(poly,t,r).terms() if i%2==0)
assert radial(g)==0
# Vol flat causal intervals divided by V=2pi/3
p=6*integral(h*(((1+t)**2-r**2)**2+((1-t)**2-r**2)**2)/16)
q=Q(3,4)*integral(h.diff(r)**2-h.diff(t)**2)
assert p>0 and q>0
print('Derivative ordered-pair probability',p,p.evalf(12))
print('Action epsilon² coefficient in pi/ell² units',q,q.evalf(12))
