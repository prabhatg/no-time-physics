from fractions import Fraction as F
a=F(1,32768)
s=F(1,2000)
b=F(142,10000);d=F(208,1000)
assert b*b>2*F(3,4)**32 and d*d>2*F(3,4)**32*320**2/480
A=2*(s*s*(b*b+d*d)+2*s*b*d)
B=2*(s+s*s)*(b+d)
C=4*(s+s*s)
m=F(7184,10000)-C
l0=F(4502,10**6);l1=F(2506,10**6)
assert l0*l0>F('2.02594e-5') and l1*l1>F('6.27825e-6')
z0=a-A-20*B**2-l0**2/(m-F(1,20))
z1=-A-20*B**2-l1**2/(m-F(1,20))
print('A B C m',*(float(v) for v in (A,B,C,m)))
print('orthogonal lower and trial upper',*(float(v) for v in (z0,z1,-a+A)))
print('gap lower',float(min(z0,z1)+a-A))
assert min(z0,z1)+a-A>F(7,10**6)
for V in (2,4,8,64,512):
    print('volume and determinant projection coefficient',V,V**-15)
