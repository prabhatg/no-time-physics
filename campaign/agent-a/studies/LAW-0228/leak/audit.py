from flint import arb as A,ctx
from itertools import product
import z3 as z
import csv,sys
ctx.prec=190
pi=A.pi();chi=pi/3;ln2=A(2).log();lam=chi/ln2
eta=A('.8')
def C(x):return -(1-x).log()
def delta(n,h):
    w=A('.002');D=16+w+A('.002')+A('.05')
    x=D/32
    return lam*((2*h+h*h)*ln2+(1+h)*((C(x**n)+C((x/2)**n))/n+h*(C(x)+C(x/2))+
        (1+h)*(C(w/(32-D))+C(w/(64-D)))))
def e(m,k):
    # simultaneously bound k latent sign means and k empirical missing rates
    return (2*A(4*k*20).log()/m).sqrt()
def test_gap(x):
    if x>0:return 1
    if x<=0:return 0
    raise ValueError(x)
def fmt(x):return f'{float(x):.10g}'
def one(b,n,h,m,axis):
    half=chi*(1+b)/2
    dist=(chi.sin()-half.sin()) if axis=='sin' else 2*((chi-half)/2).sin()
    eta0=1-dist/2
    loss=(1+(1+b)/2)*delta(n,h)
    return [fmt(eta0),fmt(loss),test_gap(dist-loss-2*(1-eta)-3*e(m,1))]
def both(v,n,h,m):
    error=A('10.5')*delta(n,h)
    return [fmt(1-v/2),fmt(error),test_gap(v-error-2*(1-eta)-3*e(m,4))]
def grid():
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('n h M design b_or_visibility ideal_critical_eta polygon_error pass'.split())
    for n,H,m in product([1,2,4,8,16],['0','.001','.01'],[10**4,10**6]):
        h=A(H)
        for axis,B in product(['sin','optimal'],['0','.1','.2','.25','.5','1']):
            out.writerow([n,H,m,axis,B,*one(A(B),n,h,m,axis)])
        for V in ['1','.9','.8','.7','.65','.5','0']:
            out.writerow([n,H,m,'two-dose',V,*both(A(V),n,h,m)])
def solve(name,constraints,result=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*constraints)
    ans=q.check()
    print(name,ans)
    assert ans==result
    if ans==z.sat:print(q.model())
def checks():
    x,y,u,v,a,b,r,t=z.Reals('x y u v a b r t')
    # Ordered ideal Bernoulli rates x >= y. a,b are shared recorded masses.
    solve('shared-law cap',[0<=y,y<=x,x<=1,a>=0,b>=0,a<=y,b<=1-x,a+b>1-x+y])
    solve('saturable',[x==1,y==z.RealVal('0.5'),a>=0,b>=0,a<=y,b<=1-x,a+b==1-x+y],z.sat)
    # Use absolute components. Strictly closer than the claimed threshold
    # would make both component sums smaller than the minimum norm r.
    solve('two-axis lower bound',[x>=0,y>=0,u>=0,v>=0,r>0,x*x+y*y>=r*r,
        u*u+v*v>=r*r,x+u<r,y+v<r])
    solve('stationary alias',[a==b,7+a==2*(7+b),1+a==2*(1+b)])
    solve('tracking supply',[a>=0,b>=0,7+b==2*7,1+a==2],z.sat)
    print('delta primary',fmt(delta(8,A('.001'))))
    print('ideal largest b at eta .8',fmt(1-4*(1-eta).asin()/chi))
    for m in (10**4,10**6):
        print('M, sign radius k=1,k=4',m,fmt(e(m,1)),fmt(e(m,4)))
        for b in ['0','.1','.2','.25','.5','1']:
            print('one bank beta',b,*(one(A(b),8,A('.001'),m,'sin')+one(A(b),8,A('.001'),m,'optimal')))
        for v in ['1','.9','.8','.7','.65','.5','0']:
            print('both V',v,*both(A(v),8,A('.001'),m))
if __name__=='__main__':
    if len(sys.argv)>1:grid()
    else:checks()
