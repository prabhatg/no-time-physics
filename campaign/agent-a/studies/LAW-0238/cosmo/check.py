import sympy as s
p,h,t,u,v,b=s.symbols('p h t u v b')
a=1+t
l=(1/p-a)/3
w=(t/p-a)/3
r=s.solve((b+2*a*l)*(1-2*p)-p*(6*l**2-2*b+t/p*(4*l-2*w)-2*a*l),b)[0]
print('second coefficient',s.factor(r))
assert s.cancel(r+2*t*(t-1)/(3*p))==0
assert s.expand((4*u-1)*(4*v-1)-(2*u+2*v-1)**2+4*(u-v)**2)==0
X=3*h*(1-h)
D=X+2*p*h**3
assert s.cancel(4-4*D*s.diff(X,h)/(X*s.diff(D,h))-8*p*h*h*(2-h)/((1-h)*s.diff(D,h)))==0
print('hub curvature, gradient rank term determinant verified')
