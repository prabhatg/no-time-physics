"""Algebraic calibration, exact real-root isolation, Arb pulse transfer."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=224
N=S.Rational
x,y=S.symbols('x y')
P,H,J,G=map(N,['.443923313481635','.0296930900839314','.00189014247736816','13.2910390806844'])
def paired(q):
    def f(z):return 12*q*q*z/((z+q)*(z+4*q))
    return (y*f(x)+x*f(y))/(G*(y-x))
f,h=[S.fraction(S.cancel(paired(q)-v))[0] for q,v in [(N(1,4),P),(N(1,16),H)]]
seq=S.subresultants(f,h,y)
u,v=[S.Poly(poly,y) for poly in seq[-2:]]
assert (u.degree(),v.degree())==(1,0)
def ar(n):return A(int(n.p))/int(n.q)
def val(poly,z):
    a=A(0)
    for c in S.Poly(poly,x).all_coeffs():a=a*z+ar(c)
    return a
def fmt(*args):return ' '.join('%.12g'%float(i) for i in args)
sol=[]
for (l,r),m in S.intervals(v.as_expr(),eps=N(1,10**54)):
    if l<12 or r>14:continue
    X=ar((r+l)/2)+A(0,ar(r-l))
    Y=-val(u.nth(0),X)/val(u.nth(1),X)
    assert X>0
    if Y>X and Y<15:
        sol.append((X,Y))
assert len(sol)==1
s,t=sol[0]
p=(1-s/t)/2
a=1/(2*p)
b=a-1
g=ar(G).sqrt()
print('degrees, real roots in target box, s t p r A B',u.degree(),S.degree(v.as_expr(),x),len(sol),fmt(s,t,p,s/t,a,b))
def pair(q):
    return sum(d*12*q*q*z/((q+z)*(4*q+z))/(g*g) for z,d in [(s,a),(t,b)])
for i,target in enumerate([P,H,J]):
    v=pair(A(1)/4**(i+1))
    print('moment and relative difference',i,fmt(v,v/ar(target)-1))
    if i<2:assert (v-ar(target)).contains(0)
    else:assert abs(v/ar(target)-1)<A('.01')
def atom(z,d):
    q=A(1)/4
    w=(z+q).sqrt()
    pi=A.pi()
    mid=sum(c*((j*pi).cos()-w.cos())/(w*w-(j*pi)**2) for j,c in enumerate([A(3)/8,-A(1)/2,A(1)/8]))
    F=3*pi**4*w.sin()/(w*(w*w-pi*pi)*(w*w-4*pi*pi))
    sine=F*(2*w).sin()/w
    l=w/4
    C=15*((3-l*l)*l.sin()-3*l*l.cos())/l**5
    return [d/g**2*(q-pi*pi-z+z*z*mid),d/g**2*z*z*sine,-d/g*z*sine,d*sine,d/g**2*z*z*sine*C,d/g*z*z*sine*C]
odd,even=atom(s,a),atom(t,b)
for sign in [1,-1]:
    T=[sign*j+k for j,k in zip(odd,even)]
    if sign==1:T[0]+=1
    print('odd sign, projected mid, delayed, mixed, h massive, window record, window filtered mixed',sign,fmt(*T))
    assert (T[5]-g*T[4]).contains(0)
    if sign==1:
        for z,val0 in zip(T,[-102.4077738,155.6807759]):assert abs(z/val0-1)<A('.01')
print('q, relative total cross, relative total direct, signed massive coherence amplitude')
for q in map(A,['.01','.1','1','10','100']):
    o=a/(q+s);e=b/(q+t)
    cross=1+q*(e-o)
    assert (cross-s*t/((q+s)*(q+t))).contains(0)
    print(fmt(q,cross,1+q*(e+o),(e-o)/(e+o)))
