"""Enumerate histories of signed comparator amplitudes, then mix incoming sectors."""
from collections import defaultdict
from itertools import product
import numpy as np
from flux import check,save,probabilities
V=np.cos(np.pi/5)
def signs(parity):
    # final occupations, spill bits, A memory, B probe, rotor winding
    amp=defaultdict(float)
    for n,b,a,y in product(range(4),[0,1],[1,-1],[1,-1]):
        qa=n+1-b;qb=3-n+b
        key=(min(3,qa),int(qa==4),min(3,qb),int(qb==4),a,y,y,-y)
        assert sum(key[:4])==4 and sum(key[-2:])==0
        amp[key]+=np.sin((n+1)*np.pi/5)/np.sqrt(5)*a**(1-b)*(parity*y)**b/2
    mat=np.zeros((2,2))
    for (*_,a,y,l,r),w in amp.items():
        assert l==y==-r
        mat[int(a<0),int(y<0)]+=w*w
    check(mat,(1+parity*V*np.array([[1,-1],[-1,1]]))/4)
    return mat
station={i:signs(i) for i in (1,-1)}
def entropy(p):
    return -sum(z*np.log2(z) for z in p if z>1e-14)
def source(n,rho=0,h=0,x=0):
    out=[]
    for tags in product((1,-1),repeat=n):
        p=np.prod([1+rho*a*b for a,b in zip(tags,tags[1:])])/2**n
        z=np.prod(tags)
        # diagonal in the tag basis, retain qubit coherence within each word
        out.append((tags,p,z,h*z,x))
    return out
def audit(src):
    M=np.zeros((2,2)); H=0
    for tags,p,z,u,x in src:
        m=np.array([[1+u,x],[x,1-u]])/2
        eig=np.linalg.eigvalsh(m)
        assert min(eig)>-1e-12
        M+=p*m;H+=p*entropy(eig)
    check(M[0,0],.5)
    D=sum(abs(np.linalg.eigvalsh(M-np.diag([1,-1])@M@np.diag([1,-1]))))/2
    return D,entropy(np.linalg.eigvalsh(M))-H

def score(label,src,F,mode='base',loss=False):
    D,I=audit(src)
    totals=np.zeros(3);joint=np.zeros((2,2));mu=0;h=0
    for tags,p,z,u,x in src:
        mu+=p*z;h+=p*z*u
        for d in (1,-1):
            w=p*(1+u*d)/2
            idx={'flip':-d,'echo':1}.get(mode,d)
            f=F[int(idx<0)]
            totals+=w*f
            phase=z*d if mode=='lastD' else z
            joint+=w*f[2]*station[phase]
    check(totals.sum(),1)
    R,Q,T=totals
    eta=(F[0,2]-F[1,2])/sum(F[:,2])
    predicted={'base':mu+h*eta,'flip':mu-h*eta,'lastD':h+mu*eta,'echo':mu}[mode]
    check(joint.sum(axis=1),T/2)
    C=2*np.trace(joint)/T-1
    check(C,V*predicted)
    L=(joint[0,0]-joint[0,1])/joint[0].sum()
    check(L,C)
    launch,read,e=(.9,.8,.05) if loss else (1.,1.,0.)
    noisy=np.array([[1-e,e],[e,1-e]])
    observed=launch*read*(noisy@joint@noisy.T)
    right=np.trace(observed);wrong=observed.sum()-right
    check(right/(right+wrong),(1+C*(1-2*e)**2)/2)
    miss=launch*(1-read)*T
    check(1-launch+launch*(R+Q)+right+wrong+miss,1)
    # Four signs, two revocation signs, one reflection, no extraneous bits erased
    logH=entropy([R,Q/2,Q/2,*joint.flatten()])
    n=len(src[0][0])
    return dict(label=label,n=n,mode=mode,loss=int(loss),D=D,mutualBits=I,mu=mu,h=h,
        failed=1-launch,reflection=launch*R,revoked=launch*Q,completed=launch*T,
        pending=0,unread=miss,correct=right,incorrect=wrong,accuracy=right/(wrong+right),
        trueC=C,L1givenPlus=L,impulse1=L-1,impulse2=1-L,magnetic=7*L/8,spin=7*L/8,
        memoryEnergy=launch*(T+Q),probeEnergy=launch*(T+Q),storeEnergy=launch*n*T,
        idealRecordBits=logH)
def run():
    rows=[];bound=[]
    for n in (2,4):
        F=probabilities(n)
        for loss in (False,True):
            raw=score('Markov',source(n,.6),F,loss=loss)
            check(raw['trueC'],V*.6**(n//2));rows.append(raw)
        rows.append(score('null',source(n),F))
    eta=(F[0,2]-F[1,2])/sum(F[:,2]);assert abs(eta)>.01
    for x in (0,.6,.96,1):
        for s in (1,-1):
            h=s*np.sqrt(1-x*x);src=source(4,h=h,x=x)
            for mode in ('base','flip','lastD','echo'):
                r=score('rival'+str(s),src,F,mode)
                rows.append(r)
                if mode=='base':check(r['trueC']**2+(V*eta*x)**2,(V*eta)**2)
            rows.append(score('rival'+str(s),src,F,loss=True))
    # Exploratory: match the full Markov word distribution but only d's marginal.
    # Maximal X at fixed h, by pure conditional qubits within parity sectors.
    for shift in range(3):
        F=probabilities(4,shift=shift)
        eta=(F[0,2]-F[1,2])/sum(F[:,2]);mu=.36
        for h in (0,-.32,-.5,-.64):
            src=[]
            for tags,p,z,_,_ in source(4,.6):
                u=z*h/(1+z*mu)
                src.append((tags,p,z,u,np.sqrt(max(0,1-u*u))))
            r=score('shift'+str(shift),src,F)
            check(r['D'],sum(np.sqrt(max(0,(1+z*mu)**2-h*h))/2 for z in (1,-1)))
            bound.append(dict(shift=shift,eta=eta,**r))
    save('records',rows);save('markov',bound)
    for r in rows:
        if r['mode']=='base' and not r['loss']:
            print(r['label'],r['n'],r['D'],r['accuracy'])
    for r in bound:print('Markov attack',r['shift'],r['h'],r['D'],r['accuracy'])
if __name__=='__main__':run()
