from collision import *
from passage import rates,coeffs

def momentum():
    rows=[];core=[];arms=[];q=5/3
    for R,t,chi,phi in product([0.,1/3,1.],[.36,.84,1.],[.6,1.],[0.,pi/3,pi/2,2*pi/3,pi]):
        tau=gibbs(R)
        M=blocks(4,t,chi,phi,2,2)
        h,g=gram(M,tau)[0]
        flips=[]
        for K in M:
            table=abs(K)**2*tau.diagonal()[None,:]
            flips.append(table[1,2]+table[2,1])
        check(*flips)
        v2=4*q*q*flips[0]
        inferred=h.real-(1-chi*chi)*v2/(2*q*q*chi*chi)
        check(g,inferred)
        u,v,_,_=rates(R,t,chi,0.)
        prediction=coeffs(4,u*chi,v*chi,inferred,32)[-1]
        end=direct(4,t,chi,phi,tau,32)[-1]
        err=check(prediction,end['coherence'])
        rows.append(dict(R=R,t=t,chi=chi,phase=phi,f=flips[0],secondMoment=v2,
            inferred=inferred,observed=g.real,error=err))
    print('variance-transfer rows and max residual',len(rows),max(r['error'] for r in rows))
    write('flips',rows)
    t=.36;R=1/3;chi=.6;tau=gibbs(R)
    for phases in [(pi/2,pi/2),(pi/2,-pi/2)]:
        for j in range(4):
            for k in range(max(0,j-1),j+2):
                for b,(K,M) in enumerate(zip(blocks(4,t,chi,phases,j,k),blocks(4,t,chi,pi/2,j,k))):
                    check(abs(K)**2,abs(M)**2);check(K@tau@K.conj().T,M@tau@M.conj().T)
        F,G=blocks(4,t,chi,phases,1,1)
        def port(z):
            Y=(F+z*G)/2
            return np.trace(Y@tau@Y.conj().T).real
        # Cross element Tr(F tau G*).
        probe=port(1)-port(-1)+1j*(port(1j)-port(-1j))
        check(probe,gram([F,G],tau)[0,1])
        u,v,_,_=rates(R,t,chi,0.)
        k=coeffs(4,u*chi,v*chi,probe,32)[-1]
        end=direct(4,t,chi,phases,tau,32)[-1]
        check(k,end['coherence']+1j*end['imag'])
        accuracy=(1+scored(end,.5)/end['success'])/2
        core.append(dict(phi0=phases[0],phi1=phases[1],re=probe.real,im=probe.imag,
            completed=end['success'],accuracy=accuracy))
    assert abs(core[0]['accuracy']-core[1]['accuracy'])>1e-5
    print(core);write('conjugate',core)
    # Physical transfer. Conditional path averages are computed directly from transition tables.
    w=6.;mass=4.;E=w-q;M=3.;L=4
    def F(mu,e,k):return (1-mu**2)*k*k/(e-mu*k)
    for mu,orient,b in product([0.,.6,-.6],[1,-1],[0,1]):
        signs=np.array([0,orient,-orient])
        vector=np.array([0.,1.,1.])
        z=orient*(1-2*b)*sqrt(1-chi*chi)
        H=np.array([0.]+[F(mu,q,s*q)+F(mu,E,-s*q) for s in signs[1:]])
        expected=np.array([0,(1+orient*z)/2,(1-orient*z)/2])@H
        for j in range(L):
            for k in range(max(0,j-1),j+2):
                K=blocks(L,t,chi,0.,j,k)[b]
                table=abs(K)**2*tau.diagonal()[None,:]
                def diff(x):return (table*(x[:,None]-x[None,:])).sum()/table.sum()
                change=k-j
                check(diff(w*vector),w*change)
                check(diff(q*signs),q*z*change)
                check(diff(H),expected*change)
                arms.append(dict(mu=mu,orientation=orient,b=b,before=j,after=k,prob=table.sum(),
                    netEnergy=diff(w*vector),nullMomentum=diff(q*signs),daughter=-diff(q*signs),
                    memory=diff(H),positiveArm=diff(H)/2,orthogonalArm=-diff(H)/2))
        # Pure calibration event with one outgoing pair, before and after absorption.
        for s in [-1,1]:
            light=s*q
            for beta in [-.6,0.,.6]:
                def P(e,p):return np.array([e-beta*p,p-beta*e])/sqrt(1-beta**2)
                for j in range(L):
                    initial=20+(L-j)*w
                    check(P(initial-w,0),P(initial,0)-P(E,-light)-P(q,light))
                    check(P(initial,0),P(initial-w,0)+P(E,-light)+P(q,light))
                check(P(M,0)+P(q,light),P(M+q,light))
    write('stress',arms)
    legs=[]
    for mu in [0.,.6,-.6]:
        for s in [-1,1]:
            light=q*s
            early=F(mu,q,light)+F(mu,E,-light)
            late=F(mu,M+q,light)+F(mu,E,-light)
            legs.append(dict(mu=mu,sign=s,early=early,late=late,delay=2*(1-mu*s),
                receiverInternal=sqrt(M*M+2*M*q)-M))
        a,b=legs[-2:]
        if mu:assert (a['early']-b['early'])*(a['late']-b['late'])<0
        else:check([a['early'],a['late']],[b['early'],b['late']])
    write('detector',legs)
    for freq in [0.,1.,2.]:
        for kx in [0.,.5]:
            extra=np.array([[-kx*kx,kx*freq],[kx*freq,-freq*freq]])
            check(np.array([freq,kx])@extra,[0,0])
            if kx==0 and freq==1:check(extra[1,1],-1)
if __name__=='__main__':momentum()
