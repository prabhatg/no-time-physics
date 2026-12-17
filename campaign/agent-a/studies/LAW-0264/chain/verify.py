"""Constructed adversary in the identical-charge charged Dirac sector. Units m, f."""
import sympy as s
import mpmath as mp
mp.mp.dps=50
t,p,r=s.symbols('t p r',real=True)
a=10
C=s.Matrix([[0,a*t,0,t,0],[a*t,0,a,0,0],[0,a,t,0,a*t],[t,0,0,0,a],[0,0,a*t,a,t]])
S=s.Matrix([[5,5*t],[5*t,10]])
M=s.diag(C,S)
A,B=M.subs(t,0),M.diff(t)
# q_L + q_R + w = 0, w=0 for bare, +1 for Phi, -1 for conjugate.
ql=[0,0,1,0,1,0,1]; qr=[-1,-1,0,-1,0,0,-1]
for i in range(7):
    for j in range(7):
        w=-ql[i]-qr[j]
        if A[i,j]: assert w==0
        if B[i,j]: assert abs(w)==1
assert -sum(ql)-sum(qr)==1
v=s.Matrix([1,0,-1,1,0,0,0])
assert (A+B)*v==v and v.dot(B*v)==v.dot(v)==3
D=s.factor(M.det())
print('D(t)',D,'winding',-sum(ql)-sum(qr))
assert D==30100*25*t**3*(2-t**2) or s.expand(D-30100*25*t**3*(2-t**2))==0
print('cold log derivative',s.cancel(D.diff(t)/D).subs(t,1))
assert A.rank()==6 and A.singular_values().count(0)==1
print('singular origin',sorted(A.singular_values()))
# Isolate the 7 signed roots by exact rational Sturm-style interval methods.
poly=(A+B).charpoly().as_poly()
roots=poly.intervals(eps=s.Rational(1,10**34))
assert len(roots)==7 and all(n==1 for _,n in roots)
assert all(l>1 or h < -1 or h==l==1 for (l,h),n in roots)
print('cold characteristic',poly.as_expr().factor())
sv=sorted(abs(mp.mpf(str(s.N((l+h)/2,40)))) for (l,h),n in roots)
print('singular cold',*[mp.nstr(x,14) for x in sv])
# Implicit derivative of the simple signed eigenvalue lambda(t) near 1
x=s.symbols('x')
F=(x*s.eye(5)-C).det()
dd=s.cancel(-(F.diff(t,2)+2*F.diff(t,x)+F.diff(x,2)).subs({t:1,x:1})/F.diff(x).subs({t:1,x:1}))
print('light second derivative at 1',dd,'det-normalized second derivative at 1',D.diff(t,2).subs(t,1)/D.subs(t,1))
for T in [s.Rational(1,10),s.Rational(1,2),s.Rational(9,10),s.Rational(11,10),s.Rational(119,100)]:
    eigenvalues=mp.eigsy(mp.matrix(M.subs(t,T).tolist()),eigvals_only=True)
    print('singular numerical',T,*[mp.nstr(x,10) for x in sorted(abs(x) for x in eigenvalues)])
# Test a tempting five-state shortcut which subtracts the slope using a reverse link.
Cr=C.copy();Cr[1,1]=-s.Rational(15050,99)*t
d=Cr.det()
assert d.subs(t,1)==d.diff(t).subs(t,1)
g=(x*s.eye(5)-Cr.subs(t,1)).det()
assert g.subs(x,0)*g.subs(x,s.Rational(1,2))<0
print('five-state shortcut signed root inside (0,1/2), fails gap')
def kernel(T):
    U=T.subs(t,0); V=T.diff(t)
    R=(p*s.eye(T.rows)+U**2).inv();E=U*V+V*U
    n=s.trace(V**2);h=s.trace(U**2*V**2+E**2/2)
    L=s.trace(R*V**2-(R*E)**2/2).factor()
    print('dim N P L',T.rows,n,h,L)
    return n,h,L
kernel(C);kernel(S);N,P,L=kernel(M)
assert (N,P)==(454,69350)
for f in [p*L,N-p*L,P-p*(N-p*L)]:
    num,den=s.cancel(f).as_numer_denom()
    for part in [num,den]:
        assert min(s.Poly(part,p).all_coeffs())>=0
    print('positive by coefficients',num,den)
# Cold threshold projection, difference from the parent one-doublet spectrum.
m=mp.mpf(1100); f2=mp.mpf('.938272')*mp.mpf('2.435e18')
H2=mp.mpf('1555850')**4/(3*mp.mpf('2.435e18')**2)
pi=mp.pi; loop=16*pi**2
for Q in [mp.mpf('6.55e15')]:
    ell=sum(mp.log(Q/(m*z)) for z in sv[1:])
    print('extra one-loop delta inverse couplings',*[mp.nstr(-ell*b/(2*pi),10) for b in (mp.mpf(2)/5,mp.mpf(2)/3,0)])
# Divided difference of g'(q) at diagonal A^2. E_00=0.
E=A*B+B*A
diag=[int(q) for q in (A**2).diagonal()]
def coeff(logmu2):
    def gp(q):return 2*q*(mp.log(q)-logmu2-1) if q else 0
    val=mp.mpf(0)
    for i,q in enumerate(diag):
        val+=gp(q)*int((B**2)[i,i])
        assert E[i,i]==0
        for j in range(i):
            w=diag[j]
            d=2*(mp.log(q)-logmu2) if w==q else (gp(q)-gp(w))/(q-w)
            val+=int(E[i,j])**2*d
    return -4*m**4*val/(loop*f2*H2)
slope=8*m**4*int(P)/(loop*f2*H2)
assert mp.almosteq(coeff(1)-coeff(0),slope)
print('C/H² at mu=10m',mp.nstr(coeff(2*mp.log(10)),14),'slope',mp.nstr(slope,14),'zero mu [GeV]',mp.nstr(m*mp.exp(-coeff(0)/(2*slope)),14))
def potential(T):
    eig=mp.eigsy(mp.matrix(A.tolist())+T*mp.matrix(B.tolist()),eigvals_only=True)
    return sum(z**4*(mp.log(z*z/100)-mp.mpf('1.5')) for z in eig if z)
T=mp.mpf('1e-9')
cnum=-4*m**4*(potential(T)-potential(0))/(T*T*loop*f2*H2)
print('independent numerical CW',mp.nstr(cnum,14))
assert abs(cnum/coeff(2*mp.log(10))-1)<mp.mpf('1e-14')
# Narrow spectator variation, conservative geometric-mean bracket, analytic second derivative.
K=192*m**2/f2*(mp.mpf('.36')**4/6)/loop**3
eta=mp.mpf('.01')
for mass in [mp.mpf('1e7'),mp.mpf('37123000')]:
    eps=mp.sqrt(int(N*P))*pi**3*m/(16*mass*mp.sqrt(1-eta))
    fac=K*mass**2*eta**2/(4*H2)
    print('mass error bound and residual bracket in H²',mass,mp.nstr(eps,10),mp.nstr(fac*(int(N)-eps)/(1+eta),12),mp.nstr(fac*int(N)/(1-eta),12))
