"""Exact doublet spectra, readout, and gravity response."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=172
g,p,M,m,a,v,h,d,k,y,psi,phi,U,L,C=S.symbols('g p M m a v h d k y psi phi U L C',positive=True)
s=p*p
B=S.Matrix([[s,g*s],[g*s,M*M+a*s]])
R=S.sqrt(M**4/4+g*g*s*s)
W=s+M*M/2-R
assert S.simplify((B.subs(a,1)-S.eye(2)*W).det())==0
low=(1+a)*s/2+M*M/2-S.sqrt((M*M+(a-1)*s)**2/4+g*g*s*s)
series=S.series(low,p,0,8).removeO()
assert S.simplify(series-s+g**2*s**2/M**2-(a-1)*g**2*s**3/M**4)==0
V=S.Matrix([[v,h],[h,d]])
D=S.diag(0,M)
J=s*V**2+D**2+S.I*p*(V*D-D*V)
assert S.expand(J.det()-M**2*s*v**2-s**2*V.det()**2)==0
print('Dirac trace determinant',S.trace(J),S.factor(J.det()))
Q=S.Rational
g0=Q(120,169)
for u in (Q(7,13),-Q(7,13)):
    r=Q(17,13)
    mat=V.subs({v:1,d:r+u-1,h:S.sqrt((r-1)*(1-u))})
    assert S.trace(mat**2)==2 and mat.det()**2==1-g0**2
    # Exact full 8x8 characteristic polynomial in a collinear frame.
    X=S.Matrix([[0,1],[1,0]]); Z=S.diag(1,-1); Y=S.Matrix([[0,-S.I],[S.I,0]])
    eye=S.eye(2)
    H=p*S.kronecker_product(X,Z,mat)+S.kronecker_product(Z,eye,D)+m*S.kronecker_product(Y,eye,eye)
    target=((y*y-s-m*m)*(y*y-s-m*m-M*M)-g0**2*s*s)**2
    assert S.expand((y*S.eye(8)-H).det(method="berkowitz") - target)==0
    print('slow signed',u,'matrix',mat)
# Static sources. M_Pl=1, normalized contraction with STF along k.
z,b,l,rho=S.symbols('z b l rho',real=True)
f=k*(psi**2-2*psi*phi)-rho*phi-(M*M+C*k)*z*z/2+S.sqrt(Q(2,3))*k*z*(g*psi+l*rho/M**2)
sol=S.solve([S.diff(f,w) for w in (phi,psi,z)],(phi,psi,z),dict=True)[0]
assert S.simplify(sol[psi]+rho/(2*k))==0
assert S.simplify(sol[phi].subs(l,0)/sol[psi]-1-g*g*k/(3*(M*M+C*k)))==0
effective=rho*rho/(4*k)+rho*rho*(g-2*l*k/M**2)**2/(12*(M*M+C*k))
assert S.simplify(f.subs(sol)-effective)==0
tidal=S.factor(S.cancel(((effective-rho*rho/(4*k))*(k+M*M)*12/rho**2).subs(C,1)).subs(k,-M*M))
assert S.expand(tidal-(g+2*l)**2)==0
print("tidal residue numerator C=1",tidal)
def out(*v):print(*(x.str(12) if isinstance(x,A) else x for x in v))
g=A(120)/169
for p in (A('0.1'),A(1),A(2)):
    r=(1+4*g*g*p**4).sqrt()
    w=(p*p+(1-r)/2).sqrt()
    W=(p*p+(1+r)/2).sqrt()
    vg=p*(1-2*g*g*p*p/r)/w
    depth=1-1/(r*r)
    out('p/M, low high speed high_residue depth beat_Mt',p,w,W,vg,(1-1/r)/2,depth,2*A.pi()/(W-w))
out('fast over slow, inferred g',(1+g).sqrt()/(1-g).sqrt(),g)
for C in (A(1),1+g):
    eps=g*g/(3*C)
    x=1/C.sqrt()
    z=g*g/(3*(1+C))
    out('C epsilon range force(Mr=1) dynamics/lensing(k=M)',C,eps,C.sqrt(),1+eps*(1+x)*(-x).exp(),(1+z)/(1+z/2))
alpha=A(1)/137; r=A('0.01')
out('m/M, S drift, Eotvos, gap/M, radius*M',r,A(1)/2-10*g*g*r*r/3,5*alpha**2*r*r*g*g/8,3*r*alpha**2/16,2/(alpha*r))
