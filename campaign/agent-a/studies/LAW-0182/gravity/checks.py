from z3 import *
print('Z3',get_version_string())
def check(name,*eq,witness=None):
    solver=Solver()
    solver.set(timeout=5000)
    solver.add(*eq)
    status=solver.check()
    print(name,status)
    assert status==(sat if witness else unsat)
    if witness:
        model=solver.model()
        print([(str(x),str(model.eval(x))) for x in witness])
        assert all(is_true(model.eval(e)) for e in eq)
a,b,x,y,z,v=Reals('a b x y z v')
check('gap-step', z==a*y-b*x,v==a*z-b*y,v*y-z*z!=b*(z*x-y*y))
check('fermion-seed',x>0,y>0,z==(x+y+1)*(x+y)-x,z<=(x+y)**2)
check('boundary-offset', (x+a*(v-1)+b)-2*(y+a*v+b)+(z+a*(v+1)+b)!=x-2*y+z)
check('gravity-offset', a==0,48*b==-1,x==-48*a,y==-48*b,y-x==1,witness=[a,b,x,y])
N=Int('copies')
check('face-count', N>=1,a>3,b>12,x>=0,4*a*(b*N+x)<=137*Q(101,100))
check('single-constant',x==a+b,y==a+b,x!=y)
check('material-offset', x==a+b,y==a+2*b,a==0,b==1,x!=y,witness=[a,b,x,y])
l,r,h,q=Reals('l r h q')
check('closed-cycle',x==l-r,y==r-h,z==h-q,v==q-l,x+y+z+v!=0)
check('missing-battery',x==l-r,y==r-h,z==h-q,v==q-l,l==1,r==0,h==0,q==0,x+y+z==1,witness=[x,y,z,v])
for W in [2,3,8]:
    u=[Real('u'+str(i)) for i in range(W+1)]
    d=Real('d')
    equations=[u[0]==0,u[W]==0,d>=0]+[(2+d)*u[j]-u[j+1]-u[j-1]==int(j==1) for j in range(1,W)]
    check('gauss-'+str(W),*equations,d*sum(u)+u[1]+u[-2]!=1)
    check('plate-'+str(W),*equations,d==0,Or(W*u[1]!=W-1,W*u[-2]!=1))
