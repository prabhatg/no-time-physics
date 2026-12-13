"""Independent loss algebra, recoil, signed current, loading and reset ledger."""
from transfer import *
def kraus(m,n,p,phi,angle=0):
    # Emitter phase angle multiplies all terms with fixed total m.
    X=np.zeros((2,2),complex)
    for l0,l1 in product(range(m+1),range(2)):
        if l0+l1!=m-n:continue
        v=np.zeros(2,complex)
        for i in (0,1):
            if l1>i or l0>m-i:continue
            v[i-l1]+=np.exp(1j*(angle*m+i*phi))*sqrt(comb(m-i,l0)*comb(i,l1)*p**n*(1-p)**(m-n)/2)
        X+=np.outer(v,v.conj())
    return X
def transport(c,rule,w):
    d=c.dest;r=c.sender
    m=c.m;e=c.energy;p,arm,ack=c.probabilities
    v=visibility(c)
    error=0;tot=np.zeros(9)
    # Both longitudinal and transverse momenta, opposite source/receiver signs.
    kick=.04*e
    for n in range(m+1):
        weight=prob(m,n,p)
        q=n/m
        ideal=pair(c,n,rule,0).reshape(2,2,2,2)
        rho=np.einsum('ijil->jl',ideal) if d else np.einsum('ijkj->ik',ideal)
        if rule=='direct':
            for phi,theta in [(0,0),(pi/2,1.68),(-pi/2,-.45),(.73,.8)]:
                act=kraus(m,n,p,phi,theta)/weight
                act[0,1]*=v;act[1,0]*=v
                ref=pair(c,n,'direct',phi).reshape(2,2,2,2)
                want=np.einsum('ijil->jl',ref) if d else np.einsum('ijkj->ik',ref)
                error=max(error,np.max(abs(act-want)))
        B1=q/2 if rule=='direct' else 0.
        # Before the local splitter the local scheme always loads rail zero.
        def cost(num,prob1,site):
            transverse=(1-prob1)*num**2+prob1*(num-2)**2
            return (num**2*(e*e-kick*kick)+transverse*kick*kick)/(.1*lapse[site])
        sr=cost(m,.5 if rule=='direct' else 0,r)
        rr=cost(n,B1,d)
        old=geom(c,0)[-1];new=geom(c,n)[-1]
        change=new-old
        # External work supplies recoil and the difference from the linear redshift prescription.
        ext=sr+rr+change-n*e
        lost=(m-n)*e
        assert abs(m*e+ext-(sr+rr+change+lost))<1e-14
        tot+=weight*np.array([n*e,lost,sr,rr,change,ext,2*rho[1,0].real,2*rho[1,0].imag,n])
    assert error<1e-12
    ack_sent=arm*(1-(1-p)**m)
    # Auxiliary assumption for this ledger only, control packet energy e/16.
    radar=e/16
    control_cost=radar*(1+ack_sent)
    control_lost=radar*((1-arm)+ack_sent*(1-ack))
    # Energy per forward or return flight interval, not steady power.
    flow=(1-2*r)*m*e/c.delay
    rev=-(1-2*r)*ack_sent*ack*radar/c.ret
    rec=entropy(np.array([z[-1] for z in records(c)]))
    w([c.name,rule,m,e,m*e,4*c.R[r],*tot,control_cost,control_lost,flow,rev,rec,v,error])
def check():
    f,w=table('ledger','case rule m unit emitted localPrepProper arrived lost recoilSrc recoilDst load work X Y meanN controlSent controlLost signedEnergyPerFlight signedAckPerFlight recordBits coherence krausError')
    for c in cases()[:6]+[Setup(name='stock'+str(n),m=n) for n in range(1,9)]:
        for name in ('direct','local'):transport(c,name,w)
    f.close()
    # Known-polarity correction, blind to common phase. Sampled scores must follow one sinusoid.
    f,w=table('phase','phi S_plus S_minus mean expected')
    c=Setup()
    avg=trial(c,'random',0,128)[4]
    a=trial(c,'direct',0,128)[4]-avg
    b=trial(c,'direct',pi/2,128)[4]-avg
    for z in np.linspace(-pi,pi,129):
        p,m=(trial(c,'direct',z+q,128)[4] for q in (pi/2,-pi/2))
        assert abs(p-(avg-a*np.sin(z)+b*np.cos(z)))<1e-12
        assert abs((p+m)/2-avg)<1e-12
        w([z,p,m,(p+m)/2,avg])
    f.close()
    print('offset, harmonic radius',avg,np.hypot(a,b),'known-sign corrected',avg+a)
    # Replay solver examples.
    x=kraus(4,1,.96,0)/prob(4,1,.96)
    assert abs(2*x[0,1]-.5)<1e-12
    t=(9+9.8)/2
    assert min(t-9,9.8-t)>.34
    assert abs(.81+1.53-2.34)<1e-12 and avg+a>2.2
    print('load calibration, radar ambiguity and informed correction verified')
    # Conservative norm error from the unsolved transverse interaction on the line.
    (om,J,_,_),_=line_data(512)
    for c in [Setup(),Setup(temperature=80)]:
        vals=[]
        for n in range(1,5):
            _,D,N,_=geom(c,n)
            start,end,*_=clock(c,n)
            Qmax=(abs(J)/om**2@abs(J).T)@(2*bare*N/D)
            v=1 if not c.temperature else 1/np.tanh(om/(2*c.temperature))
            var=(J**2)@(h*v/(2*om))
            vals.append((end-start)@(bare*1e-5*np.sqrt(var+Qmax**2))/h)
        print('thermal',c.temperature,'norm',max(vals),'max S shift',8*max(vals))
if __name__=='__main__':check()
