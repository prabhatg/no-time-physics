from inverse import *
from scipy.optimize import brentq
for m in [mfit,20.]:
    R=Response(family('base'),m)
    r0,F0,p0,v0,k,s=R.f
    S=r0**.5
    beta=-R.model(140.)[3]*R.unit/F0
    c=F0/(4-beta)
    assert 3.58<beta<3.59 and S<.0051 and k/S<4.1e-6 and F0<.021*r0
    def path(N):
        F=F0*np.exp(-beta*N)
        r=(r0-c)*np.exp(-4*N)+c*np.exp(-beta*N)
        u=-beta*F
        d=beta*(beta-1)
        p=-r*d*F+beta*F**2/2
        dp=-d*F*(F-(4+beta)*r)-beta**2*F**2
        T=(4*r-F)*R.C/(3*s)*np.exp(3*N)*1e-9
        return r,F,p,u+dp,T
    n=brentq(lambda N:path(N)[-1]-.4,0,7)
    r,F,p,t,_=path(n)
    a=np.exp(n)
    out('m beta N g_rho g_s F/r',m,beta,n,r*R.C/(.4e9)**4*30/np.pi**2,s/a**3/(.4e9)**3*45/(2*np.pi**2),F/r)
    # Bound both the change of the modified norm and the late projection.
    I=10*S/1.5+8*k/S*(np.exp(3.5)-1)
    J=1.1*1000*.021*S**5/(6*k)
    end_shift=a**1.5*(abs(p)+abs(t)*1.01*np.sqrt(r))/k
    # quadratic terms of both norms are bounded by 1 +/- .00001 here
    assert np.sqrt(r)<1.e-6 and F<1.e-12
    late=4.5*a**1.5*r/k
    out('log_bound forcing end_shift late',I,J,end_shift,late)
    q_i=R.i
    z=R.evolve(np.array([[q_i[2]],[q_i[3]]]),False,.04)[:,0]
    cases=[('zero',z)]
    if m==20.:
        cases.append(('incoming',R.evolve(R.solve(128)[-1].reshape(2,1),False,.04)[:,0]))
    def norm(N,Y,V):
        r,F,p,T,_=path(N)
        h=hub(r,Y,V)
        w=Y-F-p
        z=V-h*T
        return np.exp(1.5*N)*np.sqrt(w*w+z*z+3*h*w*z)/k
    def rhs(N,x):
        Y,V=x
        r,F,*_=path(N)
        h=hub(r,Y,V)
        return V/h,(F-Y)/h-3*V
    for name,(q,v) in cases:
        x=[q+F0,v]
        Q=norm(0,*x)
        assert Q<1.1
        lo=max(0.,(Q*np.exp(-I)-J)*.99998-1.001*end_shift-late)
        hi=((Q+J)*np.exp(I))*1.00002+1.001*end_shift+late
        sol=solve_ivp(rhs,(0,.25),x,method='DOP853',rtol=1e-11,atol=1e-20)
        short=norm(.25,*sol.y[:,-1])
        out(name,'start short lower upper',Q,short,lo,hi)
        assert sol.success and lo<=short<=hi
        assert hi<.05 if name=='zero' and m==20 else .9<lo and hi<1.1
