# Independent one-loop proper-time coefficients through F^8 (Agent B recheck of LAW-0135 matching.md)
import sympy as sp
x,y,s,E,B,S,P=sp.symbols('x y s E B S P')
K=(x/sp.sinh(x))*(y/sp.sin(y))
W={'scalar':sp.Integer(1),'dirac':-2*sp.cosh(x)*sp.cos(y),
   'vector':2*sp.cosh(2*x)+2*sp.cos(2*y)-1}
W['hyper']=2*W['scalar']+W['dirac']
W['vecmult']=W['vector']+5*W['scalar']+4*W['dirac']
print('vecmult == 4(cosh x - cos y)^2 :',sp.simplify(sp.expand((W['vecmult']-4*(sp.cosh(x)-sp.cos(y))**2).rewrite(sp.exp)))==0)
t=sp.symbols('t')
def coeffs(w):
    f=sp.series((w*K).subs({x:t*B,y:t*E}),t,0,9).removeO()
    out={}
    for j,mons in [(2,[S**2,P**2]),(3,[S**3,S*P**2]),(4,[S**4,S**2*P**2,P**4])]:
        poly=sp.expand(f.coeff(t,2*j))
        cs=sp.symbols('c0:%d'%len(mons))
        ans=sum(c*m for c,m in zip(cs,mons)).subs({S:(E**2-B**2)/2,P:E*B})
        eqs=sp.Poly(sp.expand(ans-poly),E,B).coeffs()
        sol=sp.solve(eqs,cs,dict=True)
        assert sol, (j,'inconsistent')
        g=sp.gamma(2*j-2)
        out[j]=[sp.nsimplify(sol[0][c]*g) for c in cs]
    return out
for k,w in W.items():
    print(k,coeffs(w))
