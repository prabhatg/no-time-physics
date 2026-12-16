from spectrum import run
from sympy import symbols, integrate, Rational
t,r=symbols('t r')
for d in [2,4]:
    # Multiply the future cone fraction by the shell probability density.
    w=((2-t)**2-r**2)**(d//2)/2**d
    h=1 if d==2 else 6*r**2
    def total(g):
        return sum(integrate(integrate(h*g,(r,0,a)),(t,b,b+1)) for a,b in [(t,0),(2-t,1)])
    assert total(1)==1
    p=2*total(w)
    assert p==Rational(1,2 if d==2 else 10)
    print('pair probability',d,p)
for k in range(5,9):
    print('forced',10**k,*run(200,10**k))
