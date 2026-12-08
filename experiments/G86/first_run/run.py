"""One joint Hamiltonian for a writer, commit contact, receiver and reflector."""
import csv
from itertools import product
from math import pi
import numpy as np
from scipy.sparse import block_diag, csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv
import g84_model as g84

X=np.arange(-360,341)
PITCH=.1
STATES=[g84.INDEX[(w,0)] for w in ("","R","F")]
CHANNELS=(2*np.array(STATES)[:,None]+np.arange(2)).ravel()
BASE=g84.potentials("locked")
OFF=g84.potentials("dark")
LATCH=np.hanning(11)[1:-1]
LATCH*=pi/LATCH.sum()
N=len(X)
PTS=6

def save(name,headers,rows):
    with open(name+".csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(headers.split());w.writerows(rows)

def assembly(L,V,armed=True,writer=True):
    potential=np.tile(np.diag([0.,.24]*3),(N,1,1))
    material=(BASE if writer else OFF)[:,CHANNELS][:,:,CHANNELS]
    potential[(X>=0)&(X<40)]=material
    potential[X==62]+=V*np.eye(PTS)
    onsite=kron(block_diag(list(potential),format="csr"),eye(L+1),format="csr")
    rail=diags([-1.,-1.],[-1,1],shape=(N,N),format="csr")
    hopping=kron(rail,eye(PTS*(L+1)),format="csr")
    strength=.32*np.r_[0.,np.ones(L-1)]
    token=diags([strength,strength],[-1,1],shape=(L+1,L+1),format="csr")
    internal=kron(eye(N*PTS),token,format="csr")
    idx=np.arange(N*PTS*(L+1)).reshape(N,PTS,L+1)
    l=idx[(X>=48)&(X<=56),2:,0].ravel()
    r=idx[(X>=48)&(X<=56),2:,1].ravel()
    coupling=csr_matrix((np.repeat(LATCH if armed else np.zeros(9),4),(l,r)),shape=onsite.shape)
    H=onsite+hopping+internal+coupling+coupling.T
    assert (H-H.T).nnz==0
    return H,potential

def init(L,k):
    envelope=np.exp(-(X+96.)**2/(4*8**2)+1j*k*X)
    envelope/=np.linalg.norm(envelope)
    arr=np.zeros((N,PTS,L+1),complex)
    arr[:,0,0]=envelope
    return arr.ravel()

def evolving(H,u,t):
    A=-1j*t*H
    return expm_multiply(A,u,traceA=A.diagonal().sum())

def chebyshev(H,u,t):
    # Gershgorin encloses [-R,R]; this is independent of the Krylov exponential.
    radius=float(np.max(np.asarray(abs(H).sum(axis=1)).ravel()))+.01
    z=radius*t
    order=np.arange(int(z+15*np.cbrt(z+1)+32)+1)
    coeff=jv(order,z)*(-1j)**(order%4)
    coeff[1:]*=2
    v,w=u,H@u/radius
    result=coeff[0]*v+coeff[1]*w
    for c in coeff[2:]:
        v,w=w,2*(H@w)/radius-v
        result+=c*w
    return result

def tally(u,L):
    d=abs(u.reshape(N,PTS,L+1))**2
    out=[]
    for name,where in [("reflected",X<=-25),("unresolved",(X>-25)&(X<90)),("transmitted",X>=90)]:
        p=d[where]
        out.append((name,p.sum(),p[:,:,1:].sum(),p[:,:,8:].sum(),p[:,:2,1:].sum()))
    return out

def densities(u,L,potential,armed):
    a=u.reshape(N,PTS,L+1)
    occ=abs(a)**2
    # Spatially resolve carrier, material, and the commit interaction separately.
    carrier=3*occ.sum(axis=(1,2))
    current=-np.sum((a[:-1].conj()*a[1:]).real,axis=(1,2))
    carrier[:-1]+=current
    carrier[1:]+=current
    writer=np.einsum("xiq,xij,xjq->x",a.conj(),potential,a,optimize=False).real
    commit=np.zeros(N)
    mask=(X>=48)&(X<=56)
    if armed:commit[mask]=2*LATCH*np.sum((a[mask,2:,0].conj()*a[mask,2:,1]).real,axis=1)
    pp=occ.sum(axis=(0,1))
    token=.2*pp[1:]
    links=.32*np.sum((a[:,:,1:-1].conj()*a[:,:,2:]).real,axis=(0,1))
    token[:-1]+=links
    token[1:]+=links
    coords=PITCH*X
    return [(coords,carrier),(coords,writer),(coords,commit),
            (np.array([5.2]),np.array([.3*pp[0]+.1*pp[1:].sum()])),
            (5.2+4*np.arange(1,L+1)/L,token)]

def ledger(u,du,v0,L,potential,armed):
    parts=densities(u,L,potential,armed)
    zero=densities(v0,L,potential,armed)
    xp=np.concatenate([x for x,_ in parts]);energy=np.concatenate([e for _,e in parts])
    initial=np.concatenate([e for _,e in zero])
    dip=xp@(energy-initial)
    plus=np.concatenate([e for _,e in densities(u+du,L,potential,armed)])
    minus=np.concatenate([e for _,e in densities(u-du,L,potential,armed)])
    momentum=-.5*xp@(plus-minus)
    mass=100.
    move=-dip/mass
    kinetic=momentum**2/(2*mass)
    assert abs(sum(energy)-sum(initial))<1e-8
    assert abs(dip+mass*move)<1e-12 and kinetic>=0.
    return parts+[(np.array([move]),np.array([mass]))],(sum(energy),dip,move,momentum,kinetic,mass-kinetic)

def heads(parts,side):
    y=side*24.-2
    G=.001
    total=0.;oracle=0.
    for x,e in parts:
        total+=2*G*np.dot(e,(2*y*y-x*x)/(x*x+y*y)**2.5)
        def U(offset):
            return 2*G*np.dot(e,1/np.hypot(x,y+offset))
        def d(h):
            return (U(h)+U(-h)-2*U(0))/h**2
        oracle+=(4*d(.02)-d(.04))/3
    assert abs(total-oracle)<2e-11
    return total,oracle

def barrier_control(k,V):
    diag=np.zeros(N);diag[X==62]=V
    H=diags([-1.,diag,-1.],[-1,0,1],format="csr")
    v=np.exp(-(X+96.)**2/256+1j*k*X);v/=np.linalg.norm(v)
    out=evolving(H,v,180.)
    p=np.sum(abs(out[X<=-25])**2)
    grid=np.linspace(k-.6,k+.6,2001)
    w=np.exp(-128*(grid-k)**2)
    exact=V*V/(V*V+4*np.sin(grid)**2) if V else np.zeros(len(grid))
    expected=np.trapezoid(exact*w,grid)/np.trapezoid(w,grid)
    assert abs(p-expected)<.01
    return p,expected

def main():
    records=[];checks=[];curv=[];led=[];bar=[]
    for k,label in ((np.pi/2,"reference"),(np.pi/2-.22,"held")):
        for L,V,armed,writer in [
            *[(L,V,True,True) for L,V in product((2,14),(0.,2.,8.))],
            (14,8.,False,True),(14,8.,True,False)]:
            H,U=assembly(L,V,armed,writer)
            init_state=init(L,k);E=np.vdot(init_state,H@init_state).real
            trace=-1j*H.diagonal().sum()
            no=-1j*H
            early,late=expm_multiply(no,init_state,start=140,stop=180,num=2,traceA=trace)
            key=(label,L,V,armed,writer)
            for t,state in ((140.,early),(180.,late)):
                norm=np.vdot(state,state).real
                err=np.vdot(state,H@state).real-E
                assert abs(norm-1)<1e-9 and abs(err)<1e-8
                checks.append((*key,t,"norm",norm-1))
                checks.append((*key,t,"energy",err))
                for port,all_p,commit,target,blank in tally(state,L):
                    records.append((*key,t,port,all_p,commit,target,blank))
                    if not armed or not writer:assert commit<1e-10
            if L==14 and V==8 and writer and label=="reference":
                oracle=chebyshev(H,init_state,180.)
                error=np.max(abs(oracle-late))
                assert error<1e-8
                checks.append((*key,180.,"independent_evolution",error))
                area,budget=ledger(late,no@late,init_state,L,U,armed)
                led.append((armed,*budget))
                for side in (-1,1):curv.append((armed,side,*heads(area,side)))
        for V in (0.,2.,8.):
            bar.append((label,V,*barrier_control(k,V)))
    save("records","packet token_sites barrier armed writer gate port probability commit terminal_token commit_blank_writer",records)
    save("checks","packet token_sites barrier armed writer gate test residual",checks)
    save("heads","armed side tide metric_curvature",curv)
    save("ledger","armed energy dipole support_shift support_p support_kinetic support_rest",led)
    save("barrier_check","packet barrier reflected integrated_prediction",bar)
    vals={(label,L):commit for label,L,V,a,w,t,port,_,commit,_,_ in records
          if V==8. and a and w and t==180 and port=="reflected"}
    first=max(vals[label,14] for label in ("reference","held"))
    second=max(vals[label,14]-vals[label,2] for label in ("reference","held"))
    save("frozen_predictions","test score threshold passed",[
        ("long_receiver_false_commits",first,.02,first>.02),
        ("long_exceeds_short",second,0.,second>0.)])
    print("Field, finite energy and independent propagation completed. Frozen comparisons:",first,second)

if __name__=="__main__":
    main()
