"""Independent dense propagator in physical bit labels. Conservation, selected refinements."""
from binding import *
from scipy.linalg import eigh
from scipy.integrate import quad
import csv
def dense(L,t,kind,i):
    # Rescale the crossing duration on small verification devices to keep bands open.
    recurrence.fix(t)
    K=proper(.02,10,.75,2)
    E=ring.mass(.02,10,.75,2)
    v=-proper(.02,10,.75,0).mean()/10
    j=np.arange(L)
    which=np.searchsorted(np.cumsum(fraction)*L,j,side='right')
    signs=mask[which]
    state=np.zeros((4,L),complex)
    packet=np.where(which==0,np.sin(pi*(j+.5)/(L*fraction[0]))**16,0.)
    packet/=np.linalg.norm(packet)
    state[i]=packet
    S=np.zeros((L,L),complex);S[j,(j+1)%L]=1
    S[-1,0]=-1 if kind=='cayley' else 1j
    if kind=='cayley':
        P=-2j*h*L/t*(S-np.eye(L))@np.linalg.inv(S+np.eye(L))
        waveset=ring.spectrum(L,E[i^mask],1,48,16)
    else:
        P=-.5j*L*h/t*(S-S.conj().T)
        waveset=waves(L,E[i^mask],24,16) if kind=='local' else boundstate(L,K,i,mask,v,24,16)
    # Assemble hopping between lab basis states, including contact flips
    H=np.zeros((4*L,4*L),complex)
    for k in range(4):
        idx=(k^signs)*L+j
        H[np.ix_(idx,idx)]=P
    if kind=='bound':
        J=H/v+np.diag(np.repeat(K,L))
        H=5*np.eye(4*L)-J@J/20
    else:H+=np.diag(np.repeat(E,L))
    D=H-np.eye(4*L)*E[i]
    lam,U=eigh(D,driver='evd')
    weights=U.conj().T@state.flatten()
    # stationary history constraint on 8 time-bin links, derived by forward propagation
    steps=8
    hist=np.exp(-1j*np.arange(steps+1)[:,None]*t*lam/(steps*h))*weights
    histres=np.max(abs(hist[1:]-np.exp(-1j*t*lam/(steps*h))*hist[:-1]))
    exact=(hist[[2,4,8]]@U.T)*np.exp(-1j*times[:,None]*E[i]*t/h)
    w,B,comp,A,z,c=waveset
    test=np.zeros((3,4,L),complex)
    for r in [3,2,1,0]:
        idx=j[which==r]
        test[:,i^mask[r],idx]=(comp*B[r])@np.exp(1j*w[r,:,None]*(np.arange(len(idx))+.5)/L)
    dp=test.reshape(3,-1)/np.sqrt(L)
    energies=np.sum((exact@D.T)*exact.conj(),axis=1)
    var=np.sum(abs(exact@D.T)**2,axis=1)-energies.real**2
    error=max(np.linalg.norm(dp-exact,axis=1))
    # finite time window: projection on launch segment at any time vs final snapshot
    space=(hist@U.T).reshape(9,4,L)
    avg=np.mean(np.sum(abs(space[:,:,which==0])**2,axis=(1,2)))
    final=np.sum(abs(space[-1,:,which==0])**2)
    adj=np.roll(np.eye(L),1,axis=0)+np.roll(np.eye(L),-1,axis=0)
    far=np.max(abs(P)*(adj==0))
    assert error<1e-6 and np.ptp(energies.real)<1e-8 and np.ptp(var)<1e-8
    return [kind,L,i,error,histres,np.ptp(energies.real),np.ptp(var),avg,final,far]
def refinements():
    f,put=ring.sheet('refine','name k gram_error population_error packet_error norm_deficit')
    for name,L,e,b,q,dr,rule,N,M,p in ring.configs():
        recurrence.fix(recurrence.old)
        raw=np.load('temp/'+name+'.npz')
        for k in [-16,0,17]:
            E=ring.mass(e,b,q,k,rule)
            G,P,A,r,_,_=ring.sector(L,E,dr,2*M,p,rule)
            put([name,k,*diff(raw,G,P,A,k),max(abs(r))])
    for name,t,q in recurrence.settings():
        recurrence.fix(t)
        raw=np.load('temp/'+name+'.npz')
        for k in [-16,0,17]:
            E=ring.mass(.02,10,q,k)
            G,P,A,r,_,_=ring.sector(2**26,E,1,60,16,'flip')
            put([name,k,*diff(raw,G,P,A,k),max(abs(r))])
    for n in [21,22,24,26]:
        raw=np.load('temp/local%d.npz'%n)
        for k in [-16,0,17]:
            _,G,P,A,r,*_=block((2**n,k,40,16))
            put(['local'+str(n),k,*diff(raw,G,P,A,k),max(abs(r))])
    for name,t,q,L,rule in configs():
        raw=np.load('temp/'+name+'.npz')
        for k in [-16,0,17]:
            _,G,P,A,r,*_=boundblock((L,k,40,16,t,q,rule))
            put([name,k,*diff(raw,G,P,A,k),max(abs(r))])
    f.close()
def diff(raw,G,P,A,k):
    errors=[np.max(abs(raw[letter][k+16]-val)) for letter,val in zip('GPA',[G,P,A])]
    assert max(errors)<1e-6,errors
    return errors
def geometry():
    f,w=ring.sheet('ranging','e b annulus mass radar_span proper_span')
    for e,b in [(0,10),(.01,10),(.02,10),(.034,10),(.027,12)]:
        m=ring.add(4,ring.add(2,0,e),4*(1-ring.root(4,.95)))
        span=ring.root(b,m)*quad(lambda r:1/(1-2*m/r),4,b)[0]
        closed=ring.root(b,m)*(b-4+2*m*np.log((b-2*m)/(4-2*m)))
        dist=quad(lambda r:1/ring.root(r,m),4,b)[0]
        assert abs(span-closed)<1e-10
        w([e,b,m,ring.mass(e,b,1,0)[2],span,dist])
    f.close()
def archive():
    import gzip
    for group,prefix in [('.csv','sectors'),('_modes.csv','modes')]:
        with open('temp/'+prefix+'.txt','w') as output:
            for i,name in enumerate([z[0] for z in ring.configs()]+[z[0] for z in recurrence.settings()]):
                with open('temp/'+name+group) as inp:
                    title=next(inp)
                    if not i:output.write('case,'+title)
                    for line in inp:output.write(name+','+line)
        Path(prefix+'.csv.gz').write_bytes(gzip.compress(Path('temp/'+prefix+'.txt').read_bytes(),mtime=0))
def energies():
    # Exact moments in the nearest-neighbor model from finite packet differences.
    # Compact launch envelope extends essentially to zero before the first contact.
    f,put=ring.sheet('energy','name active initial_mean sigma max_sector_mean_change max_sector_sigma_error')
    for name,t,q,L,rule in configs():
        v=-proper(.02,10,q,0).mean()/10
        j=np.arange(3*L//8)
        frame=np.pad(np.sin(pi*(j+.5)/len(j))**16,(3,3))
        frame/=np.linalg.norm(frame)
        def diff(y):return -.5j*L*h/(t*v)*(np.roll(y,-1)-np.roll(y,1))
        kinetic=diff(frame);sq=diff(kinetic)
        mu=np.vdot(kinetic,kinetic).real
        m4=np.vdot(sq,sq).real
        raw=np.load('temp/'+name+'.npz')
        K=np.array([proper(.02,10,q,k) for k in range(-16,18)])
        E=raw['E']
        shift=-mu/20
        second=K*K*mu/100+m4/400
        for active in [0,1]:
            s=active*(1-bits//2)
            p=np.stack([np.pad(ring.sine(33),(j,1-j)) for j in s]).T**2/4
            mean=np.sum(E*p)
            sigma=np.sqrt(np.sum(p*((E-mean)**2+second))-shift*shift)
            dm=max(abs(raw['m'][:,:,0].flatten()*h/t-shift))
            ds=np.max(abs(np.sqrt(raw['m'][:,:,1])*h/t-np.sqrt(second)))
            assert max(dm,ds)<1e-9
            put([name,active,mean+shift,sigma,dm,ds])
    f.close()
if __name__=='__main__':
    f,w=ring.sheet('dense','kind L xy error history_residual energy_range variance_range bin_average last_bin distant')
    for m in ['cayley','local','bound']:
        for i in [0,1,2,3]:w(dense(512,.04,m,i))
    f.close()
    refinements();geometry();archive();energies()
    for file in ['dense','refine']:
        a=np.genfromtxt(file+'.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
        print(file,len(a),max(a['error']) if file=='dense' else [float(max(a[t])) for t in a.dtype.names[2:]])
