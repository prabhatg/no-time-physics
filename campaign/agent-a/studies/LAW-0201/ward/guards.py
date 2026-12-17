from z3 import *
a,b,c,d,f,g,h,k,m,n,p,q,r,s,t,x,y,z=Reals("a b c d f g h k m n p q r s t x y z")
def ask(label,*args,result=unsat):
    S=SolverFor('QF_NRA')
    S.set(timeout=20000)
    S.add(*args)
    v=S.check()
    print(label,v)
    assert v==result

ask('triplet', 4*b==x+y,x==z,y==z, z!=2*b)
ask('split R symmetry', 4*b==x+y,x>0,x==y,z>0,z!=2*b,result=sat)
ask('moment square', (x-y)**2+4*x*y!=(x+y)**2)
ask('mixed auxiliaries', a>0,a*d>b*b,
    a*z==(a*y-b*x)**2+(a*d-b*b)*x*x,z<0)
ask('positive moment coupling', a>0,b>0,1+2*a*b<=0)
ask('attractive auxiliary rival', a>0,b>0,z>0,z<b,1-a*b==0,1-a*z>0,result=sat)
ask('first dressed photon below cut',a>=0,b>0,p<0,p*(a+2*b)==0)
ask('second ordered pole',a>0,c>0,s>0,a*x==a*s+c,x<=s)
ask('positive pole',a>0,c>0,s>0,(a*s+c)*x==s,a*(a*s+c)*y==c,Or(x<=0,y<=0))
ask('contact limit',c>0,z>0,s>0,x*c*z==z+s,c*z*y==s,x<=y)

# Energy Taylor series and instantaneous controls. Squared gamma h.
ask('second derivative',h==1+k,h*(t+p)-k*p!=h*t+p)
ask('vector scalar exchange', h>=1,h*f==h-(h-1)+1, h*f!=2)
ask('like charge control', h>=1,h*f==h-(h-1)-1, f!=0)
ask('measure and velocity',g>0,h==g*g,h*f==2,f*g*g!=2)
ask('Lorentz denominator',g>0,k>=0,g*g==1+k,b*b==k,g*x==b*t,
    g*g*(t*t-x*x)!=t*t)
ask('instantaneous ratio',h>=RealVal('1.25'), (2*h+1)*r==3*h*h, r*56<75)
ask('probe through same cone',f>0,g>0,x>=0,y>=0,f*(x*x-p)==0,g*(y*y-p)==0,x!=y)
ask('unmatched probe control',f>0,g>0,x>0,y>0,p>0,
    f*(x*x-p)==0,g*(y*y-2*p)==0,x!=y,result=sat)
# Flavor crossing of the contact after expanding the moment square.
check_pair=(x-y)**2+4*x*y
ask('single hyper quartic',x>0,y>0,check_pair-x*x-y*y<=0)
ask('off diagonal quartic',x>0,y>0,(x-y)**2-x*x-y*y>=0)
ask('phase anti-loop',x*x+y*y==1, (1+x)**2>4)
