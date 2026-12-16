import sympy as s
x=s.Symbol('x',positive=True)
k=s.Symbol('k',positive=True)
r=k*k
K= -k*(r*r-4)/2*(1-k/s.sqrt(r+4))+2*k**3*(r-2)/(r+2+s.sqrt(r*r+4))+2*(r+2)/k*(2*s.asinh(k/2)-s.asinh(r/2))
print('low k',s.series(K,k,0,4))
h=s.sqrt(1+4*x*x)
j=s.sqrt(1+4*x**4)
B=-2*(1-4*x**4)/(h*(1+h))+2*(1-2*x*x)/(1+2*x*x+j)+2*x*x*(1+2*x*x)*s.log((1+h)**2/(2*(1+j)))
print('high k after y³',s.series(B,x,0,10))
print('log transforms',s.simplify((k+s.sqrt(k**2+4))**2/(2*(k**2+s.sqrt(k**4+4)))-((1+h)**2/(2*(1+j))).subs(x,1/k)))
R,U,Z=s.symbols('R U Z')
A=R**2-4*U**2
a=(R**2-4)*(R**2+4*U**2)/A**2
f=a-(R-2+4*(R+2)/A)/(R+2+2*Z)-2*R*Z/A
g=4*(R**4 + 3*R**3*U**2 - R**3*Z**2 - R**3*Z - 2*R**3 + 4*R**2*U**2*Z - 2*R**2*U**2 - 2*R**2*Z - 4*R**2 - 4*R*U**4 + 4*R*U**2*Z**2 + 4*R*U**2*Z + 8*U**4 - 8*U**2*Z)/((R - 2*U)**2*(R + 2*U)**2*(R + 2*Z + 2))
assert s.simplify(f-g)==0
print('projected combinations exact')
