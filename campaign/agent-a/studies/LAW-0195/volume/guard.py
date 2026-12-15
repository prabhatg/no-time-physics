from z3 import *
f,g,u,v,x,y,t,b,z,q,h,r,m,p,a,w,c,d,e=Reals('f g u v x y t b z q h r m p a w c d e')
def no(label,*qs):
 s=SolverFor('QF_NRA');s.set(timeout=8000)
 s.add(*qs)
 assert s.check()==unsat,(label,s.check())
 print(label,'unsat')
# Relative mode q ≠0. Difference of squared sums S²−4(1+p²)
# equals 2(q²+ab−1−p²). Strict convexity by squared comparison.
no('strict relative gap',q!=0,a>0,b>0,
    a*a==1+(p+q)**2,b*b==1+(p-q)**2,(a+b)**2<=4*(1+p*p))
no('tail',q>=2,3*q**4>2*(q*q-1)*(4*q*q-8))
small=[0<t,t<=Q(1,100),g>0,g<=t,h>=1,0<=r,g*r<=t,u==1-g*r]
no('pole',*small,h*x*u==g,Or(x<=0,x>2*t))
no('square root factor',*small,x>0,x<=2*t,b>=0,b*b==4*h*h-x,2*h+b<4*h*(1-t))
no('zero leg ratio',g>0,u>0,v>0,x*u==g,h*y*v==g,h*y*v!=x*u)
no('rationalized shifts',x==f*f-c*c,y==f*f-d*d,
    (f-d)*(f+d)*x!=(f-c)*(f+c)*y)
no('meter algebra',h>0,u>0,v>0,h*y*v==x*u,y>0,h*h*y*(2+b)*z==x*(2*h+d),
    h*u*(2+b)*z!=v*(2*h+d))
no('epsilon rate',*small,z>0,(1-t)**2<=z,z*(1-t)**2<=1,Or(z<1-3*t,z>1+3*t))
no('epsilon dispatch',e>0,t>0,t<=e/4,1-3*t<=z,z<=1+3*t,Or(z<=1-e,z>=1+e))
no('meter ratio',e>0,z>0,m>0,m*m==z,1-e<z,z<1+e,Or(m<=1-e,m>=1+e))
# A transverse or nonzero-transfer dressing may change all unequal momenta.
no('vertex ambiguity',a>0,b>0,a!=b,u>0,v==u*(1+(a-b)**2),u==v)
no('winding lower tail',q>=4, (1+3/q**2)*(1+1/q**2)*(1-6/q**2)>1)
no('winding upper tail',q>=4,(1-Q(121,100)/q**2)*(1-Q(9,4)/q**2)*(1+6/q**2)<1)
no('ab arithmetic mean',a>0,b>0,2*a*b>a*a+b*b)
no('S upper',q>=4,p*p<=Q(121,100),1/(2*(q+p))+1/(2*(q-p))>2/q)
no('checker tail',q>=3,2*q**4> (q*q-1)*(4*q*q-8))
no('one-dimensional ruler degeneracy',h>0,z>0,g>0,(g*z)/(z*h)!=g/h)
# Invariant polynomial factorization. x=a²+b², v=a²−b²=4 p q.
no('pole factorization',x==2*(1+p*p+q*q),v==4*p*q,e==m+4*p*p,
   e*e-2*e*x+v*v!=-4*m*q*q-(4-m)*e)
no('partial fraction',v==a*a-b*b,
   b*(e+v)+a*(e-v)!=(a+b)*(e-(a-b)**2))
no('on-shell residue',e==(a+b)**2,v==a*a-b*b,
   b*(e+v)+a*(e-v)!=4*a*b*(a+b))
no('Feynman Jacobian',h*h==1+r*r,t*t==h*h+p*p,
   (t*h+p*r)*(t*h-p*r)!=h**4+p*p)
no('tanh measure',h*h==1+r*r,4*h*h-m!=4*h*h-m*(h*h-r*r))
