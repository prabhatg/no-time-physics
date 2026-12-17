from release import *
Ts=[172.56,161.,159.5,158.,125.20,91.1880,80.3692]
def initial(model,T):
    u=log(T)
    s0=brentq(lambda s:model.p.maps(s)[0]-u,model.p.maps.x[0],model.p.maps.x[-1])
    rho=exp(s0)
    r=rho/model.C
    h=sqrt(r)
    tau=model.p.maps(s0)[1]
    slope=tau+model.p.maps(s0,1)[1]
    vel=-(4-tau)*h*r*slope
    gs=rho/(pi**2/30*(T*1.e9)**4)*(1-tau/4)
    kink=model.C/4*vel**2*(T0/(T*1.e9))**3*gs0/gs/baryon
    return h,r*tau,vel,slope,kink
if __name__=='__main__':
    nominal=Model(.02,Plasma())
    lower=Model(.02,Plasma(scale=.5))
    upper=Model(.02,Plasma(scale=2.))
    print('L and final T/GeV',vals(*(u for l in [3500,5000,7000] for u in [l,nominal.p.trace(nominal.C/l**2)[0]*1e-9])))
    print('GeV h* tau slope U approx half_approx double_approx m_meV_fit ratio3500 5000 7000')
    for T in Ts:
        h,y,v,s,g=initial(nominal,T)
        assert h>1/3500
        gl=initial(lower,T)[4]
        gu=initial(upper,T)[4]
        sol=nominal.solve(h,1/7000,[y,0.],tol=1e-9)[0]
        ans=np.array([nominal.cold(sol,l) for l in [3500,5000,7000]])
        fine=nominal.solve(h,1/5000,[y,0.],tol=1e-10)[0]
        assert abs(nominal.cold(fine,5000)-ans[1])<1e-4*ans[1]+1e-6
        print(vals(T,h,y/h**2,s,v,g,gl,gu,20*(g/target)**.25,*ans),flush=True)
