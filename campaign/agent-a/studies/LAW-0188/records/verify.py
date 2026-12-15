"""Direct sum over orthogonal output labels. Keep phase and total energy on each history."""
from apparatus import factor,probes,K,D,Ns,eta,geom,pair,ang
import numpy as np
from collections import Counter
data=np.loadtxt('routes.dat')
had=np.array([[1,1],[1,-1]])/np.sqrt(2)
def match_arm(x,y,tag):
    # path and internal memory are indexed 0,1 before the two Hadamards
    a,b=tag
    u=np.zeros((2,2),complex)
    u[0,a]=x;u[1,b]=y
    return abs(had@u@had)**2
def carried(a,b,q,h,B=64):
    # History labels at output include kinematics and remaining carried energy.
    A,Bmap={},{}
    low=16*a
    for path,Z in enumerate((A,Bmap)):
        for k in range(-K,K+1):
            for E in range(low,low+B):
                i,j=k,-k
                e=E
                n=a if path==0 else b
                for t in range(n):
                    nk=k if not path else -k
                    e-=((nk+q)**2-nk**2)
                    assert 0<=e<=2*low+B-1
                i+=q*(path==0);j+=q*(path==1)
                assert i+j==q
                inputE=(a+b)*k*k+E
                assert inputE==a*i*i+b*j*j+e
                key=(i,j,e)
                assert key not in Z
                Z[key]=np.exp(-1j*k*h),inputE,E
    common=A.keys()&Bmap.keys()
    assert len(A)==len(Bmap)==B*(2*K+1)
    c=d=0j
    for key in common:
        x,t,u=A[key];y,s,v=Bmap[key]
        assert t==s
        c+=x*y.conjugate()
        if u==v:d+=x*y.conjugate()
    c/=len(A); d/=len(A)
    assert abs(c-factor(a,b,q,B)*np.exp(1j*q*h))<1.e-10
    assert abs(d-factor(a,b,q,B,'separate')*np.exp(1j*q*h))<1.e-10
    return len(common)

def fromsource(a,b,q,x,y,recover=True,biased=False):
    # Incoming charges and the two terminal memory values fix the completed strings.
    # Local supplies start at energy 25, so output energies are determined by i,j.
    A,B={},{}
    for branch,Z in enumerate((A,B)):
        for k in range(-K,K+1):
            i=k+q*(branch==0)
            j=-k+q*(branch==1)
            assert i+j==q
            assert max(i*i,j*j)<=25
            u=k
            if recover:
                u-=i-q*(branch==0)
                assert u==0
            out=(i,j,25-i*i,25-j*j,u)
            assert out not in Z
            Z[out]=np.exp(1j*(i*x+j*y-(k*(x-y) if biased else 0)))
    return sum(A[m]*B[m].conjugate() for m in A.keys()&B.keys())/len(A)

print('d n q matchedFinalLabels currentContrast phaseError sourceIncident sourceCond sourceWork')
for d in D:
 for n in Ns:
    rows=data[(data[:,0]==d)&(data[:,1]==n)&(data[:,3]==7)]
    matched=Counter()
    ver=Counter();stats=[]
    for _,_,r,_,a,b,h,_,_ in rows:
        if not a:continue
        a,b=int(a),int(b)
        R,L,W=geom(d,n,int(r))
        m=np.random.default_rng([188,7,d,n,int(r)]).random(n+2)
        P,Q=pair(R,L,m,0,n+1)
        x=ang(W,P);y=ang(W,Q)
        assert abs(x-y-h)<1.e-10
        t=[]
        for q in (1,2):
            matched[q]+=carried(a,b,q,h)
            v=fromsource(a,b,q,x,y)
            expected=(2*K+1-q)/(2*K+1)
            assert abs(v-expected)<1e-11
            assert not fromsource(a,b,q,x,y,recover=False)
            err=abs(fromsource(a,b,q,x,y,biased=True)-v*np.exp(1j*q*h))
            assert err<1.e-10
            ver[q]=max(ver[q],err)
            S,X,Y,w,*_=probes((a,b,h),q)
            # Incoherent packet and field degrees leave a PSD 2x2 Gram matrix.
            G=np.array([[eta**a,X+1j*Y],[X-1j*Y,eta**b]])/2
            u,U=np.linalg.eigh(G)
            assert min(u)>-1.e-10
            amp=U*np.sqrt(np.maximum(u,0))
            p=sum(match_arm(z[0],z[1],(0,1)) for z in amp.T)
            assert abs(p.sum()-S)<1.e-12
            assert np.max(abs(p.sum(axis=1)-S/2))<1.e-12
            assert np.max(abs(p-np.array([[S+X,S-X],[S-X,S+X]])/4))<1.e-12
            # Direct work sum for all capture outcomes including the two references.
            total=solo=0
            for k in range(-K,K+1):
                for f,rest in ((k,a),(-k,b)):
                    weights=[eta**(j-1)*(1-eta) for j in range(1,rest+1)]
                    weights[-1]+=eta**rest
                    for j,pj in enumerate(weights,1):
                        inc=j*((f+q)**2-f*f)
                        solo+=pj*inc/14
                        total+=pj*(inc+(a+b)*k*k)/14
            assert abs(solo-w)<1e-10 and abs(total-w-4*(a+b))<1e-10
            t.extend([S,abs(v)*eta**((a+b)/2)*np.exp(-abs(a-b)/4),total])
        stats.append(t)
    m=np.sum(stats,axis=0).reshape(2,3)/len(rows)
    for q,(s,c,w) in enumerate(m,1):
        print(d,n,q,matched[q],(7-q)/7,'<1e-10',*('%.8g'%i for i in (c,c/s,w)))
