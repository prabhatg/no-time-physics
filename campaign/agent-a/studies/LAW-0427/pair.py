from network import *
from scipy.stats import binom
from scipy.linalg import norm
def near(x,y):
    assert np.allclose(x,y,rtol=0,atol=3e-13),(x,y)
hs=[system(1),system(-1)]
rng=np.random.default_rng(427)
for j in range(2):
    V=I-2*np.outer(I[5-j],I[5-j])
    near(V@hs[0]@V,hs[1])
    near(V@J[:,j],J[:,j])
    for k in range(50):
        ts=rng.uniform(0,7,6)
        ops=[kick(j,x) for x in rng.uniform(-4,4,5)]
        near(*[word(h,ts,ops) for h in hs])
print("100 one-port words and two exact sign intertwiners checked")
rates=[]
for sign,h in zip([1,-1],hs):
    print('sign',sign)
    near(go(h,np.pi)@A,1j*B)
    near(np.linalg.eigvalsh(h),[-1.5,-1,-.5,.5,1,1.5])
    for t in np.linspace(0,2*np.pi,201):
        z=go(h,t)@A
        x=np.sin(t/2)**2
        near(abs(J.T@z)**2,[1.5*x*(1-x)**2,1.5*x*x*(1-x)])
        near(abs(B@z)**2,x**3)
    p=K.T@h@K
    f=g/np.sqrt(2)
    v=np.diag([f,(1+sign)/2,f],1)
    near(p,v+v.T)
    near((p@p@p)[3,0],3*(1+sign)/16)
    n=norm(J.T@h@K,2)
    near(n*n,3/8+(1-sign)/2)
    print('norm %.9f third moment %.9f deleted transfer probability at pi %.9f'%(n,abs((p@p@p)[3,0]),abs(go(p,np.pi)[3,0])**2))
    amp=word(h,times,[kick(0),kick(1)])
    w=np.sqrt(2)*(71+12*np.sqrt(3))/256
    near(amp,1j*(w+sign*27/64))
    rates.append(abs(amp)**2)
    print('two kicks probability %.10f'%rates[-1])
    # An adversarial corner sweep is only a cross-check of the analytic bound.
    from itertools import product
    vals=[]
    for x in product([-1,1],repeat=5):
        t=np.array(times)+.005*np.array(x[:3])
        ops=[kick(i,np.pi+.01*x[3+i]) for i in range(2)]
        vals.append(abs(word(h,t,ops))**2)
    print('timing and phase corners %.9f %.9f'%(min(vals),max(vals)))
print('contrast %.10f'%(rates[0]-rates[1]))
# 1.5 * .015 + .02 + .003 * (7*pi/6+.015) < .054 amplitude
assert 1.5*.015+.02+.003*(sum(times)+.015)<.054
lo=(np.sqrt(rates[0])-.054)**2-.03
hi=(np.sqrt(rates[1])+.054)**2+.03
print('guaranteed bypass lower %.9f cut upper %.9f'%(lo,hi))
assert lo>.73 and hi<.05
for n in range(1,100):
    options=[(k,binom.sf(k-1,n,.05),binom.cdf(k-1,n,.73)) for k in range(1,n+1)]
    if any(max(p,q)<=.001 for k,p,q in options):
        for k,p,q in options:
            if max(p,q)<=.001:print('robust fixed threshold n %d k %d false bypass %.10g false cut %.10g'%(n,k,p,q))
        break
