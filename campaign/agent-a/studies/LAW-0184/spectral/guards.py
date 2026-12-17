from z3 import *
def check(name,*c,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*c)
    ans=s.check()
    print(name,ans)
    assert ans==want
x,u,v,m,a,b,z=Reals('x u v m a b z')
check('diagonal free root lower bound',x>0,x<1,x*x+1==4*x,x<=RealVal('.26794'))
# K1=x+(x^(T−1)−x^(T+1))/(1+x^T)>=x. u represents x^(T-1).
check('thermal lower bound',x>0,x<1,u>0,v*(1+u*x)==x+u,v<x)
check('diagonal T24 free shape impossible at 3 projected errors',
      v>=RealVal('.26794'),m>0,m<=RealVal('.20026'),m*(1-RealVal('2.5')*v)>=RealVal('.06628'))
check('relax diagonal tolerances',v==RealVal('.26795'),m>0,m<=RealVal('.2011'),
      m*(1-RealVal('2.5')*v)>=RealVal('.06495'),want=sat)
for name,l,h in [('24',211250,255881),('36',184374,260768)]:
    check(name+' radius',a>=l,b<=h,b-a>=2*44800)
check('legacy A overlaps instant band',x>=211250,x<=255881,x==213080,want=sat)
check('free clears instant band',x>=211250,x<=255881,x>=269010)
check('PSD atom',z>=0,z*(a*a*x*x+2*a*b*x*v+b*b*v*v)<0)
