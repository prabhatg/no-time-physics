"""Finite thermal exchange with two clock qubits. Predict or run hidden apparatus."""
import csv,itertools,json,math,sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve_sylvester
P=json.loads(Path('protocol.json').read_text())
CAL=json.loads(Path('calibration.json').read_text())
SS=list(itertools.product((0,1),repeat=4))
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
ZA=np.array([1,1,-1,-1]);ZB=np.array([1,-1,1,-1])
A=np.kron(X,I);B=np.kron(I,Y);AXBX=np.kron(X,X)
def source(which):
    patterns={'adjacent':['1100','0011'],'alternating':['1010','0101'],'outer':['1001','0110'],
              'all':[''.join(map(str,s)) for s in SS if sum(s)==2],'pinned':['1100'],'blank':['0000']}
    return [tuple(map(int,w)) for w in patterns[which]]
def spin(name):
    v={'x':[1,1],'y':[1,1j],'mx':[1,-1],'up':[1,0]}[name]
    a=np.array(v,dtype=complex);return a/np.linalg.norm(a)
def initial(c):
    v=np.kron(spin(c['A']),spin(c['B']));return np.outer(v,v.conj())
def adj(s):
    for k,(l,r) in enumerate(zip(s,s[1:])):
        if l!=r:
            new=list(s);new[k],new[k+1]=r,l
            yield tuple(new),k,l-r
def hardware_edges():
    # Apply physical raising/lowering maps on labeled source bits.
    lower=np.array([[0,1],[0,0]])
    def tensor(ops):
        u=ops[0]
        for v in ops[1:]:u=np.kron(u,v)
        return u
    out={s:[] for s in SS}
    for k in range(3):
        ops=[I]*4;ops[k]=lower;ops[k+1]=lower.T;hop=tensor(ops)
        for op,sg in ((hop,1),(hop.T,-1)):
            for a,b in zip(*np.nonzero(op)):out[SS[b]].append((SS[a],k,sg))
    return out
HW=hardware_edges()
def stop(c,index,k,sg,level):
    index+=int(k==1 and sg==c['word'][index])
    if index==len(c['word']):return index,'return'
    if level+1>=c['budget']:return index,'exhaust'
    return index,''
def L(c,s,hardware):
    if hardware:
        # Solve three internal force balances using spring equilibrium matrix.
        rest=np.array([1+.18*int(x!=y) for x,y in zip(s,s[1:])])
        stiff=np.array([2.1+.55*(x+y) for x,y in zip(s,s[1:])])
        V=np.array([[1.,0.,0.],[-1.,1.,0.],[0.,-1.,1.]])
        ext=np.array([0.,0.,c['load']])
        return np.linalg.solve(V.T@np.diag(stiff)@V,ext+V.T@(stiff*rest))[-1]
    return sum(CAL['rest'][str(x+y)]+c['load']*CAL['compliance'][str(x+y)] for x,y in zip(s,s[1:]))
def init_result():
    return {'rho':np.zeros((4,4),complex),'mass':np.zeros(3),'span':0.,'heat':0.,'cz':0.,'sites':np.zeros((2,2)),'ptr':0.,'joint':0.,'occ':0.}
def add(out,r,sp,c,s0,s,hardware):
    p=np.trace(r).real; ps=np.trace(sp).real
    out['rho']+=r;out['mass'][0]+=p;out['span']+=p*L(c,s,hardware)
    out['heat']+=p*(sum(s0[:2])-sum(s[:2]))
    out['cz']+=(s[-1]-.5)*np.sum(r.diagonal()*ZA).real
    out['sites'][s[0],s[3]]+=p
    out['ptr']+=ps;out['joint']+=ps*s[-1];out['occ']+=p*s[-1]
def scoring(a):
    m=P['metric'];r=a['rho'];p=a['mass'][0]
    if m=='Ax':return np.trace(A@r).real
    if m=='By':return np.trace(B@r).real
    if m=='split':return np.trace((A-np.kron(I,X))@r).real
    if m=='XX':return np.trace(AXBX@r).real
    if m=='entanglement':
        pt=r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        return sum(max(0.,-v) for v in np.linalg.eigvalsh(pt))
    if m=='mutual':
        if not p:return 0.
        q=a['sites']/p;left=q.sum(axis=1);right=q.sum(axis=0)
        return p*sum(x*math.log(x/(left[i]*right[j])) for (i,j),x in np.ndenumerate(q) if x>0)
    if m=='tagcov':return a['joint']-a['ptr']*a['occ']/p if p else 0.
    return a[m]
def kernels(c,s,rival,hw):
    vals=[]
    for new,k,sg in (HW[s] if hw else adj(s)):
        neigh=sum(s[i] for i in range(4) if i not in (k,k+1))
        # Spectator sensitivity distinguishes the left and right source cells.
        outside=s[3] if k<2 else s[0]
        a=c['ca']*[.46,.32,-.18][k]*(1+.30*outside)
        b=c['cb']*[-.20,.36,.43][k]*(1+.25*(neigh-outside))
        if hw:
            R=[]
            for ai,bi in zip(ZA,ZB):
                first=math.exp(a*ai);second=math.exp(b*bi)
                R.append(c['scale']*([1.1,.84,1.24][k])*(.80 if outside else 1.)*first*second)
            rate=np.array(R)
        else:
            # Independently calibrated single-clock transmission on each bond;
            # branch orientation changes the barrier while conserving clock energy.
            rA=np.exp(a*ZA);rB=np.exp(b*ZB)
            joint=(rA+rB-1) if P['batch']==191 and rival else rA*rB
            rate=c['scale']*CAL['bond_k'][k]*(CAL['spectator_transmission'] if outside else 1.)*joint
        phase=.5*sg*(ZA*[.16,-.21,.27][k]+ZB*[-.13,.28,.19][k])
        vals.append((new,k,sg,rate,np.exp(-1j*phase)))
    return vals
def forecast(c,rival=False):
    raw=source('all' if rival and P['batch']==192 and c['source'] in ('adjacent','alternating','outer') else c['source'])
    # Control: the one-release calibration on a known preparation is exempt
    # from single-site reconstruction only for uniform or explicitly pinned controls.
    initialR=initial(c)/len(raw);out=init_result()
    energy=.5*(c['oa']*ZA+c['ob']*ZB)
    theta=c['tag']*(1+.6*ZA-.35*ZB);diff=theta[:,None]-theta[None,:];ss=theta[:,None]+theta[None,:]
    for s0 in raw:
        dp={(s0,0,0,0):initialR}
        for level in range(c['budget']):
            nxt={}
            for (s,n,net,contacts),rho in dp.items():
                events=kernels(c,s,rival,False);total=sum((r for _,_,_,r,_ in events),np.zeros(4))
                dwell=rho/(c['watch']+.5*(total[:,None]+total[None,:])+1j*(energy[:,None]-energy[None,:]))
                out['mass'][1]+=c['watch']*np.trace(dwell).real
                for sn,k,sg,rate,ph in events:
                    v=np.sqrt(rate)*ph; rr=dwell*(v[:,None]*v[None,:].conj())
                    nn,status=stop(c,n,k,sg,level);dn=net+sg*(k==1);nc=contacts+(k==1)
                    if status=='return':
                        if P['batch']==193 and rival:
                            factor=np.cos(diff)**nc;parity=np.cos(ss)**nc
                        else:factor=np.cos(dn*diff);parity=np.cos(dn*ss)
                        add(out,rr*factor,rr*parity,c,s0,sn,False)
                    elif status=='exhaust':out['mass'][2]+=np.trace(rr).real
                    else:
                        key=(sn,nn,dn,nc);nxt[key]=nxt.get(key,0)+rr
            dp=nxt
    return scoring(out),*out['mass']
def instrument(c):
    # Full clock state and a finite two-dimensional memory evolve by CP jumps.
    # The no-event propagator's integral solves a continuous Lyapunov equation.
    raw=source(c['source']);out=init_result(); tag_on=P['batch']==193
    dimensions=8 if tag_on else 4
    init=initial(c)/len(raw)
    if tag_on:init=np.kron(init,np.diag([1.,0.]))
    ham=.5*(c['oa']*np.kron(Z,I)+c['ob']*np.kron(I,Z))
    if tag_on:ham=np.kron(ham,I)
    cache={}
    for s0 in raw:
        dp={(s0,0):init}
        for level in range(c['budget']):
            nxt={}
            for (s,state),rho in dp.items():
                if s not in cache:
                    event=[]
                    for sn,k,sg,rate,ph in kernels(c,s,False,True):
                        if tag_on:
                            u=np.zeros((8,8),complex)
                            for i,(ai,bi) in enumerate(zip(ZA,ZB)):
                                th=sg*c['tag']*(1+.6*ai-.35*bi)*(k==1)
                                rot=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
                                u[2*i:2*i+2,2*i:2*i+2]=ph[i]*math.sqrt(rate[i])*rot
                        else:u=np.diag(np.sqrt(rate)*ph)
                        event.append((sn,k,sg,u))
                    loss=c['watch']*np.eye(dimensions)+sum((u.conj().T@u for _,_,_,u in event),np.zeros((dimensions,dimensions)))
                    cache[s]=event,-1j*ham-.5*loss
                events,eff=cache[s];dwell=solve_sylvester(eff,eff.conj().T,-rho)
                out['mass'][1]+=c['watch']*np.trace(dwell).real
                for sn,k,sg,jump in events:
                    rr=jump@dwell@jump.conj().T;nn,status=stop(c,state,k,sg,level)
                    if status=='return':
                        if tag_on:
                            spinR=rr[::2,::2]+rr[1::2,1::2];odd=rr[::2,::2]-rr[1::2,1::2]
                        else:spinR=odd=rr
                        add(out,spinR,odd,c,s0,sn,True)
                    elif status=='exhaust':out['mass'][2]+=np.trace(rr).real
                    else:
                        ky=(sn,nn);nxt[ky]=nxt.get(ky,0)+rr
            dp=nxt
    return scoring(out),*out['mass']
if __name__=='__main__':
    pre=sys.argv[1]=='freeze'
    with open('forecast.csv' if pre else 'readings.csv','w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['case','candidate','rival'] if pre else ['case','observed','returned','missed','exhausted'])
        for c in P['cases']:
            if pre:wr.writerow([c['name'],forecast(c)[0],forecast(c,True)[0]])
            else:wr.writerow([c['name'],*instrument(c)])
