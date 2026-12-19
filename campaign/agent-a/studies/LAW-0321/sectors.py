from mobile import *
from scipy.linalg import eigh
from scipy.stats import sem
y=np.loadtxt('mobile.dat')
y=y[(y[:,3]==2)&(y[:,4]==1)]
p=y[:,5]
def metrics(w):
    H=chain(w,split=3)
    e,U=eigh(H,driver='evd')
    X,_,i,j,b,L=links(10)
    d=X@np.repeat(w/3,3)
    D=U.T@(d[:,None]*U);k=20
    a=D[k:,:2]
    R=np.column_stack([a/(e[k:,None]-e[:2]),a])
    z,s,_=np.linalg.svd(R,full_matrices=False)
    assert min(s)>max(s)*1e-11
    V=np.column_stack([U[:,:k],U[:,k:]@z])
    prob=U[:,0]**2
    esc=prob@(1-(V*V).sum(1))
    gap=e[k:]-e[0];u=a[:,0]**2
    sat=u.sum()**2/((gap@u)*((1/gap)@u))
    assert 0<=sat<=1+1e-10
    # Same source on children with zero electric field kinetic drive during the pulse.
    t=U[i,0]*U[j,0]
    attenuation=np.bincount(b,weights=t*np.exp(-(d[i]-d[j])**2))/np.bincount(b,weights=t)
    length=np.sqrt(-np.log(attenuation)).reshape(3,3).sum(1)/np.sqrt(w)
    assert max(abs(length-np.sqrt(w)))<1e-9
    # Opposite switch energy mean uses the same initial thermal state with source labels.
    G=heavy(w,2,1);ee,VV,r,Z=eig(G)
    real=[]
    for arm in range(3):
        Q=np.eye(3)[arm]
        pieces=[]
        for l,h in labels:
            z=np.cumsum(np.eye(4)[l]-np.eye(4)[h])[:-1]
            pieces.append([chain(w,z+g*Q)-chain(w,z) for g in (-1,1)])
        real.append(sum(((VV.T@block_diag(*[pp[t] for pp in pieces])@VV).diagonal()@r) for t in [0,1]))
    assert max(abs(np.array(real)-w))<1e-10
    return [esc,sat,max(abs(length-np.sqrt(w))),*real]
A=np.array([metrics(w) for w in W])
save('measurement.dat',A)
for i in (0,1):
    print('escape or bound fraction neutral and active',fmt([*describe(A[:,i]),*describe(A[:,i],p)]))
base=S0[:,1]*np.sqrt(W).sum(1)*2
for b in [0,1]:
    # Smooth common energy subtraction, fixed once for both source states
    PN=softmax(np.log(P0)+2*b*base)
    PA=softmax(np.log(p)+2*b*base)
    print('subtract',b,'neutral E0/count and lambda slope, dcount',fmt([PN@(base/counts.sum(1)),2*PN@(base/counts.sum(1)),(PA-PN)@counts[:,1]]))
# Source annealing, beta identification and detector controls
print('mean geometric n and proper length/time in Ansatz',fmt([P0@counts[:,1],p@counts[:,1],P0@np.sqrt(W[:,1]),p@np.sqrt(W[:,1])]))
rng=np.random.default_rng(321683)
for j in [0,1]:
    r=y[:,15]*(y[:,16] if j else 1)
    for f in [1,.5]:
        pos=17+4*j+2*int(f==.5)
        event=y[:,pos];background=y[:,pos+1]
        # Independent 10000 pairs of arms per geometry. Random exponential duration per actual tick.
        def draw():
            total=12+rng.negative_binomial(12,f,size=(125,10000)) if f!=1 else np.full((125,10000),12)
            return total,rng.gamma(total)
        A0,B0=draw();A1,B1=draw()
        delta=r[:,None]/counts.sum(1)[:,None]
        direct=np.cos(delta*(A0-A1));rival=np.cos(delta*(B0-B1))
        print('line p means simulations SE',j,f,fmt([p@event,p@background,p@direct.mean(1),p@rival.mean(1),
               np.linalg.norm(p*sem(direct,axis=1)),np.linalg.norm(p*sem(rival,axis=1))]))
# Temperature, externally supplied absolute energy scale, inferred at fixed geometry
g=heavy(W[ref],2,1);e,V,t,z=eig(g)
print('thermal readout beta and rescaled',fmt([np.log(t[0]/t[1])/(e[1]-e[0]),np.log(t[0]/t[1])/(2*(e[1]-e[0]))]))
# Supplementary 3+1 late-universe bookkeeping under common photon mass and dilution assumptions
factor=3.046+8/7*(11/4)**(4/3)
target=.1200/.02237
print('mirror factor, x limit, density benchmark',fmt([factor,((3.33-3.046)/factor)**.25,target]))
for x in [.4,.5]:
    print('mirror x ratio delta_Neff Neff required_asymmetry',fmt([x,80*x**3,factor*x**4,3.046+factor*x**4,target/x**3]))
# Exploratory sensitivity to the hidden thermal factor, separate from the 3+1 bookkeeping.
for x in [1,.4,.5]:
    hidden=logsumexp((-2/x)*E0,axis=1)
    b=prior+S0[:,0]+hidden
    nval=softmax(b)
    aval=softmax(b+y[:,6])
    print('two bath x, neutral count, shift, echo second line, length',
          fmt([x,nval@counts[:,1],(aval-nval)@counts[:,1],aval@y[:,22],aval@np.sqrt(W[:,1])]))
