from z3 import Reals, Solver, sat, unsat
def check(title,*args,expected=unsat):
    s=Solver();s.set(timeout=5000);s.add(*args);r=s.check();print(title,r);assert r==expected
L,d,h,F,p,a=Reals('L d h F p a')
check('strict constant',d==-3*h,3*F==d+L,F==-h,L!=0)
check('trace free compensator',d==-3*h,3*F==d+L,L==-3*p,F!=-h-p)
check('rising rate',d==-3*h,3*F==d+L,L==-3*p,h>0,L>0,F>0,expected=sat)
check('falling rate',d==-3*h,3*F==d+L,L==-3*p,h>0,L<0,F>=0)
check('positive cold exhaustion',h>0,L>h,d==-L,h+d>=0)
x,u,e,m,b=Reals('x u e m b')
check('gap',0<=x,x<=1,u>=4*m,m>=0,e>=1,b>=1.5,m<1.5,(1-x)*b+x*e*u/4<m)
check('elasticity below one',0<x,x<1,u>=6,e>0,e<1,b==1.5,(1-x)*b+x*e*u/4<1,expected=sat)
v,w,c=Reals('v w c')
check('overlap PSD',0<v,v<=w,c>=0,c<=v,c*c>v*w)
check('negative signed vacuum allowed',v>0,L<0,F>0,F==v+L,expected=sat)
check('volume uncertainty need not saturate',v>0,w>0,v*w>1,expected=sat)
check('common start opposite finite acceleration',v>0,w>0,c>0,v<1,w>1,v*c<c,w*c>c,expected=sat)
