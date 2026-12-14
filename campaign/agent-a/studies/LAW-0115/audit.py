from source import *
from scipy.integrate import quad
from feedback import coupling,experiment
from challenge import pole
from aperture import criterion
def exact():
    # Logical witnesses and an independent mechanical/retarded evaluator
    assert abs(3*.4+4*.45-3)<1e-12 and 40*.45==18 and 140*.45!=27
    assert np.max(abs(pole('thirteen',1e-5,0)-pole('thirteen',0,0)-[0,0,1e-5]))<1e-12
    assert criterion(.5,0)==17/8 and criterion(.5,.5)<0
    states=np.array([[1,1],[1,-1]])/sqrt(2)
    assert np.allclose(abs(states)**2,.5) and np.allclose(states@states.T,np.eye(2))
    print('four solver witnesses replayed')
    f,w=table('audit','chi inferredK inferredDensity localEnergyRel forceRel WardError shapeError supportOmitted')
    for chi in speeds:
        K=rho*(chi/kap)**2
        omit=0.;err=0.;balance=0.;ward=0.
        # Force at center equals time derivative of total momentum of a half rod.
        dx=lambda fn:quad(fn,0,1,epsabs=1e-28)[0]
        Pprime=-rho*chi**2*A*dx(lambda x:sin(kap*x))
        force=-K*kap*A
        for phase in np.arange(13)*2*pi/13:
            e=dx(lambda x:rho*(chi*A*sin(kap*x)*sin(phase))**2+K*(A*kap*cos(kap*x)*cos(phase))**2)
            balance=max(balance,abs(e/(rho*chi*chi*A*A/2)-1))
            # Energy derivative of [0,R/3] and outgoing flux from the same constitutive stress
            t=1/3
            dE=quad(lambda x:A*A*chi*sin(phase)*cos(phase)*(rho*chi**2*sin(kap*x)**2-K*kap**2*cos(kap*x)**2),0,t,epsabs=1e-27)[0]
            flux=K*kap*A**2*chi*cos(kap*t)*sin(kap*t)*sin(phase)*cos(phase)
            balance=max(balance,abs(dE+flux)/(rho*chi**3*A*A))
        for mu in np.linspace(-1,1,41):
            z=chi*mu
            # upper-index positive frequency exp(-i omega t), spatial transform exp(-ikx)
            xx=-2*K*kap*A*dx(lambda x:cos(kap*x)*cos(z*x))
            tx=-2*rho*A*chi*dx(lambda x:sin(kap*x)*sin(z*x))
            tt=2*rho*A*(cos(z)-kap*dx(lambda x:cos(kap*x)*cos(z*x)))
            ward=max(ward,abs(tt-mu*tx)/(2*K*A),abs(tx-mu*xx)/(2*K*A))
            err=max(err,abs(xx/(-2*K*A)-F(z)))
            omit=max(omit,abs(tx)/(2*K*A))
        recovered=2*e/(kap*A)**2
        assert max(abs(Pprime/force-1),balance,ward,err)<1e-9
        w(chi,recovered,recovered*(kap/chi)**2,balance,abs(Pprime/force-1),ward,err,omit)
    f.close()
def refinement():
    rows=data('sky');error=0
    for v in rows:
        ref=next(y for y in rows if y['chi']==v['chi'] and y['case']==v['case'] and y['polar']=='64')
        if float(ref['tensorOverShear'])>1e-14:
            error=max(error,abs(float(v['tensor'])/float(ref['tensor'])-1))
    print('sky above floor',error)
    assert error<1e-6
    print('largest directional recoil relative to unit pattern',max(float(z['recoil'])*float(z['tensor']) for z in rows))
    for name in ['three','seven','thirteen']:
        st,sb,_=response('shear',.4,64)
        t,b,_=response(name,.4,64)
        for q in (0.,1e-5,.01):
            y=next(x for x in data('signals') if x['case']==name and x['chi']=='0.4' and float(x['q'])==q and x['error']=='ideal')
            r=float(y['ratio'])
            inferred=(r*st-t)/(b-t-r*(sb-st))
            assert abs(inferred-q)<1e-13
    assert all(float(x['worstError'])<1e-6 for x in data('views') if x['fault']!='all')
    print('largest cap quadrature change',max(float(x['change']) for x in data('caps')))
    print('max scaled residual from omitted link stress',max(float(x['supportOmitted']) for x in data('audit')))
def direct():
    # Step every beam in both directions. No convolution, no memory kernel.
    N=16;dt=1/N;chi=.4;M=2*rho;K=M*chi**2
    b=coupling('shear',0.,chi,N,8)
    left=np.zeros_like(b);right=np.zeros_like(b)
    x=A;v=0.;escaped=0;worst=0;ix=0
    out,ref=experiment('shear',0.,N)
    for j in range(1,int(out[2])+1):
        inc=2*np.sum(b*(left+right))
        vhalf=(2*M*v-dt*(K*x+inc))/(2*M+dt**2*K/2+2*dt*np.sum(b*b))
        v=2*vhalf-v;x+=dt*vhalf
        left+=b*vhalf;right+=b*vhalf
        escaped+=dt*(np.sum(left[:,0]**2)+np.sum(right[:,-1]**2))
        left[:,:-1]=left[:,1:];left[:,-1]=0
        right[:,1:]=right[:,:-1];right[:,0]=0
        if j==round(ref[ix][0]*N):
            y=ref[ix];ix+=1
            worst=max(worst,abs(x-y[1])/A,abs(escaped-y[5])/out[5],abs(dt*np.sum(left**2+right**2)-y[6])/out[5])
    assert ix==len(ref) and worst<1e-9
    print('direct step scaled discrepancy',worst)
    # Drop the reaction on the oscillator. Same impedance and finite observed radiation.
    j=np.arange(out[2])
    v0=-A*chi*sin(2*np.arctan(dt*chi/2)*(j+.5))*cos(np.arctan(dt*chi/2))
    missing=2*dt*sum(np.sum(np.convolve(v0,row)[:len(j)]**2) for row in b)
    assert missing>1e-24
    print('escape with no debit',missing)
def record():
    for row in data('signs'):
        if row['returnLink']=='8':assert float(row['bothCorrect'])==0
        else:assert (float(row['bothCorrect'])>.9)==(float(row['betaGap'])>1)
    v=np.array([1.,0.]);flip=np.array([[0.,1.],[1.,0.]])
    for stop in (192,8):
        for s in (0,1):
            t=v.copy()
            for step in range(1,257):
                if s and step in (4,stop):t=flip@t
                assert t[s*int(4<=step<stop)]==1
    # 128 coupled timing energies leave phase expectation unchanged under parity copying.
    mass=np.array([__import__('math').comb(128,k) for k in range(129)],float)/2**128
    assert abs(sum(mass[::2])-.5)<1e-12
    assert abs(mass@mass-float(data('tag')[6]['focus']))<1e-13
    print('record rail and label controls passed')
if __name__=='__main__':exact();refinement();direct();record()
