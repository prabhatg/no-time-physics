import mpmath as mp
mp.mp.dps=30
print("1. Curvature weights C=-2Ns+Nw-4Nv and g*=12pi/(C M)")
M=mp.mpf('6.831301870908275')
for name,(s,w,v) in {'SM':(4,45,12),'SM+3':(4,48,12),'MSSM':(98,61,12)}.items():
    C12=-2*s+w-4*v; C6=w-4*v  # xi=1/2 and xi=1/6 (scalars drop out)
    print(f"  {name}: C(xi=1/2)={C12} g*={mp.nstr(12*mp.pi/(C12*M),6)} | C(xi=1/6)={C6}",
          ("g*=%s"%mp.nstr(12*mp.pi/(C6*M),6)) if C6 else "g* undefined (C=0)",
          "| extra Weyls to reach C=+1: xi=1/2 ->",max(0,1-C12)," xi=1/6 ->",max(0,1-C6))
print("2. Zeros of F/a = 1-J on the principal sheet")
c=mp.pi/24
def k(t): x=mp.sqrt(t); return t/2*mp.besselk(2,x)
def J(z): return mp.quad(lambda y: k(z*y)*2*c*y*mp.exp(-c*y*y),[0,2,6,15,mp.inf])
z0=mp.mpc('-25.38404131','3.795224817')
print("  |1-J(z0)| =",mp.nstr(abs(1-J(z0)),6),"; |1-J| at z0+0.05 =",mp.nstr(abs(1-J(z0+0.05)),6))
f=lambda z:1-J(z)
r=mp.findroot(f,z0)
print("  refined root:",mp.nstr(r,12))
# growth exponent at zero spatial momentum: z=-L^2 w^2 -> w = sqrt(-z)
w=mp.sqrt(-r); print("  frequency w =",mp.nstr(w,6),"(Im part is the growth/decay rate per L; A quotes .376)")
print("3. P2, P3 and I_S for the exploratory local-curvature scalar")
def kp(t): x=mp.sqrt(t); return -x*mp.besselk(1,x)/4
def Jp(z): return mp.quad(lambda y: kp(z*y)*2*c*y*y*mp.exp(-c*y*y),[0,2,6,15,mp.inf])
mp.mp.dps=15
def p(z): return -z*Jp(z)/(1-J(z))
pts=[0,mp.mpf('0.01'),0.1,1,10,100,1000,1e4]
P2=sum(mp.quad(lambda z:p(z)**2,[pts[i],pts[i+1]]) for i in range(len(pts)-1))
P3=sum(mp.quad(lambda z:p(z)**3,[pts[i],pts[i+1]]) for i in range(len(pts)-1))
# tails beyond 1e4: p ~ 8pi/(z (F/a)) style decay; estimate with p(1e4)*1e4/z
pe=p(mp.mpf(1e4))*1e4
P2+=pe**2/1e4; P3+=pe**3/(2*1e8)
IS=-mp.mpf(3)/4*P2-P3/6
print("  P2 =",mp.nstr(P2,7),"(A 1.862463)  P3 =",mp.nstr(P3,7),"(A .949620)  I_S =",mp.nstr(IS,7),"(A -1.555117)")
print("  MSSM: 98 I_S + 13 M =",mp.nstr(98*IS+13*M,6),"(A's certified bound < -11.17)")
print("4. Short-range potential ratio for the path control")
a=4/mp.sqrt(6); b=mp.sqrt(3)*a
rho=lambda t: -(t-b)**1.5/(mp.pi*a*t*mp.sqrt(3*b-t))
print("  int rho =",mp.nstr(mp.quad(rho,[b,3*b]),8))
for x in (0.1,1,2): print("  ratio at x=%s:"%x,mp.nstr(1+mp.quad(lambda t:rho(t)*mp.exp(-x*mp.sqrt(t)),[b,3*b]),6))
print("5. Rapidity estimator spread, eta=-log(K/N), N=16384")
for eta in (3,6):
    q=mp.e**(-eta); print("  eta=%d delta-method sd ="%eta,mp.nstr(mp.sqrt((1-q)/(16384*q)),4))
print("6. Pion phases, independent GKPY 2011 (Garcia-Martin et al.) formulas at sqrt(s)=0.5 GeV")
mpi=mp.mpf('0.13957'); E=mp.mpf('0.5'); s=E*E; kk=mp.sqrt(s/4-mpi**2)
def wfun(s0): return (mp.sqrt(s)-mp.sqrt(s0-s))/(mp.sqrt(s)+mp.sqrt(s0-s))
mr=mp.mpf('0.7736'); B0=mp.mpf('1.055'); B1=mp.mpf('0.15')
cot1=E/(2*kk**3)*(mr**2-s)*(2*mpi**3/(mr**2*E)+B0+B1*wfun(mp.mpf('1.05')**2))
mf=mp.mpf('1.2754'); D0=mp.mpf('12.47'); D1=mp.mpf('10.12')
cot2=E/(2*kk**5)*(mf**2-s)*mpi**2*(D0+D1*wfun(mp.mpf('1.05')**2))
d1=mp.degrees(mp.acot(cot1)); d2=mp.degrees(mp.acot(cot2))
print("  delta_1^1 =",mp.nstr(d1,5),"deg  delta_2^0 =",mp.nstr(d2,4),"deg  sin^2(diff) =",mp.nstr(mp.sin(mp.radians(d1-d2))**2,5),"(A central 0.0091-0.0097)")
print("7. Inverse residual: D=Box-R/2, P=(Box-R/6)^-1 at constant R => D P - I = -(R/3) P")
import sympy as sp
Bx,R=sp.symbols('Box R'); print("  ",sp.simplify((Bx-R/2)/(Bx-R/6)-1 - (-(R/3)/(Bx-R/6))))
