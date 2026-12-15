"""Independent reconstruction of printed spectra, plus objective-only LP comparison."""
from score import *
Q=np.loadtxt(Path(sys.argv[2])/'rows')
L=np.loadtxt(Path(sys.argv[2])/'long/rows')
def P(g,extra):
    a=g[:,:,0]
    p=[g.reshape(len(g),-1),a[:,0]-2.5*a[:,1],g[:,2,4]-g[:,-1,4]]
    if extra:p.append(a[:,:13]@np.loadtxt('bounds36.txt').T)
    else:p.extend([a@cand.T,a@old.T])
    return np.column_stack(p)
def mean_error(B,i,T):
    Z=B[:,3:].reshape(len(B),2,T//2+1,3)[:,i]
    C=P(Z@D.T,T==36);w=softmax(B[:,2])
    return w@C,se(C,w)
def check(name):
    out=[]
    for part in Path(name).read_text().split('star ')[1:]:
        h=part.splitlines()[0].split()
        i,j=map(int,h[:2])
        t=float(h[2]);opt=float(h[4])
        e,a,b,w=np.array([list(map(float,y.split()[1:])) for y in part.splitlines()[1:]]).T
        assert np.all(w>0) and abs(min(e)-t)<1e-7
        assert min(w)>=0 and np.sum((abs(e-t)<1e-7)*a*a*w)>=.09999*(a*a@w)
        x=np.exp(-e);r=w*(1-x**24)/(1+x**24)
        def make(T):
            tt=np.arange(T//2+1)[:,None]
            k=(x**tt+x**(T-tt))/(1-x**T)
            return (k*r)@np.column_stack([a*a,a*b,b*b])@D.T
        def z(B,T):
            m,s=mean_error(B,i,T)
            return max(abs(m-P(make(T)[None],T==36)[0])/s)
        dev=z(Q,24)
        if j:
            A=Y[:,1+7*i:8+7*i]
            dev=max(dev,z(L,36),max(abs(v@A-make(12)[:,0])/se(A,v)))
        assert abs(dev-opt)<1e-4 and opt<3
        vals=(2*(r*a*a)@np.sin(e),(r*a*a)@((e*np.cos(e)+.5*np.sin(e))/(.25+e*e)))
        assert abs(vals[0]-float(h[8]))<1e-6 and abs(vals[1]-float(h[10]))<1e-6
        out.append((i,j,t,opt))
    assert len(out)==12
    return np.array(out)
A=check('refit.log')
B=check(sys.argv[3])
assert abs(A-B).max()<1e-4
print('12 stored and 12 recomputed mixtures feasible, correct pulse and fraction, optimum agrees to 1e-4')
