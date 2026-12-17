from threshold import *
import torque as tr
f=tr.model(2e-5,.5)
def diff(m,dx):
    N=f(0,dx)
    return tr.fit(N+f(m/tr.hc,dx)/3)[1].sum()-tr.fit(N)[1].sum()
print('T* GeV trace multiplier fit meV length_um nonlinear ratio delta_chi2_gap0_gap-1_gap+1')
for scale in [1.,.5,2.]:
    plasma=Plasma(scale=scale)
    std=Model(.02,plasma)
    for t in Ts if scale==1 else [172.56,159.5]:
        g=initial(std,t)[4]
        mass=20.*(g/target)**.25
        model=Model(mass/1000,plasma)
        h,y,_,_,gg=initial(model,t)
        assert abs(gg/target-1)<1e-8
        L=5000*mass/20
        sol=model.solve(h,1/L,[y,0.])[0]
        print(vals(t,scale,mass,tr.hc/mass,model.cold(sol,L),*[diff(mass,x) for x in [0,-1,1]]),flush=True)
