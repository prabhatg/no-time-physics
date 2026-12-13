from source import *
from scipy.linalg import expm
def pole(name,q,errors):
    e,w,d=arms(name)
    B=np.roll(np.eye(3),1,axis=0);C=np.roll(B,1,axis=0)
    mu,pol=project(e,[np.eye(3),B,C,None])
    ideal=np.einsum('jpa,ja->jp',pol,F(.4*mu)*w)
    actual=np.einsum('jpa,ja->jp',pol,F(.4*mu)*w*(1+errors))
    return actual*np.array([1-q,1-q,q])/ideal[:,2,None]
def views():
    f,put=table('views','geometry q fault defect choices worstError minEstimate maxEstimate')
    endpoints=np.array(list(product([-1,1],repeat=6))).reshape(-1,2,3)*1e-7
    for name in ['three','seven','thirteen']:
        e,w,d=arms(name)
        for q in (0.,1e-5,.01):
            for i in range(3):
                for label,u in [('low',-.01),('high',.01),('phase',exp(-.01j)-1)]:
                    errors=np.zeros(len(w),complex);errors[i]=u
                    y=pole(name,q,errors)
                    b=np.argmin(abs(y[:,0]+endpoints[:,0]),axis=1)
                    estimate=(y[:,2].real+endpoints[:,1])[np.arange(len(b)),b]
                    assert (b==i).all()
                    put(name,q,i,label,len(b),max(abs(estimate-q)),min(estimate),max(estimate))
            change=pole(name,q,.01)[:,2].real
            put(name,q,'all','scale',3,max(abs(change-q)),min(change),max(change))
        assert np.max(abs(pole(name,1e-5,0)-pole(name,0,0)-[0,0,1e-5]))<1e-14
    f.close()
    print('maximum single fault error',max(float(x['worstError']) for x in data('views') if x['fault']!='all'))
def record():
    h=1.e-4;L=128;leg=8.960803557981318
    from math import comb
    p=np.array([comb(128,k)/2**128 for k in range(129)])
    labels=np.arange(129);m=labels-64
    theta=.00465415213714053
    phase=exp(1j*m*theta)
    f,w=table('tag','copy overlap focus visibility disturbance')
    for rule,y in [('none',labels*0),('parity',labels%2),('label',labels)]:
        for r in (0.,.99,1.):
            G=r+(1-r)*(y[:,None]==y[None,:])
            rho=G*sqrt(p[:,None]*p[None,:])
            z=np.diag(rho)@phase
            w(rule,r,p@G@p,abs(z),abs(z-p@phase))
    for r in (0.,.99,1.):
        w('probe',r,1.,r*abs(p@phase),(1-r)*abs(p@phase))
    f.close()
    N=np.array([sqrt(.525)*sqrt(.74/.81),sqrt(.74)])
    spacing=pi*h/(9.5*N)
    print('max rail and memory charge',.0001+2*pi*h/.5*255/256,'margin',.006-.0001-2*pi*h/.5*255/256-64*spacing)
    times=np.linspace(5,6,97)*leg
    f,w=table('signs','route returnLink betaGap armed absentA absentB bothPresent bothCorrect first last resetIfErasedKT')
    for route in ('base','asym','swap'):
        for stop in [192,8]:
            a=0.;b=0.;pair=np.zeros(len(times));armed=0.
            for z in data('inputs'):
                if z['route']!=route:continue
                z={k:float(v) for k,v in z.items() if k!='route'}
                wt=z['weight'];armed+=wt
                a+=wt;b+=wt/z['ack']
                lags=[max(0,-z['lag']),max(0,z['lag'])]
                cell=np.floor((times[:,None]-lags)*np.array([z['NA'],z['NB']])/.5)%256
                pair+=wt*np.all((cell>=4)&(cell<stop),axis=1)
            for g in (1.,5.,10.):
                error=1/(exp(g)+1)
                S=-error*np.log(error)-(1-error)*np.log(1-error)
                w(route,stop,g,armed,1-a,1-b,min(pair),min(pair)*(1-error)**2,pair[0],pair[-1],(a+b)*(np.log(2)-S))
    f.close()
    for z in data('signs'):
        if z['returnLink']=='192':print(z['route'],z['betaGap'],z['bothCorrect'])
def minPT(M):
    return np.linalg.eigvalsh(M.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))[0]
signs=np.array(list(product([-1,1],repeat=2)))
def displacements(N,eta,occ,alpha):
    # Global displacement and history phase in the input mode basis.
    # Equivalently propagate all branch amplitudes through each passive splitter.
    kicks=alpha*np.array([signs[:,0],1j*signs[:,1],-signs[:,0],-1j*signs[:,1]])[:N]
    live=np.zeros(4,complex);ph=np.zeros(4);lost=[];peak=0
    for i,k in enumerate(kicks):
        ph+=np.imag(k*live.conj())
        live+=k
        peak=max(peak,max(abs(live)**2))
        if i+1<N:
            lost.append(live*sqrt(1-eta));live*=sqrt(eta)
    Y=np.array(lost+[live]).T
    G=Y@Y.conj().T
    dist=(abs(Y[:,None,:]-Y[None,:,:])**2).sum(-1)
    noise=exp(-(.5+occ)*dist)
    M=noise*exp(1j*(ph[:,None]-ph[None,:]+G.imag))/4
    assert np.linalg.eigvalsh(M)[0]>-1e-10 and abs(M.trace()-1)<1e-13
    return M,noise/4,peak,max(np.real(G.diagonal())),max(abs(live)**2)
def oscillator():
    alpha=sqrt(pi/8)
    power=next(float(r['continuum']) for r in data('feedback') if r['case']=='shear' and float(r['q'])==0)
    number=power*2*pi/.4/(1e-24*.4)
    print('shear quanta per cycle',number,'scaled displacement',A*alpha/sqrt(number))
    f,w=table('loops','visits throughput thermal minPT classicalPT singleV maxLive totalOut remaining')
    for n in (1,2,4):
        for eta in [1.,.99,.8,.5,0.]:
            for temp in [0.,.5]:
                M,C,peak,spent,live=displacements(n,eta,temp,alpha)
                w(n,eta,temp,minPT(M),minPT(C),abs(M[0,2]+M[1,3])*2,peak,spent,live)
                assert minPT(C)>-1e-12
                if n<=2:assert minPT(M)>-1e-12
                if n==4 and eta==1:assert abs(minPT(M)+.5)<1e-12
    f.close()
    # Independent truncated oscillator. Compare every element for lossless vacuum histories.
    for size in (12,20,32):
        a=np.diag(sqrt(np.arange(1,size)),1)
        D={z:expm(alpha*(z*a.T-z.conjugate()*a)) for z in (1.,-1.,1j,-1j)}
        for n in (1,2,4):
            states=[]
            for i,j in signs:
                v=np.eye(size)[:,0]
                for z in [i,1j*j,-i,-1j*j][:n]:v=D[z]@v
                states.append(v)
            v=np.array(states)
            M=displacements(n,1.,0.,alpha)[0]
            discrepancy=abs(M-v@v.conj().T/4).max()
            print('oscillator',size,n,discrepancy)
            if size==32:assert discrepancy<1e-12
if __name__=='__main__':views();record();oscillator()
