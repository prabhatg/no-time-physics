from ar import np,student
from scipy.special import expn
from scipy.integrate import quad
from flint import arb as A,ctx
ctx.prec=160
a,b=[np.loadtxt(f+'.dat') for f in ['ar','response']]
assert np.array_equal(a[:,:7],b[:,:7])
pred=-2*np.pi*quad(lambda m:expn(1,m)/(48*np.pi**2),0,1/16)[0]
assert abs(pred-(expn(2,1/16)-1)/(24*np.pi))<1e-13
print('gauge prediction',pred)
for c in (0,1):
    for start in (0,3):
        U,V=[z[z[:,2]==c].reshape(8,6,8)[:,start:start+3,:] for z in (a,b)]
        x=U[0,:,5]
        w=(x-x.mean())/sum((x-x.mean())**2)
        eta=2*U[:,:,7]@w
        t=student.ppf(.975,7)/np.sqrt(8)
        G=A(1)/(4*A(str(eta.mean())))
        bounds=[1/(4*A(str(eta.mean()+i*t*eta.std(ddof=1)))) for i in (1,-1)]
        print('cut start, complex G [lo hi] conditional on rounded slope',c,start,*[z.str(10) for z in [G,*bounds]])
        change=2*(V[:,:,7]-U[:,:,7])@w
        h=t*change.std(ddof=1)
        print('paired slopes',change)
        print('delta eta 95% halfwidth, covers, excludes zero',change.mean(),h,abs(change.mean()-pred)<h,abs(change.mean())>h)
