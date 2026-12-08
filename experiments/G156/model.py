"""First-click instrument on a finite two-body lattice with co-located reference qubits."""
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from scipy.special import jv

Q=np.array([0.,.2,.65,.85,1e-4,-1e-4])
B=-.2
DT=.5
LABELS=('A','B','pair')

def lap(n,j):
    return sparse.diags([-j*np.ones(n-1),2*j*np.ones(n),-j*np.ones(n-1)],[-1,0,1],format='csr')

class System:
    def __init__(self,case,half=72,shalf=3):
        self.case=case
        self.x=np.arange(-half,half+1)
        self.y=np.arange(-shalf,shalf+1)
        self.n,self.m=len(self.x),len(self.y)
        left=sparse.eye(self.n,format='csr')
        support=sparse.eye(self.m,format='csr')
        internal=sparse.eye(2,format='csr')
        self.kc=sparse.kron(lap(self.n,1),sparse.eye(self.m*2),format='csr')
        self.ks=sparse.kron(left,sparse.kron(lap(self.m,.3),internal),format='csr')
        chan=np.tile([0.,1.],self.n*self.m)
        self.ec=.16*(1-chan)
        self.es=.28*chan
        same=(self.x[:,None]==self.y[None,:]).ravel().astype(float)
        self.mask=np.repeat(same,2)
        v=np.array([[.35,case['g']],[case['g'],-.15]])*(not case['transparent'])
        self.v=sparse.kron(sparse.diags(same),v,format='csr')
        self.eta=case['eta']*(not case['transparent'])
        self.h0=self.kc+self.ks+self.v+sparse.diags(self.ec+self.es)
        self.tag=self.mask[:,None]*self.eta*Q
        # [-2,9] encloses each rotating-frame spectrum by row sums, with spare margin.
        self.center=3.5
        self.radius=5.5
        self.hs=(self.h0-self.center*sparse.eye(self.n*self.m*2,format='csr'))/self.radius
        self.hs=self.hs.tocsr()
        self.bs=self.tag/self.radius
        order=np.arange(20)
        self.coeff=np.exp(-1j*self.center*DT)*jv(order,self.radius*DT)*(-1j)**order
        self.coeff[1:]*=2

    def propagate(self,psi):
        def apply(z):
            return self.hs @ z+self.bs*z
        previous,current=psi,apply(psi)
        result=self.coeff[0]*previous+self.coeff[1]*current
        for factor in self.coeff[2:]:
            previous,current=current,2*apply(current)-previous
            result+=factor*current
        return result*np.exp(-1j*B*Q*DT)

    def energies(self,z):
        z=z[:,:4]
        def average(operator_z):
            return np.vdot(z,operator_z).real/4
        return np.array([average(self.kc@z),average(self.ks@z),average(self.ec[:,None]*z),
                         average(self.es[:,None]*z),average(self.v@z+self.tag[:,:4]*z),
                         average(.8*Q[:4]*z),average((.85-Q[:4])*z)])

    def total(self,z):
        z=z[:,:4]
        return np.vdot(z,self.h0@z+(self.tag[:,:4]+B*Q[:4]+.85)*z).real/4

    def pad(self,position,direction):
        offset=self.x-position
        mode=np.zeros(self.n,dtype=complex)
        width=abs(offset)<=2
        mode[width]=np.sin(np.pi*(offset[width]+3)/6)*np.exp(1j*direction*np.pi/2*offset[width])
        return mode/np.linalg.norm(mode)

def verify():
    toy=System(dict(g=.7,eta=.4,transparent=False),half=3,shalf=1)
    size=toy.h0.shape[0]
    inputs=np.eye(size,dtype=complex)[:,::max(1,size//6)][:,:6].copy()
    predicted=toy.propagate(inputs)
    errors=[]
    for idx,q in enumerate(Q):
        matrix=toy.h0.toarray()+np.diag(toy.tag[:,idx]+B*q)
        errors.append(np.max(abs(predicted[:,idx]-expm(-1j*DT*matrix)@inputs[:,idx])))
    return max(errors)

def overlaps(amps):
    # amps shape support-internal by 6 clock partitions; only first four are physical ensemble.
    return amps[:,:4].T @ amps[:,:4].conj() /4

def fringe(gram):
    tr=gram.trace().real
    return np.array([2*(gram[1,0]+gram[3,2])/tr,2*(gram[2,0]+gram[3,1])/tr,
                     2*gram[2,1]/(gram[2,2]+gram[1,1])])

def simulate(case,half=72):
    s=System(case,half=half)
    home=s.pad(-case['d'],-1)
    far=s.pad(case['d'],1)
    emission=s.pad(-case['d'],1)
    init_support=np.sin(np.pi*(np.arange(s.m)+1)/(s.m+1))
    init_support/=np.linalg.norm(init_support)
    initial=(emission[:,None,None]*init_support[None,:,None]*np.array([1.,0.])).reshape(-1,1)
    psi=np.repeat(initial,6,axis=1)
    initial_energy=s.energies(psi)
    components=np.zeros((2,7))
    work=0.
    mass=0.
    full=np.zeros((4,4),complex)
    stripped=full.copy()
    observed=[[],[]]
    dark,cphase=[],[]
    times=DT*np.arange(1,81)
    gaps=np.array([.2,.65,.45])
    reaction=1-np.sqrt(1-case['p'])
    edge_max=0.
    trace_error=0.
    ledgercheck=0.
    bin_table=[]
    for step,time in enumerate(times,1):
        psi=s.propagate(psi)
        before=s.total(psi)
        no=psi.copy().reshape(s.n,-1)
        amps=psi.reshape(s.n,-1)
        by_port=[]
        post_energy=0.
        for idx,mode in enumerate((home,far)):
            projection=mode.conj()@amps
            shape=np.outer(mode,projection)
            click=np.sqrt(case['p'])*shape
            no-=reaction*shape
            z=(np.sqrt(case['p'])*projection).reshape(s.m*2,6)
            gram=overlaps(z)
            prob=gram.trace().real
            state_resolved=np.sum(abs(z[:,:4])**2,axis=0)
            converted=np.mean(np.sum(abs(z[1::2,:4])**2,axis=0))
            by_port.extend([prob,converted])
            observed[idx].append([prob,converted,*state_resolved])
            click_flat=click.reshape(-1,6)
            energies=s.energies(click_flat)
            components[idx]+=energies
            post_energy+=s.total(click_flat)
            ledgercheck=max(ledgercheck,abs(energies.sum()-s.total(click_flat)))
            if idx==0:
                bin_gram=gram.copy()
                full+=gram
                phases=np.exp(1j*B*time*Q[:4])
                stripped+=phases[:,None]*gram*phases.conj()[None,:]
                # Remove homogeneous phases only from the synthetic weak clock. Direct full
                # fringes above use the locally observable Bell-pair coherence without correction.
                derivative=(z[:,4]*np.exp(1j*B*time*Q[4])-z[:,5]*np.exp(1j*B*time*Q[5]))/(2e-4)
                weight=state_resolved[0]
                dark.append(weight)
                cphase.append(-np.vdot(z[:,0],derivative).imag/weight if weight>1e-20 else 0.)
        psi=no.reshape(-1,6)
        work+=post_energy+s.total(psi)-before
        mass+=by_port[0]+by_port[2]
        remaining=np.sum(abs(psi[:,:4])**2)/4
        trace_error=max(trace_error,abs(1-mass-remaining))
        edge=abs(psi.reshape(s.n,s.m,2,6)[[0,-1],:,:,:4])**2
        edge_max=max(edge_max,edge.sum()/4)
        local_fringe=fringe(bin_gram) if np.min(np.diag(bin_gram).real)>1e-30 else np.zeros(3,complex)
        pair_bin_weight=(bin_gram[1,1]+bin_gram[2,2]).real
        components_bin=[part for value in local_fringe for part in (value.real,value.imag)]
        bin_table.append([step,time,*by_port,remaining,dark[-1],cphase[-1],pair_bin_weight,*components_bin])
    end_energy=s.energies(psi)
    delta=components.sum(axis=0)+end_energy-initial_energy
    ledgercheck=max(ledgercheck,abs(end_energy.sum()-s.total(psi)),abs(initial_energy.sum()-s.total(np.repeat(initial,6,axis=1))))
    observed=np.array(observed)
    dark=np.array(dark)
    tau=np.array(cphase)
    weights=dark/dark.sum()
    full_pred=np.exp(-1j*np.outer(gaps,B*times+tau))@weights
    contact_pred=np.exp(-1j*np.outer(gaps,tau))@weights
    fixed=np.exp(-1j*gaps*np.sum(weights*(B*times+tau)))
    full_read=fringe(full)
    contact_read=fringe(stripped)
    raw=dict(case)
    for idx,side in enumerate(('home','bypass')):
        events=observed[idx]
        summed=events.sum(axis=0)
        raw[side+'_yield']=summed[0]
        raw[side+'_converted']=summed[1]
        raw[side+'_mean_t']=times@events[:,0]/summed[0]
        raw[side+'_converted_mean_t']=(times@events[:,1]/summed[1]) if summed[1]>1e-15 else -1.
        for j,state in enumerate(('00','10','01','11')):
            raw[side+'_R'+state]=summed[j+2]
        raw[side+'_span']=np.ptp(summed[2:])
    raw.update(survivor=remaining,home_misses=1-raw['home_yield'],
               stored_survivor=end_energy[3]/.28,dark_mean_t=weights@times,dark_mean_exposure=weights@tau,
               mean_contact_abs=weights@abs(tau),trace_error=trace_error,edge_max=edge_max,
               detector_work=work,total_energy_delta=sum(delta),energy_error=sum(delta)-work,component_check=ledgercheck)
    survive_q=np.sum(abs(psi[:,:4])**2,axis=0)
    raw['survivor_span']=np.ptp(survive_q)
    raw['B_home_excited']=(raw['home_R01']+raw['home_R11'])/(4*raw['home_yield'])
    raw['B_global_excited']=(raw['home_R01']+raw['home_R11']+raw['bypass_R01']+raw['bypass_R11']+survive_q[2]+survive_q[3])/4
    for j,key in enumerate(LABELS):
        for name,z in [('full',full_read[j]),('forecast',full_pred[j]),('excess',contact_read[j]),('excess_forecast',contact_pred[j])]:
            raw[name+'_real_'+key]=z.real
            raw[name+'_imag_'+key]=z.imag
        raw['full_error_'+key]=abs(full_read[j]-full_pred[j])
        raw['excess_error_'+key]=abs(contact_read[j]-contact_pred[j])
        raw['fixed_error_'+key]=abs(full_read[j]-fixed[j])
    for i,k in enumerate(('carrier','support','controller','store','contact','travel_clock','home_clock')):
        raw['delta_'+k]=delta[i]
    return raw,bin_table
