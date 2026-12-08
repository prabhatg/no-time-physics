"""Two-route quantum graph. Endpoints are source, receiver; arms are upper, lower."""
import numpy as np
from scipy.linalg import expm
def rotation(axis,angle):
    p=np.array([[0,1],[1,0]]) if axis=='X' else np.array([[0,-1j],[1j,0]])
    return np.cos(angle/2)*np.eye(2)-1j*np.sin(angle/2)*p
def port_solutions(upper,lower,t,source,forecast,detune=0.,cut=False,start=0):
    dim=len(upper);I=np.eye(dim,dtype=complex)
    # K maps the source/receiver pair to the two arms.
    K=np.block([[I,upper.conj().T],[I,lower.conj().T]])
    if cut:K[:,dim:]=0.
    invec=np.zeros((4,dim),complex);invec[start]=source
    state=invec.ravel()
    if forecast and detune==0.:
        u,s,vh=np.linalg.svd(K)
        a=vh@state[:2*dim];b=u.conj().T@state[2*dim:]
        cs,sn=np.cos(t*s),-1j*np.sin(t*s)
        out=np.concatenate((vh.conj().T@(cs*a+sn*b),u@(cs*b+sn*a)))
    elif forecast:
        h=np.block([[np.zeros_like(K),K.conj().T],[K,np.diag([detune]*dim+[0.]*dim)]])
        out=expm(-1j*t*h)@state
    else:
        h=np.zeros((4,dim,4,dim),complex)
        for head,arm,gate in [(0,2,I),(0,3,I),(1,2,upper.conj().T),(1,3,lower.conj().T)]:
            if cut and head==1:continue
            h[arm,:,head,:]=gate;h[head,:,arm,:]=gate.conj().T
        h[2,:,2,:]+=detune*I
        e,V=np.linalg.eigh(h.reshape(4*dim,4*dim))
        out=V@(np.exp(-1j*t*e)*(V.conj().T@state))
    assert abs(np.linalg.norm(out)-1)<1e-10
    return out.reshape(4,dim)
def experiment(i,c,forecast):
    t=c['t'];I=np.eye(1);one=np.ones(1)
    if i=='G133':
        state=port_solutions(I,I*np.exp(1j*c['flux']),t,one,forecast)
        plain=np.sin(t)**4
        return abs(state[1,0])**2,plain,dict(home=abs(state[0,0])**2,arm_weight=sum(abs(state[2:,0])**2))
    if i=='T70':
        X=rotation('X',c['a']);Y=rotation('Y',c['b']);u=Y@X;l=X@Y
        psi=np.array([1.,0.])
        state=port_solutions(u,l,t,psi,forecast)
        # Count sink without discarding its internal polarization.
        y=np.linalg.norm(state[1])**2
        return y,np.sin(t)**4,dict(sink_up=abs(state[1,0])**2,sink_down=abs(state[1,1])**2,
                                    branch_overlap=np.vdot(u@psi,l@psi).real)
    if i=='G134':
        state=port_solutions(I,-I,t,one,forecast,detune=c['delta'])
        return abs(state[1,0])**2,0.,dict(home=abs(state[0,0])**2,upper=abs(state[2,0])**2,lower=abs(state[3,0])**2)
    if i=='T71':
        a=c['a'];U=np.eye(2);V=-rotation('Y',a);psi=np.array([1.,0.])
        st=port_solutions(U,V,t,psi,forecast)
        bright=st[1];read=c['read']
        q=np.array([1,1])/np.sqrt(2)
        y=np.linalg.norm(bright)**2 if read=='ignore' else abs(np.vdot(q,bright))**2
        return y,0.,dict(sink_total=np.linalg.norm(bright)**2,sink_minus=abs(np.vdot(q*np.array([1,-1]),bright))**2)
    cut=c['rig']=='cut';start={'head':0,'upper':2}[c['launch']]
    state=port_solutions(I,-I,t,one,forecast,cut=cut,start=start)
    return abs(state[1,0])**2,0.,dict(home=abs(state[0,0])**2,upper=abs(state[2,0])**2,lower=abs(state[3,0])**2)
