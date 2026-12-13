"""Positive finite Hamiltonian realization of the subtracted matrix response."""
from kernel import *
epsilon=.2
mass=m*np.array([2*(1-epsilon**2),4.5])
spring=mass*np.array([.16,.36])
def hidden(z,p):
    return .01*(z/.16)**2*(p*p-.16)/(p*p-z)
def bath(K,dk,n):
    k=np.arange(round(K/dk))*dk+.5*dk
    a,b,c=local(k,n)[:,:,3].T
    assert min(a)>0 and min(b-c*c/a)>0
    B=m*sqrt(2*dk/pi)*k*np.array([sqrt(a),c/sqrt(a)])
    B=np.column_stack((B,np.array([0.,1.])[:,None]*(m*sqrt(2*dk/pi)*k*sqrt(b-c*c/a))))
    return np.tile(k**2,2),B
def release(K,dk,n,dt,nu,B0,p,save):
    B=np.column_stack((B0,[0,m*sqrt(.01*(p*p-.16)/.16**2)]))
    stiff=np.r_[spring,nu,p*p]
    eig=np.linalg.eigvalsh(np.diag(mass)-B@B.T)[0]
    assert eig>0
    x=np.zeros_like(stiff);v=x.copy();x[:2]=[A,A/2]
    E0=.5*spring@x[:2]**2
    a=dt/2
    D=1/(1+a*a*stiff[2:])
    S=np.linalg.inv(np.diag(mass+a*a*spring)-(B*D)@B.T)
    delta=0.;trace=[];resid=0.
    for i in range(round(60/dt)+1):
        q=x[:2];vel=v[:2];vb=v[2:]
        mechanical=.5*(mass@vel**2+spring@q**2)
        radiation=.5*(vb[:-1]@vb[:-1]+stiff[2:-1]@x[2:-1]**2)
        store=.5*(vb[-1]**2+stiff[-1]*x[-1]**2)
        mixing=vel@(B@vb)
        delta=max(delta,abs((mechanical+radiation+store+mixing-E0)/E0))
        momentum=-2*m*vel[1]
        resid=max(resid,abs(momentum+m*(1+epsilon)*((1-epsilon)*vel[0]+vel[1])+m*(1-epsilon)*(-(1+epsilon)*vel[0]+vel[1])))
        trace.append(-2*m/hub*q[1])
        if i%round(.25/dt)==0 and K==144:
            save(p,i*dt,*q,trace[-1],momentum,mechanical,radiation,store,mixing)
        if i==round(60/dt):break
        rhs=(-a*stiff)*(x+a*v)
        raw=D*rhs[2:]
        dv=S@(rhs[:2]-B@raw)
        inc=raw-D*(B.T@dv)
        v[:2]+=dv;vb+=inc
        x+=dt*v
        v[:2]+=dv;vb+=inc
    print('bath',K,dk,n,dt,p,len(nu),eig,E0,delta,radiation,store)
    return np.array(trace),[K,dk,n,dt,p,len(nu),eig,E0,delta,mechanical,radiation,store,mixing,resid]
def probes():
    f,w=table('driven','omega pole hidden Ere Eim Hre Him hubLag hubAmplitude delayRe delayIm phaseA phaseB pressureReadout staticRatio meanGaugeEnergy inputPower channelPower')
    F=1e-15
    for omega in [.4,.6]:
        arr=[float(r['real'])+1j*float(r['imag']) for r in data('self') if r['K']=='288' and float(r['w'])==omega]
        R=np.array([[arr[0],arr[2]],[arr[2],arr[1]]])
        for pole in [1.2,3.]:
            z=omega**2
            H=hidden(z,pole)
            Z=np.diag(spring-mass*z)-m*m*(R+np.diag([0,H]))
            a,b=np.linalg.solve(Z,[0.,F])
            tip=(1-epsilon)*a+b
            X=-2*m/hub*b
            tau=2*tip*exp(1j*omega)-X*(1+exp(2j*omega))
            t,d=rule(96)
            u2=(omega*abs(tip)*sin(pi*(1+t)))**2
            diff=-pi/omega*(d@(u2/(1+sqrt(1-u2))))
            gauge=F/1e-4/(1-z/4)
            P=omega/2*F*b.imag
            J=omega/2*m*m*np.vdot([a,b],R.imag@[a,b]).real
            w(omega,pole,H,a.real,a.imag,b.real,b.imag,np.angle(X),abs(X),tau.real,tau.imag,
              *(diff*gaps/.0001),gauge,1/(1-z/4),.25*1e-4*gauge**2*(1+z/4),P,J)
    f.close()
def run():
    probes()
    f,w=table('release','K dk nodes dt pole modes minMass initial energyError motion bath dark mixing comError peakHubGap timeOfPeak')
    g,save=table('history','pole time E H hub momentum motion bath dark mixing')
    for K,dk,n,dt in [(96,.04,128,.025),(96,.02,224,.0125),(144,.02,224,.0125)]:
        nu,B0=bath(K,dk,n)
        a,b=[release(K,dk,n,dt,nu,B0,p,save) for p in (1.2,3.)]
        diff=abs(a[0]-b[0]);print('peak',max(diff))
        for v in (a,b):w(*v[1],max(diff),dt*np.argmax(diff))
    f.close();g.close()
if __name__=='__main__':run()
