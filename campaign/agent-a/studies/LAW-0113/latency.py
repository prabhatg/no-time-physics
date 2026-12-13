"""Exact integer finite-message bounds and simultaneous material record diagnostics."""
from bus import *
from fractions import Fraction
def gram(W):
    return np.array([[comb(2*L,L+i-j) if abs(i-j)<=L else 0 for i in range(W)] for j in range(W)],object)
def certify(W):
    G=gram(W)
    d=4**L
    z=np.ones(W,dtype=object)
    for step in range(1,150):
        y=G@z
        if all(10*t<9*d*v for t,v in zip(y,z)) or all(10*t>9*d*v for t,v in zip(y,z)):
            ratios=[Fraction(t,d*v) for t,v in zip(y,z)]
            return step,z,min(ratios),max(ratios)
        z=y
    raise AssertionError('no separation')
def threshold():
    f,w0=table('capacity','W steps lower upper sine optimum adjacent fringe')
    lo=1;hi=100
    while hi-lo>1:
        c=(hi+lo)//2
        _,_,a,_=certify(c)
        if a>Fraction(9,10):hi=c
        else:lo=c
    assert hi>33 and hi<=100
    proofs=[]
    for W in sorted(set([1,9,33,lo,hi,65,100])):
        n,z,a,b=certify(W)
        if W in (33,lo,hi):
            proofs.append((W,n))
        M=np.array(gram(W)/4**L,float)
        y,V=np.linalg.eigh(M);p=abs(V[:,-1])
        sine=prepare_bus(W,W)
        assert float(a)-1e-12<=y[-1]<=float(b)+1e-12
        w0([W,n,float(a),float(b),sine@M@sine,y[-1],p[1:]@p[:-1],abs((p*p)@np.exp(1j*th*np.arange(W)))])
        if W==hi:best=p
    print('witness sizes and iteration counts',proofs)
    f.close()
    return best
def phases(t):
    v,u=mu
    return U[0]*np.exp(-1j*(H(v+delta[0]*m,u)-H(v,u))*t/h),U[0]*np.exp(-1j*(H(v,u+delta[1]*m)-H(v,u))*t/h)
def tests():
    best=threshold()
    file,save=table('latency','label width stage time both inner outer localInner localOuter idealPair overlap')
    S=history(128,'coherent')[0][:,0]
    # Sign effect in the energy basis. The probabilities filter over quantum shell energies.
    F=(U.T*S)@U
    for label,en in [('copy',np.ones(1)),('sine33',prepare_bus(33,33)),('optimal',best),
                     ('sine129',prepare_bus(129,129)),('sine513',prepare_bus(513,513))]:
        W=len(en);dim=W+L
        z=np.arange(dim);k=np.arange(L+1);center=(W-1)/2
        packet=np.pad(en,(0,L))
        shifted=packet[(z[None,:]-k[:,None])%dim]
        modes=[('early',7.55,0.),('arrival',L0,0.),('visit',L0+dwell,1.),
            ('back',2*L0+dwell,1.)]
        if W!=1:modes.extend([('revisit',3*L0+dwell,1.),('done',3*L0+2*dwell,0.)])
        for stage,t,sc in modes:
            a,b0=phases(t)
            clean=a[:,None]*b0[None,:]
            ideal=clean*np.exp(1j*phi[:,None]*m)
            target=abs(U@ideal@U.T)**2
            ia=np.vdot(a,F@a).real;ib=np.vdot(b0,F@b0).real
            if stage in ('early','arrival','visit'):
                # Conditional product states, indexed by messenger position.
                A0=a[:,None]*np.exp(1j*sc*phi[:,None]*(z-center-L/2))
                B0=b0[:,None]*shifted
                pA=((A0.conj()*(F@A0)).sum(axis=0)).real
                pB=((B0.conj()*(F@B0)).sum(axis=0)).real
                pair=pA@pB
                inner=pA@(abs(B0)**2).sum(axis=0);outer=pB.sum()
                # Squared norm of projection on the target clock state, tracing the message.
                overlap=np.sum(abs(((ideal.conj()@B0)*A0).sum(axis=0))**2)
                if sc==0:assert abs(ia-inner)<1e-11
            else:
                # Interior row phases conditioned on unshifted z. B marginal already restored.
                Bmap=ideal@F@ideal.conj().T
                diag=np.exp(1j*sc*phi[:,None]*(np.arange(W)-center))
                fac=(diag*(en*en))@diag.conj().T
                inner=np.sum(F*(ideal@ideal.conj().T)*fac).real
                outer=np.trace(Bmap).real
                pair=np.sum(F*Bmap*fac).real
                overlap=np.sum(w[:,None]*w[None,:]*fac).real
                if stage=='done' or W==1:
                    assert abs(pair-S@target@S)<1e-11 and abs(overlap-1)<1e-10
            assert max(0,inner+outer-1)-1e-9<=pair<=min(inner,outer)+1e-9
            save([label,W,stage,t,pair,inner,outer,ia,ib,S@target@S,overlap])
            if stage in ('early','done') or (W==1 and stage=='back'):print(label,stage,t,pair,inner,outer,overlap)
    file.close()
if __name__=='__main__':tests()
