"""Agent B independent check of LAW-0143 (PR #318). Own derivation from the stated definitions:
 N(t) = C_IJK t^I t^J t^K / 6 (bicubic: C112=C122=3), c = (36,36), normalized h with N(h)=1,
 G = N_I N_J - N_IJ at h, tangent e with N_I e^I = 0 and e.G.e = 1, rho = c.e / c.h, b = rho^2, F = 3b.
 Masses m_i = e^{-sigma/2} h_i, m_KK ~ e^{-3 sigma/2}, m* = [m1 m2 (m1+m2)]^{1/3}; dchi/dphi = sqrt3 rho; sigma = phi/sqrt3.
 Checks: (1) F, S at 2:1 and the closed forms; (2) S^2 = 3F(2-F) is an elimination identity of a one-parameter family;
 (3) the curve changes with the intersection form and with c; (4) the 'rival' = c' with c'.h = c.h, c'.e = -c.e;
 (5) 4D: cubic trace zero leaves +-tau sqrt(1+3b) and 0.
"""
import sympy as sp
x,y,r=sp.symbols('x y r',positive=True)
def model(C,c,ratio):
    t=sp.Matrix([ratio,1]);X=sp.symbols('X0:2');v=sp.Matrix(X)
    N=sum(C.get(tuple(sorted((i,j,k))),0)*X[i]*X[j]*X[k] for i in range(2) for j in range(2) for k in range(2))/6
    h=t/sp.cbrt(N.subs(dict(zip(X,t))))
    sub=dict(zip(X,h))
    NI=sp.Matrix([sp.diff(N,a) for a in X]).subs(sub);NIJ=sp.hessian(N,X).subs(sub)
    G=sp.simplify(NI*NI.T-NIJ)
    e=sp.Matrix([NI[1],-NI[0]]);e=e/sp.sqrt((e.T*G*e)[0])
    cv=sp.Matrix(c);rho=(cv.T*e)[0]/(cv.T*h)[0]
    b=sp.simplify(rho**2);F=sp.simplify(3*b)
    # S: d ln(h1/h2) per dphi, divided by d ln(mKK/m*) per dphi = -1/sqrt3 (m* ~ e^{-sigma/2} N(h)^{1/3})
    dlnratio=(e[0]/h[0]-e[1]/h[1])*sp.sqrt(3)*rho
    S=sp.simplify(dlnratio/(-1/sp.sqrt(3)))
    return sp.nsimplify(sp.simplify(F)),sp.simplify(S),G,e,h,cv,rho
Cb={(0,0,1):3,(0,1,1):3}
F,S,G,e,h,cv,rho=model(Cb,[36,36],2)
print('1) bicubic 2:1  F =',F,' S =',sp.nsimplify(S),'  4 branches with zero: roots of z^3-(1+3b)z (q=0 in 4D) and generic q != 0 in 5D')
Fr,Sr,*_=model(Cb,[36,36],r)
print('   closed forms vs README: F-(r-1)^2/(2D) =',sp.simplify(Fr-(r-1)**2/(2*(r**2+r+1))),
      ' S+3(r^2-1)/(2D) =',sp.simplify(Sr+3*(r**2-1)/(2*(r**2+r+1))))
print('2) S^2-3F(2-F) identically:',sp.simplify(Sr**2-3*Fr*(2-Fr)),' -> both are functions of the one shape ratio r = m1/m2')
print('   so the content is F(r) and S(r) at an independently measured mass ratio, e.g. r=3:',sp.nsimplify(Fr.subs(r,3)),sp.nsimplify(sp.simplify(Sr.subs(r,3))))
for lab,C,c in [('bicubic, c=(36,36), C112=C122=3',Cb,[36,36]),('same C, c=(36,24)',Cb,[36,24]),('C111=1,C112=3,C122=3, c=(36,36)',{(0,0,0):1,(0,0,1):3,(0,1,1):3},[36,36])]:
    Fq,Sq,*_=model(C,c,r)
    print('3)',lab,': S^2-3F(2-F) =',sp.factor(sp.simplify(Sq**2-3*Fq*(2-Fq))),' F(2) =',sp.nsimplify(sp.simplify(Fq.subs(r,2))))
# 4) rival: c' with c'.h = c.h, c'.e = -c.e at 2:1  (c' = c - 2 (c.e) G e since e.G.e=1 and h.G.e = 0)
ce=(cv.T*e)[0];cp=sp.simplify(cv-2*ce*G*e)
print('4) rival c\' at 2:1 =',[sp.nsimplify(v) for v in cp],'~',[float(v) for v in cp],' c\'.h-c.h =',sp.simplify((cp.T*h)[0]-(cv.T*h)[0]))
Fx,Sx,*_=model(Cb,list(cp),2)
print('   rival F =',sp.nsimplify(sp.simplify(Fx)),' rival S =',sp.nsimplify(sp.simplify(Sx)),' (c\' is a fixed vector chosen at 2:1)')
a_,b2=sp.symbols('a b',integer=True)
for nm,cc in [('c',cv),('rival c\'',cp)]:
    chi=lambda A,B: sp.Rational(3,2)*A*B*(A+B)+(cc[0]*A+cc[1]*B)/12
    print('   Riemann-Roch integrality chi(O(aH1+bH2)) for a,b in -3..3,',nm,':',all(sp.Integer(chi(A,B)).is_integer if chi(A,B).is_integer else False for A in range(-3,4) for B in range(-3,4)))
Fx_r,_,*_=model(Cb,list(cp),r)
print('   rival F(r) - F(r) at r=1,3:',[sp.nsimplify(sp.simplify((Fx_r-Fr).subs(r,v))) for v in (1,3)],' -> the rival matches F only at the chosen 2:1 point')
for rr in [sp.Rational(1,3),1,3]:
    print('   rival c\'.J at ratio',rr,':',sp.nsimplify(sp.simplify((cp.T*sp.Matrix([rr,1]))[0])))
# 5) 4D spectrum
z,b_,tau=sp.symbols('z b tau')
print('5) 4D (q=0) roots:',sp.solve(z**3-(1+3*b_)*tau**2*z,z))
