from z3 import Reals, Or, Solver, unsat
z,m,E,L,t,p,X,b,a,h,f,u,v,q,d,r,k = Reals('z m E L t p X b a h f u v q d r k')
def prove(name,*bad):
    s=Solver()
    s.add(*bad)
    result=s.check()
    print(name,result)
    assert result==unsat
prove('H-squared bounds',z>=0,m>=0,m<=1,E>=0,E**2==1+m*((1+z)**3-1),Or(E<1,E**2>(1+z)**3))
prove('strict drift',z>0,m>0,E>=0,E**2==1+m*((1+z)**3-1),E<=1)
prove('constant Lambda product',E>0,L==1-m,E**2*h==L,E**2*h!=1-m)
prove('0403 compact derivative at transition x2',1+3*t==2,81*(3*t**2-12*t**3+15*t**4-6*t**5)!=4)
prove('pressure positivity',p>=0,p<=1,X>0,1-p+p*X<=0)
# X = exp(t)-1 >= t, t>0. Analytic convexity input.
prove('log slope bound',t>0,X>=t,4*X*h==t,Or(h<=0,4*h>1))
# Uniform mass and radius errors at fixed distance factors.
prove('distance cancellation in b',d>0,r>0,b*r**2==a,(d*r)**2*f==d**2*a,b!=f)
prove('universal opposite-charge shift',u==b+q,v==b-q,u==v,q!=0)
prove('binding deficit',a>0,b>0,h>0,f*b==a*(b+h),f<=a)
prove('shared floor',k>0,p>0,f>=0,k*v==p+k*f,v<=f)
prove('mass rescaling when R fixed',a>0,b>0,t>0,u==a/(a+b),v==b/(a+b),u*t+v*t!=t)
