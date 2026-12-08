"""Finite mass, energy source, spin reference and two material clocks at one contact."""
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from walk_model import walk,frame,k_for,leg
EPS=.04
G=.18
def kinetic(M,P):
    return P*P/(np.hypot(M,P)+M)
def kick(v):return 2*v/np.sqrt(1-v*v)
def recoil(M,P,q,forecast):
    if forecast:return q*(2*P+q)/(np.hypot(M,P+q)+np.hypot(M,P))
    return kinetic(M,P+q)-kinetic(M,P)
def pulse(det,g,area,forecast):
    t=area*np.pi/(2*G)
    if forecast:
        h=np.hypot(g,det/2)
        return -1j*g*t*np.sinc(h*t/np.pi)*np.exp(-1j*det*t/2)
    return expm(-1j*t*np.array([[0,g],[g,det]],complex))[1,0]

X=np.array([[1,1],[1,-1]])/np.sqrt(2)
def rotor_outputs(psi,J,angle,forecast):
    # In x quantization the highest-weight input accesses only one doublet and
    # one stretched state. The second column labels one angular recoil quantum.
    a,b=X@psi
    hi=np.exp(-.5j*angle)
    if forecast:
        lo=np.exp(.5j*angle*(1+1/J))
        keep=(hi+2*J*lo)/(2*J+1)
        flip=np.sqrt(2*J)*(hi-lo)/(2*J+1)
    else:
        interaction=np.array([[-J,np.sqrt(2*J)],[np.sqrt(2*J),J-1]])
        keep,flip=expm(-.5j*angle*interaction/J)[:,0]
    return X@np.array([[hi*a,flip*b],[keep*b,0j]])

def coast(m,k,n,dx,forecast):
    if forecast:return leg(m,k,n,dx)
    u=walk(m,k)
    nearest=round(n)
    if abs(n-nearest)<1e-10:return np.exp(1j*k*dx)*np.linalg.matrix_power(u,nearest)
    # The moving-target extension interpolates the principal band generator.
    ev,V=np.linalg.eig(u)
    return np.exp(1j*k*dx)*V@np.diag(np.exp(1j*n*np.angle(ev)))@np.linalg.inv(V)

@lru_cache(maxsize=20000)
def spins(v,f,J,u,mode,flight,forecast):
    arms=[];energies=[]
    vr=(v-u)/(1-v*u);angle=-2*np.arcsin(vr)
    n=10*f*flight
    for m0 in [.2,.65]:
        m=m0/f;k=k_for(m,v);F=frame(m,k,forecast);B=frame(m,-k,forecast)
        incident=coast(m,k,n,n*v,forecast)@F[:,0]
        if mode=='finite':turned=rotor_outputs(incident,J,angle,forecast)
        elif mode=='ideal':turned=np.column_stack((B@F.conj().T@incident,np.zeros(2)))
        elif mode=='sudden':turned=np.column_stack((incident,np.zeros(2)))
        else:raise ValueError(mode)
        after=B.conj().T@coast(m,-k,n,-n*v,forecast)@turned
        assert abs(np.linalg.norm(after)**2-1)<2e-10
        arms.append(after);energies.append(f*np.arccos(np.cos(m)*np.cos(k)))
    a,b=arms
    if forecast:z=np.vdot(b,a)
    else:z=complex(np.linalg.norm(a+b)**2/2-1,np.linalg.norm(a+1j*b)**2/2-1)
    ni=[np.linalg.norm(t[1])**2 for t in arms]
    target=np.exp(1j*9*flight*np.sqrt(1-v*v))
    single=[abs(t[0,0]-np.exp(-1j*20*m*flight*np.sqrt(1-v*v))) for t,m in zip(arms,[.2,.65])]
    return dict(z=z,error=abs(z-target),errA=single[0],errB=single[1],negA=ni[0],negB=ni[1],
                dclock=-sum(e*p for e,p in zip(energies,ni)),angle=angle,refA=a[0,0],refB=b[0,0])
def trial(v=.6,f=8,J=32,M=8.,P=0.,mode='finite',area=1.,energy=EPS,field_dp=0.,g=G,
          flight=1.,ready=True,forecast=False):
    q=kick(v)-field_dp;u=P/np.hypot(M,P);dK=recoil(M,P,q,forecast)
    amp=pulse(dK-energy,g,area,forecast) if ready else 0j
    y=min(1.,float(abs(amp)**2));s=spins(v,f,J,u,mode,flight,forecast)
    # Switching energy from detuned reflection plus restoring the outgoing clock Hamiltonian.
    sw=y*(dK-energy);internal=y*s['dclock'];work=sw+internal
    residual=work+y*energy-y*dK-internal
    assert abs(residual)<2e-12 and abs(q+field_dp-kick(v))<1e-12
    z=s['z']
    return dict(return_yield=y,miss=1-y,source_spent=y*energy,recoil_work=y*dK,
                clock_work=internal,switch_work=sw,external_work=work,
                positive_external_input=y*max(0.,dK-energy+s['dclock']),balance=residual,
                impulse=y*q,field_impulse=y*field_dp,conditional_recoil=dK,
                x=z.real if y>1e-14 else 0.,y_quadrature=z.imag if y>1e-14 else 0.,
                reunion_error=s['error'] if y>1e-14 else -1.,
                error_A=s['errA'] if y>1e-14 else -1.,error_B=s['errB'] if y>1e-14 else -1.,
                negative_A=s['negA'] if y>1e-14 else -1.,negative_B=s['negB'] if y>1e-14 else -1.,
                joint_bright=y*(1+z.real)/2,conditional_valid=int(y>1e-14))
def experiment(i,c,forecast):
    d=trial(**c,forecast=forecast)
    if i=='T72':return d['reunion_error'],0.,d
    if i=='G136':return d['return_yield'],np.sin(c.get('area',1)*np.pi/2)**2,d
    if i=='T73':return (d['negative_A']+d['negative_B'])/2,0.,d
    if i=='G137':return d['external_work'],d['recoil_work'],d
    return max(d['error_A'],d['error_B']),d['reunion_error'],d
