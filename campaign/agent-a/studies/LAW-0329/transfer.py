"""Three amplitude comparison and the extra coupling in a transfer."""
from charge import np,estimates,pi
from flint import arb,ctx
from scipy.integrate import quad
from scipy.stats import sem
ctx.prec=150
def inputs(A):
    a,b,c=A
    z=estimates(c)
    return np.r_[z[8],z[1],6*(c[:,0].mean()-a[:,0].mean())/np.log(4)]
def score():
    A=[np.loadtxt('charge%d.dat'%n) for n in [1200,2400,4800]]
    c=inputs(A)
    # Eight independent blocks, one order of each density per block.
    J=np.array([inputs([np.delete(a,i,axis=0) for a in A]) for i in range(8)])
    C=np.cov(J.T,ddof=0)*7
    W=np.linalg.inv(C);e=np.ones(3)
    common=(e@W@c)/(e@W@e)
    def dev(m):return (c-m)@W@(c-m)
    print('cross anomaly entropy, SE',*c,*np.sqrt(C.diagonal()))
    print('common SE, AIC unit common three',common,1/np.sqrt(e@W@e),dev(1.),dev(common)+2,6)
    print('local variance density power',np.log(A[-1][:,2].mean()/A[0][:,2].mean())/np.log(4))
    for n in (1200,2400,4800):
        Y=[]
        for row in open('charge%d.dat'%n):
            fields=row.split()
            Y.append([arb(fields[j]) for j in [4,10,16]])
        total=sum(Y[i][k]*Y[j][k] for i in range(8) for j in range(8) if i!=j for k in range(3))/168
        print('arithmetic on stored data',n,total.str(18))
    return c[0]
def J(u,log):
    return 3*(1-u*u+4*log(.8/(1-.2*u*u)))/8
def delay(alpha):
    def kernel(u):
        f=1-.2*u*u
        return 20*np.expm1(2*alpha*J(u,np.log))/(.8*f)**.25
    return quad(kernel,0,1)[0]
def sensitivity(num):
    alpha=arb(num)/100
    c=arb(1)/5
    N=16384
    z=arb(0)
    for i in range(N):
        u=arb(2*i+1,1)/(2*N)
        f=1-c*u*u
        j=arb(3)/8*(1-u*u+4*((1-c)/f).log())
        z+=40*j*(2*alpha*j).exp()/((1-c)*f).sqrt().sqrt()
    z/=N
    var=z**2/(96*arb.pi()**2)
    assert var>0 and var.rad()<arb('.00001')
    print('derivative and variance enclosure',num,z.str(12),var.str(12))
    return z
def test():
    c=score()
    V=quad(lambda w:w**3*np.exp(-w*w),0,np.inf)[0]/(48*pi*pi)
    assert abs(96*pi*pi*V-1)<1e-12
    rng=np.random.default_rng(32906)
    for num in (5,3):
        a=num/100
        h=1e-5
        g=(delay(a+h)-delay(a-h))/(2*h)
        bound=sensitivity(num)
        assert bound.contains(arb(str(g)))
        y=rng.normal(size=8192)*np.sqrt(V)
        err=.02
        dy=g*y+err*rng.normal(size=len(y))
        def dev(v):
            R=g*g*v+err**2
            return len(y)*np.log(R)+dy@dy/R
        fitted=max(0,((dy@dy)/len(y)-err**2)/g**2)
        print('alpha delay derivative var unit inferred doubledLambda mirror',a,delay(a),g,g*g*V,g*g*V*c,4*g*g*V,2*g*g*V)
        print('AIC fixed fitted mean',dev(V),dev(fitted)+2,dev(0))
        N=.8**.75*np.exp(-2*J(0,np.log)*(a+y))
        temp=1/np.log(1/np.exp(-2*N))
        assert max(abs(temp*N-.5))<1e-12
        print('clock mean T times mean N and rate SD',temp.mean()*N.mean(),N.std(ddof=1))
        print('coherence at exposure 20 predicted empirical SE',np.exp(-200*V),np.cos(20*y).mean(),sem(np.cos(20*y)))
    print('slope unit estimated and mirror',*[j*3.62193649e-6 for j in [1,c,2]])
    t=2;d=.22
    print('null stress vacuum thermal',1/(8*pi*pi*d**4),(pi*t/np.sinh(pi*t*d))**4/(8*pi*pi))
    print('massive cross suppression at mr=4,8')
    from scipy.special import k0,k1
    for y in (4.,8.):
        # derivative d_u d_u' K0/(2 pi) divided by massless derivative at fixed v
        print(y,y*k1(y)+.5*y*y*k0(y))
if __name__=='__main__':test()
