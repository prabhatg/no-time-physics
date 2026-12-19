from ensemble import *
from scipy.optimize import brentq
def probe(k,mu,scale,j=.5):
    # remove one visible color factor, leave all others at original calibration
    base=np.log(P0)-np.array([eig(color(w,j))[3] for w in W])
    def f(b):
        x=k*(W.sum(1)+W[:,1]*scale*b)
        y=np.sqrt(W[:,0])+np.sqrt(W[:,2])
        a=np.sqrt((x-y)**2+4*mu**2)
        return -x-y+np.logaddexp(a,-a)
    p=softmax(base+f(0));r=softmax(base+f(1))
    return (r-p)@counts[:,1]
rows=[]
for mu,amp in product([0,.1,.2],[.5,1,2]):
    f=lambda k:probe(k,mu,amp)
    l=f(.375);r=f(1.)
    c=brentq(f,.375,1.) if l*r<0 else -1
    print('mix scale fundamental replacement coefficient1 root',fmt([mu,amp,l,r,c]))
    rows.append([mu,amp,l,r,c])
save('color.dat',rows)
for j,k in [(.5,.375),(1,1.)]:
    S=collect(jtoggle=j)[1]
    diff=S[:,0]-S0[:,0];D=-diff/2
    p=softmax(np.log(P0)+diff)
    local=[]
    for i,l in product(range(3,8),repeat=2):
        mask=(counts[:,0]==i)&(counts[:,2]==l)
        local.append((p[mask]/p[mask].sum()-P0[mask]/P0[mask].sum())@counts[mask,1])
    x=counts[:,1];root=brentq(lambda c:(softmax(np.log(P0)+diff-2*c*W[:,1])-P0)@x,-2,2)
    print('spin',j,'conditional F range, mean shift, outer fixed range, positive count, contact root',fmt([min(D),max(D),(p-P0)@x,min(local),max(local),sum(np.array(local)>0),root]))
    print('unbroken neutral on',fmt([P0@S0[:,7+int(j==1)],p@S[:,7+int(j==1)]]))
print('heat kernel ratio, ratio of log mean W loops, ratio of log occupation',fmt([1/.375,np.log(P0@np.exp(-W.sum(1)))/np.log(P0@np.exp(-.375*W.sum(1))),np.log(P0@S0[:,8])/np.log(P0@S0[:,7])]))
