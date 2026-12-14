"""Records, rival preparations, source degeneracies and reuse."""
from model import *
from itertools import product
from scipy.sparse import kron,eye,diags
V=cos(pi/5)
def extra():
    # Rebuild the fifth ladder without using the formula for c.
    rows=[]
    for word in product((-1,1),repeat=4):
        w=np.prod([(1+.6*a*b)/2 for a,b in zip(word,word[1:])])/2
        z=int(np.prod(word))
        for a,b in product((-1,1),repeat=2):
            combiner={}
            for j,t in product(range(4),(0,1)):
                x,y=j+1-t,3-j+t
                key=(min(x,3),x==4,min(y,3),y==4)
                amp=sin(pi*(j+1)/5)*a**(1-t)*(z*b)**t/(2*sqrt(5))
                combiner[key]=combiner.get(key,0)+amp
            prob=sum(abs(v)**2 for v in combiner.values())
            ck(prob,(1+a*b*z*V)/4)
            rows.append((a,b,z,w*prob))
    ck(sum(u[3] for u in rows),1)
    return rows
def rivals():
    base=extra();out=[]
    for name in ['nominal','tagControl','matchedLeak','phaseOnly','feedback','swapAfter','direct','full','passive','pointerOnly','steer']:
        vals=np.zeros((2,8))
        for a,b,z,w in base:
            q=.5+b/4
            phase=1.
            mode={'feedback':'feedback','phaseOnly':'phase','swapAfter':'flip'}.get(name,'plain')
            if name in ('tagControl','matchedLeak'):
                u=43/68 if z==1 else 1
                q=u if b==1 else 1-u
                if name=='matchedLeak':phase=np.exp(1j*np.arccos(113/129))
            if name in ('direct','passive'):q=0
            if name=='full':q=1
            if name=='steer':q=.5+a/4
            U=meter(.8,mode).astype(complex);U[2:]*=phase
            s=U@np.kron(T(q)[:,0],[1,0])
            r=np.kron(T(q).T,np.eye(2))@s
            if name=='pointerOnly':
                # Read a separate passive, rotated bit. The real pair stays full/empty.
                s,r=[np.r_[np.sqrt((abs(x.reshape(2,2))**2).sum(axis=0)),0,0] for x in (s,r)]
            for i,h in enumerate([s,r]):
                D,M=np.indices((2,2));p=abs(h.reshape(2,2))**2
                ck(p.sum(),1)
                vals[i]+=w*np.array([np.sum(p*f) for f in (D,M,D==M,2*D-1==a,2*M-1==a,
                    2*D-1==b,2*M-1==b,(2*D-1==b)*(z==1))])
        for i,L in enumerate(('S','R')):
            out.append(dict(case=name,leg=L,**dict(zip('dump meter DM AD AM BD BM BDandZplus'.split(),vals[i]))))
    save('rivals',out)
    for j in (0,1,4,5,8):print(out[j])
    ck(out[0]['AM'],.5+.2*C);ck(out[1]['AD'],.5);ck(out[4]['AM'],.5-.056*V)
    ck(out[5]['dump'],.15);ck(out[7]['dump'],.6);ck(out[9]['dump'],(1-sqrt(.97))/2)
def instruments():
    rows=[]
    for k,q,mode in product((0,.6,.8,1), (0,.25,.5,.75,1),('plain','phase','feedback')):
        u,w=payload(q,k,mode)
        s=u.reshape(2,2);r=w.reshape(2,2)
        v=sqrt(1-k*k)
        ck(sum(s[:,1]**2),.5+k*(q-.5));ck(u@w,sqrt(1-q))
        if mode!='feedback':
            ck(sum(r[1]**2),2*q*(1-q)*(1-(1 if mode=='plain' else -1)*v))
            ck(sum(s[1]**2),q)
        elif q in (.25,.75):ck(sum(r[1]**2),(1-sqrt(1-3*(1-v)**2/16))/2)
        rows.append(dict(q=q,k=k,mode=mode,meter=sum(s[:,1]**2),dumpS=sum(s[1]**2),dumpR=sum(r[1]**2),
            coherenceS=2*s[0]@s[1],crossFactor=u@w))
    save('meters',rows)
    curve=[]
    for k in np.linspace(0,1,101):
        v=sqrt(1-k*k)
        curve.append(dict(k=k,score=.5+C*k/4,qnd=.375*(1-v),opt=(1-sqrt(1-3*(1-v)**2/16))/2))
    save('curve',curve)
def ledger():
    with open('scalar.csv') as f:h=list(csv.DictReader(f))[2]
    F,G=[float(h[v]) for v in ('F','G')]
    rows=[]
    for policy,noise in product((1,0,-1),(0,1)):
        f,e,l,b=(.1,.05,.2,.05) if noise else (0,0,0,0)
        p=majority(4,(1+C*(1-2*e))/2)
        a=(1-f)*p
        # policy affects only the fifth selector. Payout policies remain copy.
        ok=.5+.2*C*policy*(1-2*e)
        row=dict(policy=policy,noisy=noise,failed=f,blocked=(1-f)*(1-p),unreturned=a*(1-F-G))
        for L,z in [('S',F),('R',G)]:
            row.update({L+'correct':a*z*ok*(1-l)*(1-b),L+'wrong':a*z*(1-ok)*(1-l)*(1-b),
               L+'falseMatch':a*z*(1-ok)*(1-l)*b,L+'falseMiss':a*z*ok*(1-l)*b,L+'missing':a*z*l})
        ck(sum(list(row.values())[2:]),1)
        rows.append(row)
    save('ledger',rows)
    print('ideal',rows[0]);print('losses',rows[1])
    # Block the meter gate and allow a fake R receipt in a torque-free graph.
    H,R,S,m=build()
    for r,s in zip(R,S):H[r,s]=H[s,r]=0
    H[S[0],S[1]]=H[S[1],S[0]]=0
    H[R[0],R[1]]=H[R[1],R[0]]=-1
    e,V=eigh(H);w=weights(e,V,1e-9);ck(w[S].sum())
    print('fake receipt',sum(w[R[m:]]),'task',sum(w[S]))
def verdict():
    # Explicit 2240-state port, pointer and record graph at fixed selector and B.
    H,R,S,m=build(q=.75)
    P=eye(2,format='csr');X=csr_matrix([[0,1],[1,0]])
    for prediction in [0,1]:
        # The single crossing edge on either leg flips verdict iff pointer matches.
        A=kron(csr_matrix(H),P,format='lil')
        for leg in (R,S):
            for D in [0,1]:
                a,b=[8*j+4*D+2*prediction for j in leg[m-1:m+1]]
                A[a:a+2,b:b+2]=A[b:b+2,a:a+2]=-X.toarray()
        A=A.tocsr()
        for tau in (48,96):
            x=expm_multiply(-1j*tau*A,np.eye(1,len(H)*2)[0]).reshape(-1,2,2,2)
            for leg in (R,S):
                for bit in [0,1]:
                    ck(x[leg[m:],:,bit,int(bit!=prediction)])
                y=abs(x[leg[m:]])**2
                ck(y[:,:,:,1].sum()/y.sum(),.7 if prediction else .3)
            ck(x[:R[m],:,:,1])
    print('verdict and validity cuts pass')
def reuse():
    rows=[]
    for L,q1,q2 in product(('S','R'),(.25,.75),(.25,.75)):
        h=payload(q1,.8,'plain')[int(L=='R')].reshape(2,2)
        rho=h@h.T
        for decohere in (False,True):
            init=np.diag(rho.diagonal()) if decohere else rho
            dump=(T(q2)@init@T(q2).T)[1,1]
            if L=='S' and not decohere:ck(dump,.60 if q1==q2 else .85)
            rows.append(dict(previous=L,q1=q1,q2=q2,dephase=decohere,dump=dump,pointer=.1+.8*dump))
    save('reuse',rows)
    # Two equivalent incident modes couple to one vacancy. Bright/dark sectors.
    A=np.array([[0.,0.,-1.],[0.,0.,-1.],[-1.,-1.,0.]])
    ck(A@np.array([1,-1,0]),0)
    e,V=eigh(A)
    ck(e,[-sqrt(2),0,sqrt(2)])
    ck(weights(e,V,1e-11)[2],.25)
    print('two-mode bright/dark eigenvalues',e)
def swaps():
    # Connected three-cell one-hole sector in order D empty, F empty, F2 empty.
    flip=np.eye(3)[[0,2,1]];D=np.diag([0,1,1])
    ck(flip@D,D@flip);ck(flip[:,0],[1,0,0])
    for q in (.25,.75):
        A=np.eye(3);A[:2,:2]=T(q)
        B=np.eye(3);B[np.ix_([0,2],[0,2])]=T(q)
        ck(flip@A,B@flip);ck(A[:,0]@D@A[:,0],B[:,0]@D@B[:,0])
        ck(A[1,0]**2,q);ck(B[1,0],0)
        # Swap the pair's degenerate logical coordinate with a spectator tag.
        P=np.eye(4)[[0,2,1,3]]
        ck(P@np.kron(T(q),np.eye(2)),np.kron(np.eye(2),T(q))@P)
    print('hidden source swaps pass')
def fields():
    out=[]
    for h,z,l in product((1,-1),(1,-1),(1,2,3)):
        x=h*(1-l**-3)
        out.append(dict(hand=h,charge=z,radius=l,work=h,reaction=-h,B=z*x,frame=x))
    save('fields',out)
if __name__=='__main__':
    rivals();instruments();ledger();verdict();reuse();swaps();fields()
