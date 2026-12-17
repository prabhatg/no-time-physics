import numpy as np,sys
from pathlib import Path
from scipy.special import softmax
from bounds import err
D=np.array([[1,0,0],[0,1,0],[0,0,1],[-.82,1,0],[.82**2,-1.64,1]])
def say(*args):print(' '.join(x if isinstance(x,str) else '%.9g'%x for x in args))
cand=np.loadtxt('bounds.txt')
old=np.zeros((2,13));old[0,[0,1,4]]=[-.647,3.993,-3.536];old[1,:3]=[.163,.756,2.644]
Y=np.loadtxt('anchors.dat');v=softmax(Y[:,0])
def se(Q,u):
    return np.maximum(err(Q,u,16),err(Q,u,32))
def model(i):
    for part in Path('poles.log').read_text().split('shell ')[1+i*2:3+i*2]:
        E,a,b,c=np.array([list(map(float,r.split()[4:])) for r in part.splitlines()[2:]]).T
        yield calc(E,a,b,c*np.tanh(6*E))
def calc(E,a,b,r):
    z=r*np.cosh(np.outer(12-np.arange(13),E))/np.sinh(12*E)
    return z@np.stack([a*a,a*b,b*b],axis=1)@D.T
def fixed(i):
    for part in Path('old.log').read_text().split('B-only lower modes allowed True')[1].split('star ')[1:]:
        if part.startswith(str(i)+' size 100 '):
            modes=[list(map(float,r.split()[1:])) for r in part.splitlines() if r.startswith('mode ')]
            yield calc(*np.array(modes).T)
def obs(g):
    return np.r_[g.reshape(-1),g[0,0]-2.5*g[1,0],g[2,4]-g[12,4]]
def maxsigma(p,x,s):
    # smallest nominal radius with a single amplitude per shell
    def trial(c):
        lo=0;hi=1e20
        for a,b,z in zip(p,x,s):
            if a>0:
                lo=max(lo,(b-c*z)/a);hi=min(hi,(b+c*z)/a)
            elif a<0:
                lo=max(lo,(b+c*z)/a);hi=min(hi,(b-c*z)/a)
            elif abs(b)>c*z:return False
        return lo<=hi
    l,h=0.,1e5
    for _ in range(55):
        m=(l+h)/2
        if trial(m):h=m
        else:l=m
    return h
def measure(root):
    X=np.loadtxt(root/'rows')
    w=softmax(X[:,2])
    N=len(w)//2
    say('size ess max-weight',len(w),1/(w@w),max(w))
    g=X[:,3:81].reshape(len(w),2,13,3)@D.T
    for h in range(2):
        o=np.loadtxt(root/f'{h}.obs')[::3]
        a=g[N*h:N*(h+1)]
        say('start P defect maxwind allMoves axial0 diagResidual12 lag1_UU0 lag1_diagResidual12',h,*o[:,2:4].mean(0),np.abs(o[:,6::2]).max(),o[-1,4],
            a[:,0,0,0].mean(),a[:,1,12,4].mean(),*[np.corrcoef(b[1:],b[:-1])[0,1] for b in [a[:,0,0,0],a[:,1,12,4]]])
    for i in range(2):
        C=g[:,i]
        x=np.array([obs(a) for a in C])
        mu=w@x;s=se(x,w)
        say('star',i,'UU0,1,2,12, res2,12, UU0−2.5UU1, res2−12, value error z')
        for j in [0,5,10,60,14,64,-2,-1]:say(j,mu[j],s[j],mu[j]/s[j])
        if i==0:
            for label,A in [('legacy',old),('filter',cand[:2]),('impulse',cand[2:])]:
                u=A@mu[:65:5];sigma=se(C[:,:,0]@A.T,w)
                for mode,r in [('projected',sigma),('marginal',abs(A)@s[:65:5])]:
                    l,h=u+[-3,3]*r
                    say(label,mode,'central',*u,'error',*r,'3 bounds',l,h,'radius',(h-l)/2)
        ref=Y[:,1+i*7:8+i*7]
        fold=C[:,:7,0]+C[:,12:5:-1,0]
        d=(w@fold-v@ref)/np.hypot(se(fold,w),se(ref,v))
        say('fold T24 vs T12 discrepancies',*d)
        # unscaled free reference with independent normalization error
        E=2*np.arcsinh(np.sqrt(1+i)/2)
        f=np.cosh((12-np.arange(13))*E)/np.sinh(12*E)*np.tanh(6*E)
        refmu=v@ref[:,0]
        rows=list(range(0,65,5))+[-2]
        ff=np.r_[f,f[0]-2.5*f[1]]
        say('free fixed max with T12 error and rescaled minimax',max(abs(refmu*ff-mu[rows])/np.hypot(s[rows],ff*se(ref,v)[0])),maxsigma(ff,mu[rows],s[rows]))
        say('A B old joint min/max pairs for locked, split and free thresholds. Fixed UU, all, rescaled UU, all')
        for p in [*model(i),*fixed(i)]:
            a=obs(p);z=abs((a-mu)/s)
            say(max(z[rows]),max(z),maxsigma(a[rows],mu[rows],s[rows]),maxsigma(a,mu,s))
if __name__=="__main__":
    for root in sys.argv[1:]:measure(Path(root))
