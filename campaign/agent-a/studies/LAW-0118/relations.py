from algebra import *
check('25 weighted inverse',[v==u+2*a,w==v+2*e,x*m==u*v,y*m==v*w,
     (e*x+a*y)*m!=(a+e)*v*v],unsat)
check('26 squared ratio',[v>0,m>0,y*m==v*w,m*r==w*w,t*m==v*v,y*y!=t*r],unsat)
check('27 elimination',[x>0,y>0,a>0,e>0,r*(e*a/x+a*e/y)==(a+e)*(e/y)**2,
     r*a*y*(x+y)!=e*(a+e)*x],unsat)
check('28 lost impulse',[v>0,l>0,u==v*r,u-2*l==v*j,j>=r],unsat)
check('29 same clock certificate',[x>0,y>0,a>0,e>0,e*x>a*y,
     e*(a+e)*x<=a*e*(x+y)],unsat)
check('30 beat derivative',[g>=1,x>0,z>0,g*g*z*z==g*g+2*x+x*x,
     g*g*z*(1+z)<(2+x)*(1+x)],unsat)
check('31 energy ratio witness',[a==1,e==1,u==8,v==10,w==12,m==80,
     x*u*v==a*m,y*v*w==e*m,r*m==w*w,j*m==w*(w-2),
     r!=j],sat,(x,y,r,j))
check('32 J monotonicity',[y>0,k>0,e>0,x>0,r*y>e,
     (e+k)*r*y*(x+2*y)<=e*k*(x+y)],unsat)
check('33 signal null stress',[v>0,j>0,2*b<v,
    2*j*(v-2*b)*(1+j)!=(2*(v-2*b))*(j+j*j)],unsat)
from fractions import Fraction as R
# 31, replay both contacts and the missing ray. Here m is M squared.
U,V=R(8),R(10)
echoes=[]
for inc in [1,1]:
    U+=2*inc
    echoes.append((V-80/U)/2)
    V=80/U
assert echoes==[1,R(2,3)] and U/V==R(9,5) and (U-2)/V==R(3,2)
print('31 replay',*echoes,U/V,(U-2)/V)
