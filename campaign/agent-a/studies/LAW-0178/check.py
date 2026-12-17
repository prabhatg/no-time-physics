"""Finite and algebraic challenges. No geometry used to evolve the states."""
from z3 import *
cases=[0,0]
def test(label,*query,satcase=False):
    solver=Solver()
    solver.set(timeout=10000)
    solver.add(*query)
    status=solver.check()
    print(label,status)
    assert status==(sat if satcase else unsat)
    if satcase:
        assert all(is_true(solver.model().eval(p,model_completion=True)) for p in query)
    cases[int(satcase)]+=1
t,p,q,r,s,a,b,j,d,x,y,z=Reals('t p q r s a b j d x y z')
H=lambda q,p:p*p+t*q*q-2*t*p*q
u=p-2*t*q
v=q+2*u
test('canonical determinant',(1-4*t)+4*t!=1)
test('energy',H(v,u)!=H(q,p))
test('shift plus update',H(q+2*(u+j),u+j)-H(q,p)!=2*j*(p-t*q)+j*j)
test('resonant state',p==t*q,0<t,t<1,q!=0,H(q,p)<=0)
test('positive off zero',0<t,t<=3/4,Or(q!=0,p!=0),H(q,p)<=0)
test('lost coercivity',t==0,p==0,q==2,H(q,p)==0,satcase=True)
test('high edge saturation',t==1,p==q,p==1,H(q,p)==0,satcase=True)
test('outside stability',1<t,t==2,1-2*t < -1,satcase=True)
test('unit roots',t>0,t<=.75,d>0,d*d==4*t*(1-t),(1-2*t)**2+d*d!=1)
test('no degeneracy',0<t,t<1,(1-2*t)**2==1)
test('harmonic secular',t==0,p==1,v==q)
test('energy generator mismatch',t==.5,4*t*(1-t)==1,RealVal('1.57079')>1,satcase=True)
test('covariance purity',a*a==t*(1-t),t-t*t!=a*a)
test('covariance transport',(1-4*t)**2+4*t*(1-4*t)+4*t!=1)
test('spectral weight',(1+d)**2-(1-d)**2!=4*d)
test('negative weight survives',0<d,d<1,(1-d)**2==0)
test('tuned zero',t==.5,d==1,d*d==4*t*(1-t),(1-d)**2==0,satcase=True)
test('only tuned zero',0<t,t<1,t!=.5,d*d==4*t*(1-t),(1-d)**2==0)
test('same effective beta',0<r,r<1,r==r*r)
test('analytic branch continuation',d>0,d*a==b,-d*a==b,a!=0)
test('Gauss',q==p,p+j!=q+j)
test('quadratic work closed',4*x*x+y*y==4*x*x,y!=0)
test('group speed bound',4*(x*x+y*y+z*z)<(x+y+z)**2)
test('strict speed',x>0,4*(x*x+y*y+z*z)==(x+y+z)**2)
test('sampled eigenphase sign',s>0,s<1,(1+s)**2<=(1-s)**2)
test('fringe',0<x,x<1,x**4>=x)
test('coherent tail',x>0,x<1,x*x==0)
test('clock efficiency',x>0,x/16!=x*(1/16))
test('phase invisible',x==1,y==-1,x!=y,x*x==y*y,satcase=True)
test('unobservable offset',a-b!=(a+j)-(b+j))
test('detuned meson',2*p==3*t,2*p+t!=4*t)
test('shared link cancellation',2*t==3,2*t==4)
# polynomial filter: require roots at n+1 distinct negative eigenvalues, normalize at positive one
for n in range(9):
    m=Reals(' '.join('m%d'%i for i in range(n+1)))
    def f(z):return Sum([c*z**i for i,c in enumerate(m)])
    test('filter degree '+str(n),f(1)==1,*[f(-RealVal(i)/(n+2))==0 for i in range(1,n+2)])
test('one-mode filter',a==b,a+b==1,a-b==0,satcase=True)
print('totals',cases)
