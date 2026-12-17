from history import *
from scipy.optimize import brentq
def solve(model,h,kind='rest',L=800,tol=2.e-10):
    T,t=model.p.trace(model.C*h*h)
    y=t*h*h
    v=0.
    if kind=='zero':y=0.
    if kind=='track':
        t1=model.p.maps(log(model.C*h*h),1)[1]
        for _ in range(8):v=-(4-t)*root(y,v,h*h)*h*h*(t+t1)
    sol,peak,top=model.solve(h,1/L,(y,v),tol=tol)
    value=model.cold(sol,L)
    return value, T/1.e9,peak,model.cold(sol,400)
goal=cdm/baryon
print('target',vals(goal))
p=Plasma()
model=Model(.020,p)
sweep=[.005,.01,.02,.05,.1,.2,.5,1.,10.]
brackets=[]
for i,h in enumerate(sweep):
    odds,temp,peak,o4=solve(model,h)
    o2=solve(model,h,L=1200,tol=1.e-11)[0]
    fine=solve(model,h,tol=1.e-11)[0]
    assert abs(odds-fine)<1.e-6+1.e-4*odds
    vals2=[solve(model,h,kind=kind)[0] for kind in ['track','zero']]
    print('h T peak rest400 800 1200 track zero',vals(h,temp,peak,o4,odds,o2,*vals2),flush=True)
    if i and (last-goal)*(odds-goal)<0:brackets.append((sweep[i-1],h))
    last=odds
if brackets:
    h=brentq(lambda x:solve(model,x)[0]-goal,*brackets[0],xtol=1.e-10)
    for m,scale in [(.020,1),(.020,.5),(.020,2),(.0134,1),(.0063,1)]:
        rot=Model(m,Plasma(scale=scale))
        result=solve(rot,h)
        print('onset m scale ratio T peak ratio400',vals(h,m,scale,*result))
        if scale==1 and m==.020:
            assert abs(result[0]/goal-1)<1.e-4
            for dx in [-.01,.01]:
                print('onset step ratio',vals(dx,solve(rot,h*(1+dx))[0]))
