"""Independent expanded contacts, gauge-sector labels and resource checks."""
from field import *
from itertools import product
from scipy.linalg import expm
def network(L=8,k=1/16,mode='plain',B=1):
    p,b,a,h,N=dims(L)
    # Split both contacts into actual intermediate charge states.
    slots=[(i,r) for i in range(N) for r in range(2 if min(i,N-1-i)==p+1 else 1)]
    dim=2 if mode in ('record','free') else 1
    I=np.eye(dim);X=np.eye(2)[::-1]
    H=np.zeros((dim*len(slots),)*2)
    V=[];W=[];charge=[];field=[];arm=[];bare=[]
    for j,(i,r) in enumerate(slots):
        u=min(i,N-1-i)
        x=min(max(u-b,0),L)
        w=int(u>p);d=int(u>=b)
        R,F=((1,1) if u<=p else ((r,1-r) if u==p+1 else (0,0)))
        assert R+F+w+d==2
        for z in range(dim):
            E=-2*B*(np.arange(L)<x).astype(int)
            dens=np.zeros(L+1,int)
            dens[0]-=B*(w+d);dens[x]+=B*(w+d)
            assert np.array_equal(np.diff(np.r_[0,E,0]),dens)
            valid=a<i<=a+h
            if valid:
                assert x==L and w==d==1 and int(E@E)==4*L
            V.append(valid)
            W.append(w and not (mode=='free' and z))
            charge.append(dens);field.append(E);arm.append((i,r));bare.append(R+F+w+d)
            H[dim*j+z,dim*j+z]=k*(E@E)+.5*(i==b and mode=='offset')
        if mode=='free' and w:
            H[2*j,2*j+1]=H[2*j+1,2*j]=-.25
        for n in range(max(0,j-2),j):
            prev,path=slots[n]
            if i!=prev+1:continue
            if mode=='lock' and i==a+h+1:continue
            g=1/sqrt(2) if prev in (p,p+1,N-2-p,N-3-p) else 1
            op=I
            if i==b and path==1:
                if mode=='phase':g=-g
                if mode=='record':op=X
            H[j*dim:(j+1)*dim,n*dim:(n+1)*dim]=-g*op
            H[n*dim:(n+1)*dim,j*dim:(j+1)*dim]=-g*op.T
    # Check local charge change on every nonzero edge.
    E=np.array(field);Q=np.array(charge)
    for y,x in zip(*np.nonzero(H)):
        assert sum(E[y]!=E[x])<=1
        assert np.array_equal(np.diff(np.r_[0,E[y]-E[x],0]),Q[y]-Q[x])
    return H,np.array(V),np.array(W,dtype=bool),np.array(arm)

def pinch(e,v,tol):
    idx=np.r_[0,1+np.flatnonzero(np.diff(e)>tol)]
    return np.sum(np.add.reduceat(v*v[0],idx,axis=1)**2,axis=1)
def contacts():
    rows=[];evo=[]
    for mode in ('plain','phase','record','offset','free','lock'):
        H,V,W,arm=network(mode=mode)
        e,v=eigh(H,driver='evd')
        w=pinch(e,v,1e-11);alt=pinch(e,v,1e-9)
        check(w.sum(),1)
        delta=abs(w[V].sum()-alt[V].sum())
        rows.append(dict(mode=mode,size=len(H),F=w[V].sum(),wrongW=w[V&~W].sum(),
                     gap=min(np.diff(e)),spread=delta))
        for tau in (0,24,48,96,192):
            state=v@(np.exp(-1j*tau*e)*v[0])
            prob=abs(state)**2
            check(v@(np.exp(-1j*tau*e)*(v.T@state.conj())),np.eye(len(e))[0])
            if tau==48:check(state,expm(-1j*tau*H)[:,0])
            if mode=='record':
                # The X-odd component cannot cross the entrance diamond.
                check(state[V].reshape(-1,2)[:,0],state[V].reshape(-1,2)[:,1])
            evo.append(dict(mode=mode,tau=tau,F=prob[V].sum(),wrongW=prob[V&~W].sum()))
    check(rows[0]['F'],.28234353330263456,1e-7)
    check(rows[1]['F'],0);check(rows[2]['F'],rows[0]['F']/2,1e-7)
    assert rows[4]['wrongW']>0
    for i in range(5):check(evo[10+i]['F'],evo[i]['F']/2)
    save('contacts',rows);save('reversal',evo)
    print('contact sensitivity',max(x['spread'] for x in rows))
    check(network(B=-1)[0],network(B=1)[0])

def verdict():
    # B is set by unitary ladder at a receiver station. For fixed A,B the
    # local equality test toggles verdict at entry and clears it at release.
    H,V,W,arm=network()
    for A,B in product((-1,1),repeat=2):
        U=np.eye(2*len(V))
        if A==B:
            for i in np.where(V)[0]:U[2*i:2*i+2,2*i:2*i+2]=np.eye(2)[::-1]
        H2=U@np.kron(H,np.eye(2))@U.T
        e,v=eigh(H2,driver='evd')
        for tau in (24,48,96):
            x=(v@(np.exp(-1j*tau*e)*v[0])).reshape(-1,2)
            check(x[V,int(A!=B)],0);check(x[~V,1],0)
            check(x[V&~W],0) if np.any(V&~W) else None
    print('local verdict and inverse pass')

def forecast():
    rows=[]
    # Coherent two-ladder amplitudes with overflow retained, one shared signal.
    for word in product((1,-1),repeat=4):
        P=.5*np.prod([(1+.6*x*y)/2 for x,y in zip(word,word[1:])])
        z=int(np.prod(word))
        for A,B in product((1,-1),repeat=2):
            amps={}
            for j,t in product(range(4),(0,1)):
                x,y=j+1-t,3-j+t
                key=(min(x,3),x==4,min(y,3),y==4)
                amps[key]=amps.get(key,0)+np.sin((j+1)*pi/5)*A**(1-t)*(B*z)**t/(2*sqrt(5))
            u=sum(abs(r)**2 for r in amps.values())
            check(u,(1+A*B*z*cos(pi/5))/4)
            rows.append((A,B,z,P*u))
    check(sum(x[3] for x in rows),1)
    data=[]
    for case in ('ideal','half','tag','sign'):
        f=lambda B,z:{'ideal':1,'half':.5,'tag':9/34 if z==1 else 1,'sign':1 if B==1 else 0}[case]
        p=sum(w*f(b,z) for a,b,z,w in rows)
        copy=sum(w*f(b,z)*(a==b) for a,b,z,w in rows)/p
        pos=sum(w*f(b,z)*(b==1) for a,b,z,w in rows)/p
        data.append(dict(case=case,validFactor=p,copy=copy,reverse=1-copy,blind=max(pos,1-pos),
             plusTag=sum(w*f(b,z)*(z==1) for a,b,z,w in rows)/p))
    save('selector',data);print(data)
    ck=(1+.36*cos(pi/5))/2
    check(data[0]['copy'],ck);check(data[2]['copy'],(1-.28*cos(pi/5))/2)
    with open('spectra.csv') as file:spec=list(csv.DictReader(file))
    ledger=[]
    for r in spec:
        if int(r['L'])!=8:continue
        for noise in (0,1):
            l,b,e=(.1,.2,.05) if noise else (0,0,0)
            F=float(r['rawF']);v=(1-l)*F
            a=[l,(1-l)*(1-F),b*v,(1-b)*v*ck*(1-e),(1-b)*v*(1-ck)*(1-e),
               (1-b)*v*(1-ck)*e,(1-b)*v*ck*e]
            check(sum(a),1)
            ledger.append(dict(k=r['k'],noisy=noise,**dict(zip('noLaunch unresolved loss correct wrong falseMatch falseMiss'.split(),a))))
    save('ledger',ledger)
def physics():
    rows=[]
    for m in range(1,9):
        costs=[sum(x*x for x in v) for v in product(range(3),repeat=m) if sum(v)==2]
        assert min(costs)==(4 if m==1 else 2)
        rows.append(dict(width=m,integer=min(costs),real=4/m))
    save('paths',rows)
    screen=[]
    for x in [0,.5,2/3,1,2,3,8]:
        U=[x*(2-m)**2+2*m for m in range(3)]
        screen.append(dict(kLoverMass=x,bare=U[0],one=U[1],two=U[2],best=min(U)))
    save('screen',screen)
    signs=[]
    for b,hand,charge,ratio in product((-1,1),(-1,1),(-1,1),(1,2,3)):
        y=b*hand*(1-ratio**-3)
        signs.append(dict(B=b,hand=hand,charge=charge,ratio=ratio,flux=-2*b,
            work=b*hand,reaction=-b*hand,magnetic=charge*y,frame=y))
    save('signs',signs)
    # Explicit local swap equivalence with identical hidden store.
    S=np.eye(3)[[0,2,1]];density=np.diag([0,1,1])
    check(S@density,density@S)
    A=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])
    C=S@A@S
    check(S@A,C@S);check(S[:,0],[1,0,0])
    # Two simultaneous requests for the same vacancy, one excitation.
    e,V=eigh(np.array([[0.,0.,-1.],[0.,0.,-1.],[-1.,-1.,0.]]))
    check(e,[-sqrt(2),0,sqrt(2)])
    check(pinch(e,V,1e-10)[2],.25)
    print('hidden swap, fields, charge routes and two incident modes pass')
if __name__=='__main__':contacts();verdict();forecast();physics()
