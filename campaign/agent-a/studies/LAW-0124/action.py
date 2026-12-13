"""Coherent amplitude, actuator and stake checks."""
from dynamics import *
from collections import defaultdict
V=np.cos(np.pi/5)
def event(D,phase,policy='copy',model='honest'):
    # Sum indistinguishable reference paths before taking probabilities.
    wave=defaultdict(complex)
    for j,b,a,y in product(range(D),(0,1),(1,-1),(1,-1)):
        u=j+1-b;v=D-1-j+b
        sigma={'copy':a,'reverse':-a,'fixed':1,'minus':-1}[policy]
        h=phase*(a*sigma if model=='steer' else 1)
        z=sigma*y*(-1 if model=='misroute' else 1)
        key=(min(u,D-1),int(u==D),min(v,D-1),int(v==D),a,sigma,y,z,y,-y)
        wave[key]+=np.sin((j+1)*np.pi/(D+1))/(2*np.sqrt(D+1))*a**(1-b)*(h*y)**b
    # norm, A, B, A B, actuator B, load, rotor impulse pair, stake, E[L1 | A+]
    r=np.zeros(10)
    for key,w in wave.items():
        assert sum(key[:4])==D
        a,sig,y,z,l,k=key[4:]
        assert l+k==0
        r+=abs(w)**2*np.array([1,a,y,a*y,sig*y,z,l-1,k+1,-z,2*l*int(a==1)])
    close(r[:2],[1,0]);close(r[3]+r[2],r[9]);close(r[5]+r[8]);close(r[6]+r[7])
    return r

def controls():
    refs=[];policies=[]
    for D,d,mult,axis,rival in product((4,3),(1,-1),(1,1j),(1,-1j),('plain','fourth','shared','all')):
        # The shared attack flips the D4 bypass but leaves D3 independent.
        signal=1 if rival=='plain' else d
        ref=d if rival=='all' or (rival=='shared' and D==4) else 1
        z=signal*ref*mult*axis
        r=event(D,z)
        close(r[3],np.cos(np.pi/(D+1))*z.real)
        refs.append(dict(D=D,d=d,quadrature=mult==1j,axis='X' if axis==1 else 'Y',
            rival=rival,contrast=r[3],agreement=(1+r[3])/2,meanLoad=r[5],rotor1GivenPlus=r[9]))
    for rho,pol,model in product((0,.6),('copy','reverse','fixed','minus','random'),('honest','steer','misroute')):
        choices=['fixed','minus'] if pol=='random' else [pol]
        r=sum(np.prod([(1+rho*t[i]*t[i+1])/2 for i in range(3)])/2*
              event(4,np.prod(t),p,model)/len(choices)
              for t in product([1,-1],repeat=4) for p in choices)
        c=V*rho**2;w={'copy':1,'reverse':-1}.get(pol,0)
        close(r[3:6],[c*w if model=='steer' else c,c if model=='steer' else c*w,
             c if model=='steer' else c*w*(-1 if model=='misroute' else 1)])
        policies.append(dict(rho=rho,policy=pol,model=model,Bmean=r[2],AB=r[3],selectorB=r[4],gain=r[5],
           stakeChange=r[8],rotor1givenPlus=r[9],deltaL1givenPlus=r[9]-1,deltaL2givenPlus=1-r[9]))
    table('policy',policies);table('bypass',refs)
    # Controlled transpositions on the total-two stake/load shell.
    for z in (1,-1):
        P=np.eye(3)[[1+z if i==1 else 1 if i==1+z else i for i in range(3)]]
        close(P@P,np.eye(3));close(P[:,1],np.eye(3)[1+z])
    # Candidate and a hidden controlled noncommuting X,Z on an extra degenerate bit.
    # Use H and Z to make order distinguishable even without an external phase.
    H=np.array([[1,1],[1,-1]])/np.sqrt(2);Z=np.diag([1,-1])
    a=np.array([1.,0.]);close((H@Z@a)@(Z@H@a),0)
    print('policy, references and orthogonal order rival',len(policies),len(refs))

def ledgers():
    rows=[]
    c=V*.36
    assert c>.28
    # dephased armed weight in L by pinching on degenerate eigenspaces
    for g in (1,2,F(201,100),F(3,2)):
        m=Modes(pair(g,full=True))
        starts=np.r_[0,np.flatnonzero(np.diff(m.E)>1e-10)+1]
        p=np.sum(np.add.reduceat(m.amplitudes,starts,axis=1)**2,axis=1)
        close(sum(p),1);T=sum(p[128:]);arm=sum(p[1:128:2]);off=sum(p[:128:2])
        for noisy in (0,1):
            f,e,b=(.1,.05,.2) if noisy else (0,0,0)
            a=(1-f)*T*(1-b)
            hit=a*(1+c*(1-2*e)**2)/2
            missing=(1-f)*T*b
            close(f+(1-f)*(off+arm)+missing+a,1)
            rows.append(dict(g=g,noisy=noisy,failed=f,Lblank=(1-f)*off,Larmed=(1-f)*arm,
              missing=missing,correct=hit,incorrect=a-hit,revocationEvents='unobserved',
              physicalGain=(1-f)*T*c,readAgreement=hit/a,
              meanDeposit=(1-f)*sum(t*(j%128).bit_count() for j,t in enumerate(p)),
              chargeUsed=(1-f)*(arm+T)))
    table('ledger',rows)

def support():
    # An explicit source rival. Hidden support signs are degenerate. Separate
    # all proper marginals from the parity that controls the load routing.
    for parity in (-1,1):
        law=[x for x in product((-1,1),repeat=4) if np.prod(x)==parity]
        for j in range(4):assert len(set(x[:j]+x[j+1:] for x in law))==8
        close(sum(event(4,1,model='honest' if np.prod(t)==1 else 'misroute')[5] for t in law)/8,parity*V)
    print('support flag attack: all proper marginals match')
if __name__=='__main__':controls();ledgers();support()
