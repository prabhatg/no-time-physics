"""Conditional fits, with timing and length calibration external."""
import numpy as np
import os,runpy,contextlib,io
from scipy.integrate import simpson
from scipy.optimize import brentq,minimize_scalar
from scipy.interpolate import CubicSpline
from scipy.special import log_ndtr, expit
import z3 as z
import sympy as sy
p=sy.Symbol('p')
r=1-2*p
vo=sy.Matrix([1,0,-1])
ve=sy.Matrix([r,-2*p,r])
P=sy.diag(p,r,p)
L=p*sy.Matrix([[1,-1,0],[-1,2,-1],[0,-1,1]])
assert L*vo==P*vo and (r*L*ve-P*ve).applyfunc(sy.expand).is_zero_matrix
for v,target in [(vo,2*p),(ve,2*p*r)]:
    assert sy.simplify((v.T*P*v)[0]-target)==0
print('mode check exact')
p,r=z.Reals('p r')
def test(label,*conditions,expect=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(p>0,p<.5,r==1-2*p,*conditions)
    assert (out:=solver.check())==expect
    print(label,out)
test('leaf gamma above 5/7',7*(2+p)>=5*(4-p))
test('hub two sigma condition',(4*p*40000<=3+2*p)!=(159998*p<=3))
test('fitted share fails even on hub',p==.0086543123993,159998*p<=3)
test('unscreened long hub',p==.00001,159998*p<=3,expect=z.sat)
test('equal short strength requires p=1/3',(1-p)*r==2*p*p,3*p!=1)
with contextlib.redirect_stdout(io.StringIO()):
    os.chdir('../range')
    code=runpy.run_path('torque.py')
    os.chdir('../shares')
f,d,s,info,fit,hc,fmt=[code[k] for k in 'f d s info fit hc fmt'.split()]
p0=.0086543123993
points=[1e-5,p0,.1,.25,.49]
masses=[6.3,13.4,20.]
print('long-range p gamma_leaf gamma_hub F_leaf F_hub')
sig=2.3e-5
for p in points:
    r=1-2*p
    print(fmt([p,(2+p)/(4-p),(2+r)/(4-r),(6/(4-p)**2/sig)**2,(12/(4-r)**2/sig)**2]))
def LRC(p,hub):
    b=4*p/(3+2*p) if hub else 2*(1-p)/(4-p)
    return -(b*(b+4.2e-5))/(2*sig**2)
for l in [12,15]:
    # logit(2p) variable. Evaluate near endpoint in long-double-safe log form.
    t=np.linspace(-36,36,2**l+1)
    p=expit(t)/2
    print('Cassini log BF uniform p L,C',l)
    for hub in [False,True]:
        delta=LRC(p,hub)
        print(fmt(delta.max()+np.log(simpson(np.exp(delta-delta.max())*2*p*(1-2*p),x=t))))
F=f(0)
chi0=fit(F)[1].sum()
def logZ(X,width):
    # exact multiplicative Gaussian calibration integral, truncated to positive gain
    x=X/s
    tau=1/width**2
    a=(x*x).sum(-1)+tau
    u=((d/s*x).sum(-1)+tau)/a
    Q=((d/s-u[...,None]*x)**2).sum(-1)+tau*(u-1)**2
    return (-Q/2-.5*np.log(a/tau)+log_ndtr(u*np.sqrt(a))-log_ndtr(1/width)).sum(-1)
def extra(p,m,hub,Y=f):
    r=1-2*p
    A=Y(m/hc)
    B=Y(m/(hc*np.sqrt(r)))
    q=np.asarray(8*p/(3*r) if hub else 2*r/(3*p))[...,None,None]
    return q*B+(0 if hub else np.asarray(2/(3*p))[...,None,None]*A)
def tree(p,m,hub,Y=f):
    return F+extra(p,m,hub,Y)
for m in masses:
  for hub in [False,True]:
    print('direct',m,'hub' if hub else 'leaf','p dchi2 Fpp Fpp|lnm')
    for p in points:
        X=tree(p,m,hub)
        dif=fit(X)[1].sum()-chi0
        arr=[]
        for step in [1e-4,5e-5]:
            h=min(p,.5-p)*step
            Xp=(extra(p+h,m,hub)-extra(p-h,m,hub))/(2*h)
            Xm=(extra(p,m*np.exp(step),hub)-extra(p,m*np.exp(-step),hub))/(2*step)
            arr.append(info(X,[Xp,Xm]))
        assert np.linalg.norm(arr[0]-arr[1])<1e-5*np.linalg.norm(arr[1])
        v,w=arr[1].T
        print(fmt([p,dif,v@v,np.linalg.norm(v-(v@w)/(w@w)*w)**2 if w@w>0 else v@v]),'relerr',fmt(np.linalg.norm(arr[0]-arr[1])/(1e-16+np.linalg.norm(arr[1]))))
# Numerical interpolation of templates in log inverse range
def interp(n):
    coords=np.linspace(np.log(.03),np.log(2.),n+1)
    cs=CubicSpline(coords,np.log(np.array([np.maximum(f(np.exp(t)),1e-280) for t in coords])))
    def Y(mu):
        x=np.asarray(mu)
        out=np.exp(cs(np.log(np.minimum(x,2.))))
        return np.where((x>=2)[...,None,None],0.,out)
    return Y
def sweep(Y,l):
    h=np.linspace(-25,25,2**l+1)
    cut=np.log((.5-1e-5)/1e-5)
    for m in masses:
      for hub in [False,True]:
        def cost(p):return fit(tree(p,m,hub,Y))[1].sum()-chi0
        score=[]
        for i,t in enumerate([h,h/25*cut]):
            p=expit(t)/2
            Z=tree(p,m,hub,Y)
            if i==0:
                A=Z/s
                g=(A*(d/s)).sum(-1)/(A*A).sum(-1)
                dif=((A*g[...,None]-d/s)**2).sum((-1,-2))-chi0
                I=np.where(np.diff(dif<=6.17))[0]
                roots=[brentq(lambda q:cost(q)-6.17,p[j],p[j+1],xtol=1e-14) for j in I]
                j=np.argmin(dif)
                lo=p[max(0,j-1)]
                hi=p[min(len(p)-1,j+1)]
                opt=minimize_scalar(cost,bounds=(lo,hi),method='bounded',options={'xatol':1e-13})
                pbest=opt.x if opt.fun<dif[j] else p[j]
                print(m,'hub' if hub else 'leaf','initial pass',bool(dif[0]<=6.17),'crossings',fmt(roots),'best p dchi',fmt([pbest,cost(pbest)]))
            for width in [.05,.01]:
                ll=logZ(Z,width)-logZ(F,width)
                weight=2*p*(1-2*p) if i==0 else 1/(2*cut)
                score.append(ll.max()+np.log(simpson(np.exp(ll-ll.max())*weight,x=t)))
        print('log BF',fmt(score),'BF',fmt(np.exp(score)))
        yield score
results=[]
for n,l in [(80,11),(160,12)]:
    Y=interp(n)
    error=max(np.linalg.norm(Y(mu)-f(mu))/np.linalg.norm(f(mu)) for mu in [.031927,.06912,.104,.192,.32,.48,.73])
    print('mesh',n,l,'relative interpolation error',fmt(error))
    assert error<.001
    results.append(np.array(list(sweep(Y,l))))
diff=np.max(abs(np.exp(results[0])-np.exp(results[1])))
print('max BF change',fmt(diff))
assert diff<.003
