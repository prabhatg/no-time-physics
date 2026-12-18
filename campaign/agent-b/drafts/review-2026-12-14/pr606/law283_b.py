import sympy as sp, math, itertools, random
print("== fourth-moment obstruction")
print("75*8^4/48 =",sp.Rational(75*8**4,48))
a,b,c,d=sp.symbols('a b c d',real=True)
# AM-GM: a^4+b^4+c^4+d^4-4abcd = sum of squares
expr=a**4+b**4+c**4+d**4-4*a*b*c*d
sos=(a**2-b**2)**2+(c**2-d**2)**2+2*(a*b-c*d)**2
print("SOS identity holds:",sp.expand(expr-sos)==0)
print("== six Einstein conditions")
A,B,C,D,E,u,v=sp.symbols('A B C D E u v')
sol=sp.solve([2*A+C+4*E,A+B+C+D-3*E,2*B+D+2*E,2*A+C-4*E,u,v],[B,C,D,E,u,v],dict=True); print("kernel:",sol," codimension 7-1 =",6)
print("== odd harmonic coefficient")
w=sp.Rational(2*16*9*2**4,(120*30)**2)
print("unit spacing",w*(9*-144+6*-104+1*-76),"target",sp.Rational(-3992,5625))
print("sqrt2 spacing",w*16*-144,"target",sp.Rational(-512,625))
print("== strip length 1/ln(76/55) =",1/math.log(76/55))
print("== F4 quotient fit: fifth coefficient -E/U^2 =",-sp.Rational(-3125,594)/sp.Rational(-23200,297)**2,"target 1485/1722368 ->",sp.Rational(1485,1722368))
