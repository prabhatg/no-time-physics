from flint import arb as R,ctx
from scipy.integrate import solve_ivp
from math import cos
import z3 as z
ctx.prec=170
a,r,u,x,y,t,M,p,v=z.Reals('a r u x y t M p v')
def trial(label,*args,want=z.unsat):
    q=z.SolverFor("QF_NRA")
    q.add(*args)
    s=q.check()
    print(label,s)
    assert s==want
trial('signed-cut',x>0,y<0,a>0,t*a==y*(1+x*r)-x*y*r,t>=0)
trial('positive-hilbert',r<0,r*v>0,v>0)
trial('signed-energy-rival',r<0,r*v<0,v>0,want=z.sat)
trial('zero-sum-pole',M>0,x>=0,y<M,M+x==y)
trial('shot-budget',p>0,p<1,v>=0,p*(v+1)>=1,100*v<1,p*101<=100)
trial('null-tree',M>=0,x>0,u*x==1-M*u,u<=0)
trial('rate-balance',a>0,r>0,a*r==1,a+r<2)
trial('alias-scale',a>1,M>0,r>0,u*a==M,t==r*a,t*u==r*M,t!=r,want=z.sat)
def show(s,*A):print(s,*[v.str(10) for v in A])
for n in [R('.01'),R(1),R(10)]:
    show('occupancy, relative RMS lower',n,1/((n.exp()-1).sqrt()))
show('minimum occupancy for 10 percent',R(101).log())
print('m kappa T mean variance work relRMS pass')
for m in [1,0]:
 for K in [.25,1,4,16]:
    k=R(K)
    def rhs(t,Y):return (Y[1],(cos(m*t)**2+m**4*Y[0])/K)
    ts=[1,3,6,10]
    sol=solve_ivp(rhs,(0,10),[0.,0.],rtol=2e-12,atol=1e-14,t_eval=ts,method='DOP853')
    assert sol.success
    for T,num in zip(ts,sol.y[0]):
        t=R(T)
        C=(t*k.sqrt()).cosh()-1
        if m:
            mu=1-t.cos()
            d=(t/k.sqrt()).cosh()
            V=(d-1)/2+(d-(2*t).cos())/(2*(1+4*k))
        else:
            mu=t*t/2
            V=mu/k
        rel=V.sqrt()/mu
        assert abs(float(V)-num)<2e-10*(1+float(V))
        assert rel>R('.1') or rel<R('.1')
        print(m,K,T,*['%.9g'%float(v) for v in [mu,V,C,rel]],rel<R('.1'))
print('Arb decisive controls')
for k in [R(1),R(16)]:
    for t in [R(3),R(10)]:
        d=(t/k.sqrt()).cosh()
        V=(d-1)/2+(d-(2*t).cos())/(2*(1+4*k))
        show('k,t,relRMS',k,t,V.sqrt()/(1-t.cos()))
