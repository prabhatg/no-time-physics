from z3 import *
def check(label,*conditions,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*conditions)
    assert s.check()==want
    print(label,want)
x,y,z,u,w,a,b,c,d,e,l,n,p,q,r,s,t,v,i=Reals('x y z u w a b c d e l n p q r s t v i')
check('one-link determinant curvature',b>=0,x>=0,y>=-2*b,l==-x-y,l>2*b)
check('two-dimensional contact',a*a+b*b==1,c*a+d*b==0,c*c+d*d==1,Or(a*a+c*c!=1,b*b+d*d!=1))
check('Fisher ratio',i>=0,4*r*r<=i*(1-r*r),r*r*(i+4)>i)
check('Fisher price',r>=0,v>=0,v*v*(i+4)==i,i>=0,4*r*r<=i*(1-r*r),2*c*c<=1+r,2*c*c>1+v)
check('single survivor price',v>=0,2*c*c==1+v,c>=0,c<1/2)
check('bound decreases',i>=0,l>=i,r>=0,v>=0,v*v*(i+4)==i,r*r*(l+4)==l,r<v)
check('crude loss',i>=0,v>=0,v*v*(i+4)==i,2*c*c==1+v,c>=0,4*t==1+3*c,
      Or(t>=1,t<=0,8*(i+4)*(1-t)<3))
check('energy budget',i>=0,4*e>=1-t,8*(i+4)*(1-t)>=3,32*(i+4)*e<3)
check('running condition',a>0,q>0,b>0,n>=0,i*q==9+q*n/16,32*(i+4)*a*b>=3,32*a*b*(9+(4+n/16)*q)<3*q)
check('variance screening',w>=0,u>=0,r==w-u,r>w)
check('Poisson injection',l>0,w>=0,n>=0,n<=l*w,w*(1+n)>=l,w*(1+l*w)<l)
check('perimeter version',l>0,w>=0,w<=1,w*(1+l*w)>=l,w*(1+l)<l)
check('strict Jensen slack',q>0,u>0,l>0,w>=0,w<1,w*(1+l*w)>=l,w<l,want=sat)
check('signed weight escape',x>0,y<0,z==x+y,z<0,want=sat)
check('no mass independent of energy offset',x>0,c>0,x>c,y==x-c,z>0,z<x,y<z,want=sat)
check('momentum shell',p>=1,p<=2,e>=0,e<=3,e*e+p*p>16)
check('no early subthreshold root with positive measure',x>=0,y>0,x<y,w>0,u>0,u<=w,u*x>=w*y)
check('copy count threshold at fixed charge',n>=0,i>=0,8*q>=1,a>0,e>0,i*q==9+q*n/16,32*(i+4)*a*e>=3,
      2*(n+1216)*a*e<3)
