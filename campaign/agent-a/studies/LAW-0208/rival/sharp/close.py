from upper import *
import sympy as S
c=(m+F(1,2))**2
J=(b-a)*(c-a)
delta=4*W-D
u=S.Symbol('u'); y=S.Symbol('y')
def ratio(t):return cost(t)/C0*ar(J/((b-t)*(c-t))).sqrt()**3
def floor(v,p=16):return F(int((v*10**p).floor().unique_fmpz()),10**p)
def certify(P,x,z):
    f=S.Poly(S.cancel(P).as_numer_denom()[0],u)
    # Avoid dependence on the choice of signs in the reduced numerator.
    if f.eval(x)<0:f=-f
    assert S.cancel(P).subs(u,x)>0 and S.cancel(P).subs(u,z)>0
    assert f.count_roots(x,z)==0,(x,z)
    print("certified interval",x,z)
for x,ymax,weight in [(a,F(2),1),(F(2),b,3)]:
    assert 3*weight*ar(n+ymax-a)*ar((b-x)*(c-x)/J**3).sqrt()/8<ar(F(1,5))
p=F('2.212892')
Z=two(p)/C0
V=floor(Z,12)-F(1,10**11)
print("witness normalized",Z,"target",V)
M=4-y
H=delta/M
L=W-H
h=S.cancel((V-L*L)/(2*L*H))
assert S.cancel(h.diff(y)-(W**2-V)/(2*W*delta)-V*delta/(2*W**3*(M-delta/W)**2))==0
assert (W**2-V)/(2*W*delta)>F(1,4)
assert (W-delta/2)/4>W/5
assert h.subs(y,1/b)<0 and V<W**2
lam=(b-u)*(c-u)/J
# Squared test: a lower ratio R, evaluated on all intervals with positive lam.
U=F('2.18')
r2=floor(ratio(F(2)))
A0=p-F(1,10**12)
ra=ratio(A0);rb=ratio(p)
slope=(rb-ra)/ar(p-A0)
slo=floor(slope,8)
shi=slo+F(1,10**8)
print('R, slope',rb,slope)
for l,r,R in [(F('.5'),F(2),F(1)),(F(2),U,r2),
              (U,A0,floor(ra)+shi*(u-A0)),(A0,p,floor(ra)),(p,b,floor(rb)+slo*(u-p))]:
    # Terminate just after h changes sign.
    if r==b:r=F('2.218')
    if isinstance(R,F):assert 0<R<3
    else:assert 0<R.subs(u,l)<=R.subs(u,r)<3
    certify(R**2*lam**3-h.subs(y,1/u)**2,l,r)
assert h.subs(y,F(1)/r)<0
for N in (6,10,14):
    print(N,'width/gap lower upper 1e-14',tick(factor(N)*C0*ar(V)),tick(factor(N)*two(p))+1)
