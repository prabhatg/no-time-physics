import sympy as s
j=s.symbols('j')
def M(j,a=0,b=0):return 24/((2*j+a+1)*(2*j+a+2)*(2*j+a+3)*(4*j+a+b+4))
def t(j):return s.factor((M(j,1,0)+M(j,0,1))/M(j))
def u(j):return s.factor((M(j,2,0)+2*M(j,1,1)+M(j,0,2))/M(j))
h=s.Rational(1,2)
base=M(j)*M(j+1)
end=s.factor(1-2*t(j+1)+u(j+1))
cross=s.factor(1-t(j+1)-(t(j+1)-u(j+1))*(1-t(j)/2))
inside=s.factor(s.Rational(3,5)*end+s.Rational(2,5)*cross-4*M(j+h)*M(j+1+h)/(30*base))
p=(2*j+1)*(2*j+2)*(2*j+3)/6
for a in [M(j),t(j),u(j),end,cross,inside,p*base,p*base*(2*end+j*inside)]:
    print(s.factor(a),'parts',s.apart(a,j))
