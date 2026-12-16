import sympy as S, z3 as z
from math import comb
from fractions import Fraction as Q
x,t,s,r,l,u,v=S.symbols('x t s r l u v', real=True)
I=lambda f:S.integrate(f,(x,0,1))
a=1-s*x**2
assert S.simplify(2*S.diff(1/a,x,2)*a**3-(4*s+12*s*s*x*x))==0
var=lambda f:S.expand(I(f**2)-I(f)**2)
assert var(u*x)+var(v*x**2)==u**2/12+4*v**2/45
assert I((1-t*x**2)**2)==1-2*t/3+t**2/5
# Two-interval derivative of the response for each polarization, including
# an arbitrary constant and a quadratic term.
for f in (s+u*x+v*x**2,s+u*x**3+v*x**4):
    J=lambda g:S.integrate(g,(x,l,r))
    assert S.expand(S.diff((r-l)*J(f**2)-J(f)**2,l,r)+(f.subs(x,r)-f.subs(x,l))**2)==0
print("source, neutral response, transverse moments and endpoint derivatives checked")
w=S.expand(I(6*x*(1-x)*(1-t*x*x)**4))
g=S.factor(S.Rational(1,10)-I(S.expand(2*x**3*(1-x)*(1-t*x*x)**4*w.subs(t,t*x*x)))/w**2)
print("W",w); print("deficit",g); print("series",g.series(t,0,4))
def bern(f):
    p=S.Poly(f.subs(t,t/4),t)
    n=p.degree()
    return [sum(p.nth(i)*comb(j,i)/comb(n,i) for i in range(j+1)) for j in range(n+1)]
p,q=S.fraction(S.cancel(g.diff(t)-S.Rational(4,525)))
if q.subs(t,0)<0:p,q=-p,-q
assert min(bern(p))>=0 and min(bern(q))>0
print("Bernstein derivative certificate on [0,1/4]",bern(p),bern(q))
# Different integration via a triangular power sum
for i in range(1,6):
    for j in (1,3):
        y=Q(j,4*4**i)
        h=[comb(4,k)*(-y)**k for k in range(5)]
        W=sum(6*b/((2*k+2)*(2*k+3)) for k,b in enumerate(h))
        c=sum(12*b*d/((2*m+2)*(2*m+3)*(2*k+2*m+4)*(2*k+2*m+5))
              for k,b in enumerate(h) for m,d in enumerate(h))/W**2
        assert S.Rational(1,10)-g.subs(t,y)==c
print("10 rational pair fractions checked")
F,H,G,D,K,B,C,V,U,T,Y,R,A,L=z.Reals('F H G D K B C V U T Y R A L')
def check(name,clauses,result=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*clauses)
    ans=solver.check()
    print(name,ans)
    if ans==z.sat:print(solver.model())
    assert ans==result
base=[F>=0,H>=0,G>F,K>0,B>0,C>=0,K*(F+H)==B*(F+C)]
check('one beam ambiguity',base+[F==1,H==0,K==1,B==Q(1,2)],z.sat)
check('two distinct settings fixed H',base+[K*(G+H)==B*(G+C),K!=B])
check('no switch',base[:2]+base[3:]+[G==F,F==1,H==0,K==1,B==Q(1,2)],z.sat)
check('clone pointwise',base+[K==2*B,C!=2*H+F])
check('second setting doubled charge blind to clone',[F==Q(1,2),G==Q(5,2),H==Q(1,2),K==1,B==Q(1,2),C==2*H+F,D==2*H+G,
 K*(F+H)==B*(F+C),K*(G+H)==B*(G+D),V==4*U,U>0],z.sat)
check('upper bound',[K>0,F>0,H>=0,D==K*(F+H),K*F>D])
check('known second stress channel',[F>=0,H>=0,F+H>0,K*(F+H)==B*(F+H),B!=K])
P=lambda t:t/3+4*t*t/15
check('two-width inversion',[K>0,T>0,K*V==P(T)-K*H/12,K*U==P(T/4)-K*H/48,5*K*(V-4*U)!=T*T])
check('quadratic hidden flux breaks two width',[K==1,T==Q(3,16),H==Q(1,8),D==Q(1,320),K*V==P(T)-K*H/12-D,K*U==P(T/4)-K*H/48-D/16,5*K*(V-4*U)!=T*T,V>0,U>0],z.sat)
check('port spoof',[U==Q(3,5),V==Q(61,100),R==Q(7,10),A>=0,A<=1,L>=0,L<=1,U*A==V*R,(1-U)*L==(1-V)*R],z.sat)
check('secret swap',[0<=U,U<=1,A>=0,L>=0,2*Y==U*A-(1-U)*L+U*L-(1-U)*A,2*Y!=(2*U-1)*(A+L)])
check('two no-click laws at same swap efficiency',[A+L>0,U*(A+L)==V*(A+L),U!=V])
check('ratio gate',[K>0,Y>0,U>0,100*(A+K*L)<=K*(Y-L),L>=0,A>=0,
 z.Abs(D-K*Y)<=A,z.Abs(U-Y)<=L,100*z.Abs(D-K*U)>K*U])
