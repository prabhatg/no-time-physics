"""Independent field equation audit. Rosen jets to first probe order."""
import sympy as s
u,v,x,y,e,A,C,M,b=s.symbols('u v x y e A C M b',real=True)
J,f=[s.Function(n)(u) for n in ('J','f')]
p,q,a,d=[s.Function(n)(u,v) for n in ('p','q','a','d')]
coords=(u,v,x,y)
def check(label,z):
    r=s.simplify(s.expand(z))
    assert r==0,(label,r)
    print(label,'OK')
def cut(z):
    return z.expand().coeff(e,0)+e*z.expand().coeff(e,1)
P=s.Matrix([[p,q],[q,-p]])
g=s.diag(0,0,J**2,J**2)
g[0,1]=g[1,0]=-s.Rational(1,2)
g[2:,2:]=J**2*(s.eye(2)+e*P)
I=s.zeros(4)
I[0,1]=I[1,0]=-2
I[2:,2:]=(s.eye(2)-e*P)/J**2
assert (g*I-s.eye(4)).applyfunc(cut)==s.zeros(4)
F=s.zeros(4)
F[0,2]=J*f+e*a.diff(u)
F[0,3]=e*d.diff(u)
F[1,2]=e*a.diff(v)
F[1,3]=e*d.diff(v)
F=F-F.T
S=s.trace(I*F*I*F)/4
R=2*(F[0,2]*F[1,3]-F[0,3]*F[1,2])/J**2
U=S+A*S**2+C*R**2
density=(J**2/2*U).expand().coeff(e,2)
expected=a.diff(u)*a.diff(v)+d.diff(u)*d.diff(v)-J*f*(p*a.diff(v)+q*d.diff(v))+2*f**2*(A*a.diff(v)**2+C*d.diff(v)**2)
check('Maxwell and two parity-even quartics',density-expected)
# Scalar with b T:Y.
check('scalar shift in quadratic density',J**2/2*b*4*f**2-2*b*(J*f)**2)
T=((1+2*A*cut(S))*(F*I*F.T)+cut(S)*g).applyfunc(cut)
idx=range(4)
def D(i,z):return z.diff(coords[i])
Gamma={(i,j,k):cut(sum(I[i,l]*(D(j,g[l,k])+D(k,g[j,l])-D(l,g[j,k])) for l in idx)/2)
       for i in idx for j in idx for k in idx}
def ric(i,j):
    t=Gamma
    return cut(sum(D(k,t[k,i,j])-D(j,t[k,i,k])+sum(
        t[k,k,l]*t[l,i,j]-t[k,j,l]*t[l,i,k] for l in idx) for k in idx))
subs={J.diff(u,2):-f**2*J/(2*M**2)}
for photon,h,B in [(a,p,A),(d,q,C)]:
    subs[photon.diff(u)]=J*f*h/2-2*B*f**2*photon.diff(v)
    subs[h.diff(u,v)]=-f*photon.diff(v)/(M**2*J)-J.diff(u)*h.diff(v)/J
for i in idx:
    for j in range(i,4):
        eq=ric(i,j)-T[i,j]/M**2
        check('Ricci '+str((i,j)),eq.subs(subs))
# Matrix identities including an on-axis independent Maxwell control.
t,w,k,l=s.symbols('t w k l',positive=True)
check('Maxwell cosine',s.cos(k*t).diff(t)+k*s.sin(k*t))
check('Maxwell conversion',(-s.sin(k*t)).diff(t)+k*s.cos(k*t))
H=s.Matrix([[s.I*l,k],[-k,0]])
assert H.conjugate().T+H==s.zeros(2)
check('traceless generator square',((H-s.I*l*s.eye(2)/2)**2+(k*k+l*l/4)*s.eye(2)).norm())
# Anisotropic stress and EOM operator reduction.
r,c,z,h0,eta,T0,B0=s.symbols('r c z h0 eta T0 B0')
check('stress square',4*((t*t+w*w)/2)**2-((t*t-w*w)**2+4*t*t*w*w))
check('universal tensor blind',(A+2*r)-2*(B0+r)-(A-2*B0))
check('nonuniversal tensor',(A+2*t*t)-2*(B0+t*w)-(A-2*B0)-2*t*(t-w))
check('Ricci coefficients',(A+4*c+4*z)-2*(B0+c+eta+2*z)-(A-2*B0)-2*(c-eta))
check('KK determinant',(t*t+w*w)*(k*k+l*l)-(t*k+w*l)**2-(t*l-w*k)**2)
