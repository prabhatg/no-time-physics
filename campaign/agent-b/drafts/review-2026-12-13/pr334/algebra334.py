# Agent B independent algebra check of PR #334 boundary claims.
# Inputs: A's printed flat seventh rows (project7.log) -- SHARED rows; the algebra on them is mine.
import sympy as s, re
x6,x8,x11,x12,x14,x16,x18,x24,z,w,t=s.symbols('x6 x8 x11 x12 x14 x16 x18 x24 z w t')
u6,u8,W,r,k,x,v,y=x6,x8,x11,x12,x14,x16,x18,x24
L=open('project7.log').read()
line=[l for l in L.splitlines() if l.startswith('flat seventh')][0]
rows=dict(s.sympify(line[len('flat seventh '):]))
M=[rows.get(i,0) for i in range(9)]
p0=s.Rational(23,18)*W*r*v/y**3-s.Rational(1,4)*(r/x-u8/y)**2+k**2/(2*y**2)
cubic=z**3+p0*z+s.Rational(27,2)
def mod(e):
    n,d=s.fraction(s.together(s.expand(e)))
    return s.cancel(s.rem(s.Poly(n,z),s.Poly(s.expand(cubic*y**3*x**2),z)).as_expr()/d)
# 1. the boxed identity, using the rows as printed (z-dependence must cancel)
mass=s.factor(mod(v*M[7]-W*M[3]))
print('vM_v - W M_W =',mass, ' expected', -s.Rational(8,27)*r*x**4*v**3)
assert s.simplify(mass+s.Rational(8,27)*r*x**4*v**3)==0
# 2. potential: P = x^2 y^6 F(z)/3 ; check every printed row equals dP/dcoord at fixed z, mod cubic
R_,I_,K0,D0=r/x,u8/y,k/y,u6/y
A_,V_=W*x*v/y**3,x*v/y**2
C=p0**2-16*A_-8*R_*V_**3/27+21*R_-6*K0-27*I_-54*D0**2/5
P=x**2*y**6*(z**4+2*p0*z**2+54*z+C)/3
coords=[None,u6,u8,W,r,k,x,v,y]
for i in range(1,9):
    dif=mod(M[i]-P.diff(coords[i]))
    assert s.simplify(dif)==0,(i,dif)
print('all eight nonzero printed rows = dP/dcoord at fixed z (mod cubic); row u0 absent=0, dP/du0=',P.diff(s.Symbol('u0')))
# 3. the identity follows from P alone: (v d_v - W d_W) kills A=Wxv/y^3 and p0, scales V^3 by 3
print('(v dv - W dW)P =',s.factor(v*P.diff(v)-W*P.diff(W)))
# 4. rank-drop branches
print('M_W at r=0:',s.factor(mod(M[3].subs(r,0))))
print('x M_r + y M_u8 at v=0:',s.factor(mod((x*M[4]+y*M[2]).subs(v,0))))
print('M_u6:',s.factor(M[1]))
# 5. discriminant of the monic quartic F and its parameterization of the double locus
pp,cc=s.symbols('p c')
F=z**4+2*pp*z**2+54*z+cc
disc=s.expand(s.discriminant(F,z))
claim=256*cc*(cc-pp**2)**2+839808*cc*pp-93312*pp**3-229582512
print('disc matches A:',s.expand(disc-claim)==0)
sub={pp:-w**2-s.Rational(27,2)/w, cc:w**4-27*w}
print('param on double locus:',s.simplify(disc.subs(sub))==0, ' F(w)=',s.simplify(F.subs(sub).subs(z,w)),' F_z(w)=',s.simplify(F.diff(z).subs(sub).subs(z,w)))
# 6. A's scalar control at a double root w=1 : x=y=r=u8=1, u6=k=u0=0
ctl={x:1,y:1,r:1,u8:1,u6:0,k:0}
Wv=s.Symbol('Wv'); v3=s.Symbol('v3')
# p0 on control = 23 Wv/18 ; C = p0^2 -16Wv - 8 v^3/27 + 21 - 27
p0c=s.Rational(23,18)*Wv; Cc=p0c**2-16*Wv-s.Rational(8,27)*v3+21-27
sol=s.solve([p0c+s.Rational(29,2), Cc+26],[Wv,v3],dict=True)[0]
print('control solve:',sol)
assert sol[Wv]==s.Rational(-261,23) and sol[v3]==s.Rational(1022949,736)
print('control: v*M_v - W*M_W = -(8/27) r x^4 v^3 =',-s.Rational(8,27)*sol[v3],' (A: -37887/92 =',s.Rational(-37887,92),')')
