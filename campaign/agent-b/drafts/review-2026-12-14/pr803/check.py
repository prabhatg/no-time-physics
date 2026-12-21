# Agent B independent checks of LAW-0380
import sympy as sp, mpmath as mp
mp.mp.dps=30
# 1 the anomaly-weighted index identity
q,u,d,l,e,h=sp.symbols('q u d l e h')
I={'Q':(sp.Rational(1,10),sp.Rational(3,2),1),'U':(sp.Rational(4,5),0,sp.Rational(1,2)),'D':(sp.Rational(1,5),0,sp.Rational(1,2)),
   'L':(sp.Rational(3,10),sp.Rational(1,2),0),'E':(sp.Rational(3,5),0,0),'H':(sp.Rational(3,10),sp.Rational(1,2),0)}
w={'Q':q,'U':u,'D':d,'L':l,'E':e,'H':h}
K=[sum(w[r]*I[r][i] for r in I) for i in range(3)]
a=2*q-u-d; b=q-2*u+d; c=q-l; dg=q-2*u+d-l+e
print("1 10(K3-K1) - (-a+8b+9c-6dg-3h) =",sp.expand(10*(K[2]-K[0])-(-a+8*b+9*c-6*dg-3*h)))
eq={q:1,u:1,d:1,l:1,e:1,h:0}
print("1 equal fermion weights, h=0: K1,K2,K3 =",[k.subs(eq) for k in K],"-> sin^2 theta_W = K1-normalized 3/8:",sp.Rational(3,8))
# 2 two-loop alpha_s to the Planck mass
def run(a0,mu0,mu1,nf):
    b0=11-sp.Rational(2,3)*nf; b1=102-sp.Rational(38,3)*nf
    f=lambda t,al: -(float(b0)/(2*mp.pi))*al**2-(float(b1)/(8*mp.pi**2))*al**3
    sol=mp.odefun(f,mp.log(mu0),a0); return sol(mp.log(mu1))
aZ=mp.mpf('0.1179'); MZ=mp.mpf('91.1876'); MP=mp.mpf('1.22089e19')
for mt in (mp.mpf('172.1'),mp.mpf('172.69')):
    at=run(aZ,MZ,mt,5); aP=run(at,mt,MP,6)
    print("2 two-loop alpha_s(M_P) with m_t=%.2f: %.6f (A: 0.01886356)"%(mt,aP))
# 3 one-loop sensitivity with thresholds: holding thresholds and m_p/Lambda^(3) fixed, d lnLambda3 / d ln alpha(M_P) = (2 pi/b0^(3)) / alpha(M_P)
aP=mp.mpf('0.01886356')
s3=(2*mp.pi/9)/aP
print("3 one-loop d ln Lambda3/d ln alpha_P = %.1f; for alpha_G (x2): %.1f (A two-loop 69.82; B's #802 used b0=7 throughout: 94)"%(s3,2*s3))
print("3 precision for a factor 2 in alpha_G: %.2f%%"%(100*mp.log(2)/mp.mpf('69.824')))
# 4 three-scale relation
A_,B_,s=sp.symbols('A B s'); P=lambda s: A_+B_*s**3
print("4 9P2-8P1-P4 =",sp.expand(9*P(2)-8*P(1)-P(4)))
