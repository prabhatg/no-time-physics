from z3 import *
def test(label,*a):
 s=SolverFor('QF_NRA'); s.add(*a)
 v=s.check();print(label,v);assert v==unsat
x,y,u,v,c,s,N,B,A,T,D,O,Z,P,k,e=Reals("x y u v c s N B A T D O Z P k e")
norm=(x-c*u+s*v)**2+(y-c*v-s*u)**2
def energy(c,s):return x*x+y*y+u*u+v*v-2*(x*(c*u-s*v)+y*(c*v+s*u))
test('full link',c*c+s*s==1,Or(norm<0,energy(c,s)!=norm))
test('linear',x==0,y==N,u==N,v==0,energy(1,4)+2*N*N!=-4*N*N)
test('quadratic',x==-N,y==0,u==N,v==0,energy(1-8,4)+2*N*N!=-10*N*N)
test('arbitrary cost',N>1,N>A-T,Or(A-4*N*N>=T,A-10*N*N>=T))
test('truncated link',x==0,y==0,u==1,v==0,(x-u+4*v)**2+(y-v-4*u)**2==1)
test('covariant difference',k>0,e>=1,c*k*k==e*e-1,Or(c<0,1+c*k*k!=e*e))
test('magnetic normalization',O>0,D>0,Z*D==O*O,Or(Z<=0,Z*D*v*v!=O*O*v*v))
test('necessary residue for static equality',D>0,v>0,Z*D*v*v==O*O*v*v,Z*D!=O*O)
test('two time orders',O>x,O> -x,(O-x)*u==1,(O+x)*v==1,(u+v)*(O*O-x*x)!=2*O)
test('Schur upper slope',100*x<=45,100*y<=1,x+145*y/100-1>=-1/2)
test('continuum contracted exchange',D==k*k+P,P>0,O>0,O*O==D,v*v<1,
     A*D==1,B*D*(O*O-v*v*k*k)==P,(A-v*v*B)*(P+(1-v*v)*k*k)!=1-v*v)
