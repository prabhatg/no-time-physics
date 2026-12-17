from z3 import *
def reject(name,*bad):
    q=SolverFor('QF_NRA')
    q.add(*bad)
    answer=q.check()
    print(name,answer)
    assert answer==unsat
x,y,h,u,v,d,l,c,r,w,p,k,b,n,t=Reals('x y h u v d l c r w p k b n t')
reject('half-angle',(y-x*h)**2==(1-x**2)*(1-h**2),x*x+y*y+h*h-1!=2*h*x*y)
reject('partial fractions',(k+v)*(d+1)!=(k+d)*(v+1)+(k-1)*(d-v))
reject('Cauchy remainder',p<=2*c*w,w>0,c>=0,c<=1,3*((1+2*c)*w-p)<(1+2*c)*w)
# scalar compression, r includes sum over quadrature or a single atom
reject('subthreshold decrease',u>=1,v>u,d>v,l>=0,c>=0,l+c>0,r>=0,
    (v-u)*(l*(u+1)*(v+1)*(d-u)*(d-v)+c*(d-u)*(d-v)+r*(u+1)*(v+1))<=0)
reject('non-real zero',l>=0,c>=0,c+l>0,x>0,y>0,r>=0,l*x*y+c*y+r*x==0)
reject('coupling cap',n>0,b>=0,n*(k+b)==t,n*k>t)
reject('sigma support conflicts with saddle matching even at weakest target',n>=7897,k>=.019,b>=0,n*(k+b)<=32/(4*3.14))
reject('tilt control',b>=.12,k<=.038,k>0,(1.1*b+k)<=1.03**2*(b+k))
reject('disk at m=.1 needs <1.64% of leading stiffness',n>=7897,b>=0,k>=.01976,n*.0164*(k+b)<=32/(4*3.14))
reject('disk at m=.0125 needs <3e-7 of leading stiffness',n>=233500000,b>=0,k>=.03728,n*.0000003*(k+b)<=32/(4*3.14))
