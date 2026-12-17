from z3 import *
from math import log1p
X,Y,H,F,r,V,a,b,c,d,u,v,q,D=Reals('X Y H F r V a b c d u v q D')
def check(name,cs,result=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*cs)
    ans=s.check()
    print(name,ans)
    assert ans==result
cone=[H>1,X>0,Y>0,r>=0,H==X+r+Y,H*(a-Y)==X+Y-Y*Y/4,b==4*X+3*Y+F-a]
check('cone velocity',cone+[4*a<=3*Y])
check('cone X growth',cone+[F>=0,b<=3*X+Y])
check('negative trace permits escape',cone+[r==49,F==-2*r,Y==.001,X==.02,b<0],sat)
check('free rest with constant trace',[V==0,Y==F,F>0,(1+Y)*H==r+Y*Y/4,r==100,F==.001],sat)
check('zero trace equilibrium',[V==0,Y==F,F==0,(1+Y)*H==r+Y*Y/4,r==100,H!=100])
check('inward at q=1',[H>1,r>=0,4*H-4*r-9*H**2>=0])
check('negative trace budget',[q<=1,u<=1,Y>0,D>=0,
    (5-q/2-u)*D+(4-q/2-u)*Y+F<=7*D/2+F])
check('first-entry condition',[X==0,r>0,Y>0,H==r+Y,H>1,F>=0,
    H*(a-Y)==Y-Y*Y/4,3*Y+F<=a])
for name,h,v,y,r in [('light',25.68,.0544,.0024,660),('heavy',6.97,.00609,.00077,49)]:
    Dmin=h*v-y
    lo=log1p(5*Dmin/(4*r))/2.5
    print(name,'Dmin stiff width lower',format(Dmin,'.9g'),format(lo,'.9g'))
check('endpoint thermal ambiguity',[a>0,b>0,a+b==.04,a!=b],sat)
check('fixed trace removes transfer',[a>=0,b>=0,a+b==0,Or(a!=0,b!=0)])
