from flux import *
def bath():
    y=2*pi*np.arange(2048)/2048
    for delta in [0,.2]:
        p,r=backwards(.12,y,delta)
        q=np.roll(r,len(y)//2)
        for w in [1.,.25,.5]:
            J=np.mean((w*r+(1-w)*q-1)**2)
            V=w*(1-w)*np.mean((r-q)**2)
            # Integrate transformed stress directly including Schwarzian
            energies=[]
            for z in [0.,pi**2]:
                def E(f):
                    g=der(np.log(f))
                    return np.mean(z*(f*f-1)-2*der(g)+g*g)
                energies.append(w*E(r)+(1-w)*E(q))
            cold,hot=energies
            gain=(hot-cold)/pi**2
            B=24*beta(p,32)
            assert max(abs(gain-J-V),abs(cold-gain-B))<1e-10
            print('delta weight J estimated V S',delta,w,J,gain-J,cold-gain)
    print('noise SD V S',np.sqrt(2)*1e-7/pi**2,1e-7*np.hypot(1+1/pi**2,1/pi**2))

def prep(rng,cycles):
    om=.12
    u=np.linspace(1,0,33)
    # Static sites in the trial background. First arrival from surface T=0.
    arrival=iv(lambda u,t:-R*om/(lapse(u,t)*np.sqrt(fields(u)[0])),0)(u)[0]
    assert min(np.diff(arrival))>0
    phase=iv(lambda u,t:rhs(u,t),2*pi*cycles)(u)[0]
    I=fields(u)[4]
    local=2*np.arctan2(np.exp(I)*np.sin(arrival/2),np.cos(arrival/2))
    assert max(arrival)<2*pi
    # Independently integrate station proper times from arrival to readout.
    gap=om/fields(u)[-1]
    dt=np.array([quad(lambda T:lapse(a,T)/om,t,2*pi*cycles)[0] for a,t in zip(u,arrival)])
    Z=np.diag([-1.,1]);X=np.eye(2)[::-1]
    swap=np.eye(4)[[0,2,1,3]]
    assert np.allclose(swap@np.kron(Z,np.eye(2))@swap,np.kron(np.eye(2),Z))
    def read(offset,tune,eta,order):
        out=np.zeros((len(u),2))
        for i in order:
            token=np.array([1.,np.exp(1j*offset[i])])/np.sqrt(2)
            state=(swap@np.kron([1.,0.],token)).reshape(2,2)
            rot=np.diag([1.,np.exp(1j*tune*gap[i]*dt[i])])
            state=rot@state
            rho=state@state.conj().T
            rho=eta*rho+(1-eta)*np.diag(np.diag(rho))
            out[i]=np.trace(rho@X).real,np.trace(np.kron(rho,rho)@np.kron(X,X)).real
        return out
    ideal=np.cos(phase)
    for offset,f,e in [(local,1.,1.),(0*local,1.,1.),(local,1.01,1.),(local,1.,.5),(local,1.,0.)]:
        A=read(offset,f,e,range(len(u)))
        assert np.array_equal(A,read(offset,f,e,rng.permutation(len(u))))
        print('payload end phase tuning coherence max X XX errors',offset[-1],f,e,abs(A[:,0]-ideal).max(),abs(A[:,1]-ideal**2).max())
        if f==1 and offset[-1]>0:assert max(abs(A[:,0]-e*ideal))<1e-10
    print('arrival end, surface recording phase',arrival[-1],2*pi*cycles)
def counts(rng):
    # Distinct point processes for ticks and independent serial rod marks
    t=quad(lambda T:lapse(.6,T)/.12,0,2*pi)[0]
    l=quad(lambda u:R/np.sqrt(fields(u)[0]),0,1)[0]
    expected=np.array([t,l]);n=512
    state=rng.bit_generator.state
    for scale in [1.,2.]:
        rng.bit_generator.state=state
        rate=4000/scale
        raw=rng.poisson(expected*scale*rate,size=(n,2))
        if scale==1:base=raw.copy()
        assert np.array_equal(raw,base)
        mu=raw.mean(0)/rate
        se=raw.std(0,ddof=1)/rate/np.sqrt(n)
        assert (abs(mu-expected*scale)<5*se).all()
        print('scale, true T L, inferred T L, SE',scale,*(expected*scale),*mu,*se)
    np.savetxt('counts.dat',base,fmt='%d')
if __name__=='__main__':
    rng=np.random.default_rng(32802)
    bath();prep(rng,1.25);prep(rng,1.5);counts(rng)
