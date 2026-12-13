"""Coherent registers and an echo with finite support. No continuum gravity assumed."""
from gravitytest import *
L=128;dwell=7.55
m,U,w=distribution(L)
th=theta(dwell)
phi=theta(dwell,m*delta[0])
def prepare_bus(width,dim):
    j=np.arange(width)
    u=np.zeros(dim)
    u[:width]=np.sqrt(2/(width+1))*np.sin(pi*(j+1)/(width+1))
    return u
def bus(width,dim,sgn=1,translate=0):
    k=np.arange(L+1)
    z=np.arange(dim)
    u=np.roll(prepare_bus(width,dim),translate)
    center=(width-1)/2+translate
    written=u[(z[None,:]-k[:,None])%dim]
    gram=written@written.T
    # A pointer ideally focused at the far endpoint has energy weights w.
    endpoint=w@gram@w
    red=np.sqrt(w[:,None]*w[None,:])*gram
    info=entropy(np.maximum(0,np.linalg.eigvalsh(red)))
    var=sgn*th
    afterA=written*np.exp(1j*var*(z-center-L/2))
    inner=np.sum(w[:,None]*written*afterA)
    unshift=np.take_along_axis(afterA,(z[None,:]+k[:,None])%dim,axis=1)
    out=unshift*np.exp(-1j*var*(z-center))
    ideal=u[None,:]*np.exp(1j*var*m)[:,None]
    ov=np.sum(w[:,None]*ideal.conj()*out)
    # Actual energy eigenvalues of both controllers, all 16641 pairs, including nonlinear s.
    mapped=(z[None,:]+k[:,None])%dim
    errors=mapped-z[None,:]-k[:,None]
    # Averaged phase overlap with the desired chirp across both loaded chains.
    pwrap=(errors!=0)@(u*u)
    exact=np.sum(w*np.exp(-1j*sgn*phi*dim))
    overlap=1+(exact-1)*(w@pwrap)
    # Stream the full controlled unitary acting on the occupied input. Avoid the dense matrix.
    check=0j;worst=0.
    for i,y in enumerate(sgn*phi):
        phase1=np.exp(1j*y*(z-center-L/2))
        layer=np.take_along_axis(written*phase1,(z[None,:]+k[:,None])%dim,axis=1)
        layer*=np.exp(-1j*y*(z-center))
        target=u[None,:]*np.exp(1j*y*m)[:,None]
        check+=w[i]*np.sum(w[:,None]*target.conj()*layer)
        worst=max(worst,abs(layer-target).max())
    assert abs(check-overlap)<1e-10
    if dim>=L+width+translate:
        assert abs(ov-1)<1e-10 and abs(check-1)<1e-10 and worst<1e-10
    # Local changes measured after the end of the complete protocol in the free interaction frame.
    base=w@np.exp(1j*var*m)
    final=np.sum(w[:,None]*out*u)
    loss=.01
    # Lost before the first visit leaves no phase, loss later leaves the first imprint.
    inclusive=loss+(1-loss)*(1-(1-loss)**2)*inner+(1-loss)**3*final
    # Randomize the register in its position basis after the first imprint by an unread copy.
    # If the unshifted register is also randomized only by a common scalar, exact answer is unchanged.
    return [width,dim,sgn,translate,gram[L//2,L//2+1],endpoint,info,abs(inner),abs(final),
        base.real,abs(ov),abs(check),worst,w@pwrap,abs(inclusive),abs(inclusive-base),abs(final-base)]
def tracebus():
    f,put=table('messenger','width dim sign translated adjacent endpoint entanglementBits fringeDuringReturn fringeFinal idealFringe ramseyOverlap jointOverlap maxError wrap lossFringe lossError finalError')
    for wid in [1,9,33,129,513]:
        for dim,sgn,offset in [(L+wid,1,0),(L+wid,-1,0),(L+wid+11,1,11),(max(wid,75),1,0)]:
            r=bus(wid,dim,sgn,offset);put(r)
            if sgn==1 and offset==0:print('width',wid,dim,'endpoint',r[5],'fringe',r[7],'joint',r[11])
    f.close()
def paths():
    f,put=table('legs','scheme boundary hop location Avisited fringe signal')
    for name,width in [('copy',1),('echo',33)]:
        dim=width+L
        k=np.arange(L+1)
        u=prepare_bus(width,dim)
        z=np.arange(dim);start=0
        stored=u[(z[None,:]-k[:,None])%dim].astype(complex)
        for leg in range(2 if width==1 else 3):
            for hop in range(257):
                j=256-hop if leg%2==0 else hop
                overlap=np.sum(w[:,None]*u[(z[None,:]-k[:,None])%dim]*stored) if leg==1 else 1+0j
                if leg==2:overlap=np.sum(w[:,None]*u*stored)
                put([name,start+hop*L0/256,hop,j,int(leg>0),abs(overlap),abs(1-overlap)])
            start+=L0
            if leg==0:
                stored*=np.exp(1j*th*(z-(width-1)/2-L/2))
                start+=dwell
            elif leg==1:
                stored=np.take_along_axis(stored,(z[None,:]+k[:,None])%dim,axis=1)
            else:
                stored*=np.exp(-1j*th*(z-(width-1)/2))
                start+=dwell
        ov=np.sum(w[:,None]*u*stored)
        put([name,start,0,j,1,abs(ov),abs(1-ov)])
        assert abs(ov-w@np.exp(1j*th*m))<1e-11
    f.close()
def randomize():
    f,put=table('noise','W record pointerFocus endpointIdeal activeInfo fringe')
    for W in (1,9,33,129,513):
        dim=W+L
        u=prepare_bus(W,dim)
        z=np.arange(dim);k=np.arange(L+1)
        index=(z[None,:]+k[:,None])%dim
        written=u[(z[None,:]-k[:,None])%dim]
        gram=written@written.T
        base=w@np.exp(1j*th*m)
        # Inverse shift and final phase leave a label copy |z+k> with orthogonal readout.
        for label,gr in [('clean',np.ones_like(gram)),('copy-first',np.eye(len(k))),('copy-second',np.ones_like(gram))]:
            # At fixed unshifted z in the final trace, z+k is injective in k.
            red=np.sqrt(w[:,None]*w[None,:])*gr
            put([W,label,w@gr@w,w@gram@w,entropy(np.maximum(0,np.linalg.eigvalsh(red))),abs(base)])
        # A phase chosen independently for every register value on the first return
        # is exactly the unread-copy channel. A common global phase is invisible.
        if W==33:
            for i,j in [(35,70),(2,19),(15,15)]:
                assert np.all((index[i]==index[j])==(i==j))
    f.close()
if __name__=='__main__':tracebus();paths();randomize()
