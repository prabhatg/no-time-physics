from heat import *
def trial(base,m,phase):
    T=base.x
    rho,tr,A,d,s=base(T).T
    cv=-3*T*s/A
    Tc=159.5
    r,_,a,_,_=base(Tc)
    H=(r*1e36/(3*M*M))**.5
    k=-m*.001/(H*a)
    x=(T-Tc)/5.
    w=np.maximum(1-x**2,0)
    c=np.cos(5*k*x+phase)
    v=np.sin(5*k*x+phase)
    p=w**6*c
    a1=-12*x*w**5/5
    a2=(-12*w**5+120*x*x*w**4)/25
    p1=a1*c-w**6*k*v
    p2=a2*c-2*k*a1*v-w**6*k*k*c
    dp=p
    de=T*p1-p
    dt=T*p1-4*p
    ds=p1
    dc=T*p2
    inside=abs(x)<1.
    # use 0.49 of the worst tabulated local uncertainty in each thermal variable
    def rel(y,E):return np.max(abs(y[inside])/np.interp(T[inside],t,E))
    ef=[rel(dt/T**4,ed),rel(dp/T**4,ep),rel(de/T**4,ee),rel(dc/T**3,ecv),rel((ds-s*dc/cv)/cv,ecs)]
    unit=.49/max(ef)
    models=[]
    for b in [-unit,unit]:
        entropy=s+ds*b
        heat=cv+dc*b
        assert max(rel(dt*b/T**4,ed),rel(dp*b/T**4,ep),rel(de*b/T**4,ee),rel(dc*b/T**3,ecv),rel(entropy/heat-s/cv,ecs))<=.5
        B=-3*T*entropy/heat
        assert max(entropy/heat)<1 and min(entropy/heat)>0
        models.append(CubicSpline(T,np.c_[rho+de*b,tr+dt*b,B,B*(heat-3*entropy),entropy]))
    return k,unit*max(abs(dt/T**4)),models
if __name__=='__main__':
    fitmass=0.
    for line in open('fit.log'):
        if line.startswith('base fit'):fitmass=float(line.split('gap0/-1/+1 ')[1].split()[0])
    assert 4<fitmass<8
    base=family('base')
    out('m phase k max_delta_trace_T4 base minus plus')
    for m in [*masses,fitmass]:
        value=run(base,m)(140)
        for phase in [0.,pi/2]:
            k,change,models=trial(base,m,phase)
            out(m,phase,k,change,value,*[run(model,m)(140) for model in models])
