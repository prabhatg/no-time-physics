"""Algebra of the covariance, contact, stress and different calibrations."""
from z3 import *
def reject(name,*clauses):
    s=SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*clauses)
    assert s.check()==unsat,name
    print(name,'unsat')
a,b,c,d,g,k,u,v,w,x,y,z,t=Reals('a b c d g k u v w x y z t')
# rank-one Fourier transverse projection
rho=x*x+y*y+z*z
q=x*a+y*b+z*c
F=[rho*f-r*q for f,r in zip((a,b,c),(x,y,z))]
reject('pair-tensor-transverse',x*F[0]+y*F[1]+z*F[2]!=0)
reject('gradient-annihilation',a==g*x,b==g*y,c==g*z,Or(*[i!=0 for i in F]))
# H(r)-H(p) and both stress contacts. a,b are endpoint inverse values.
reject('stress-contact',(u+v)*(b-a)-(v-u)*(b+a)!=2*(u*b-v*a))
reject('stress-improvement',x*(rho-x*x)-y*x*y-z*x*z!=0)
reject('mixed-seagull', (x-y)*(u-v)!=x*u+y*v-x*v-y*u)
reject('gaussian-face',(1+2*a*a)*(1+2*b*b)*(1+2*c*c)*(1+2*d*d)/81 !=
       (2+(2*a*a-1))/3*(2+(2*b*b-1))/3*(2+(2*c*c-1))/3*(2+(2*d*d-1))/3)
# On z-link, all spatial or temporal face factors under external transfer
# differ at most by sign from the incoming half-momenta.
reject('sheet-factorization',d>0,g>0,(x*x-y*y)==0, (d+g*x*x)!=(d+g*y*y))
A=(1,1,-1,-1)
B=(1,-1,1,-1)
C=(1,-1,-1,1)
Bp=[(3*i+4*j)*Q(1,5) for i,j in zip(B,C)]
# Six independent entries for each arbitrary symmetric bilinear response.
def quad(V):
    return sum(u+v*r+w*s+x*r*r+y*r*s+z*s*s for r,s in zip(A,V))
reject('same-hessian',quad(B)!=quad(Bp))
reject('axial-identification',d>0,x>0,x*(1+d*a)==x*(1+d*b),a!=b)
reject('norm-identification',k>0,x>=0,y>=0,d+x*x*k==d+y*y*k,x!=y)
reject('nonaxial-distinction',d>0,x>0,y>0,x*(a+d*y)==x*(a+d*7*y/5))
def moment(V,n):
    return sum((a*r+b*s)**n for r,s in zip(A,V))
reject('skewness',moment(Bp,3)-moment(B,3)!=24*a*b*b*12/25)
reject('fourth',moment(Bp,4)-moment(B,4)!=16*b**4*144/625)
# Cancel all effects on every pure-gauge moment by a positive weight ratio.
reject('nonlocal-control',u>0,v>0,w>0,t*v==u, (t*w)*v!=w*u)
reject('scalar-covariant-rival',a>0,k!=0,k!=a,b!=0,1+b*k*(k-a)==1)
reject('transfer-inverse',x*y==1,x>1,u>0,t>0,t*u*(x-y)==4,
       u*t*((x+y)-2*y)!=4)
reject('weak-matching',a>0,b>0,t>0,u>0,x>0,y>0,
       x==t*(a+x*k),y==t*(b+y*g),(1-t*g)*y*a!=(1-t*k)*x*b)
reject('box-score',a>0,a*a==2,k>0,k*a==1,a*k*k!=1/a)
