from links import path
from storage import evaluate
from common import *
from scipy.stats import binom
def combined():
    f,w=table('combined','L W route flights delivery phaseNorm both lower upper focus target128 targetHere rawV rawError probeErrorPlus1')
    t=np.r_[4.,np.linspace(5.,6.,97)]
    paths=path(160,t*leg)
    for L in [128,1024]:
        x=np.arange(L+1)-L/2
        weights=binom.pmf(np.arange(L+1),L,.5)
        d=delta*128/L
        angles=angle(d[0]*x)*128/L
        phi=angles[:,None]*x
        norm=sqrt(weights@(4*sin(phi/2)**2)@weights)
        base=angle(.02)*128/L
        target=cos(base/2)**L
        old=cos(angle(.02)/2)**128
        print('L',L,'norm',norm,'target',target,'constant-rms required incl memory',.0001+delta*sqrt(128*L)/2)
        for W in (129,513):
            z=np.arange(W)
            c=sqrt(2/(W+1))*sin(pi*(z+1)/(W+1))
            foc=np.linalg.norm(np.convolve(weights,c))**2
            residual=c**2@exp(1j*base*(z-(W-1)/2))
            v=paths@np.array([1,1,target*residual,target*residual,target])
            unit=exp(1j*base)
            err=abs(paths@np.array([1,1,unit*residual,unit*residual,unit])-unit)
            for route in ('base','swap','asym'):
                pair,_,both=evaluate(route,L,t*leg,afterBoth=True)
                lo=paths[:,4]*np.maximum(0,pair-norm*both)
                hi=paths[:,4]*np.minimum(both,pair+norm*both)
                for i in sorted({0,1,97,np.argmin(lo[1:])+1,np.argmax(abs(v[1:]-target))+1}):
                    w(L,W,route,t[i],paths[i,4],norm,pair[i],lo[i],hi[i],foc,old,target,v[i].real,abs(v[i]-target),err[i])
                if route=='base':print('W',W,'focus',foc,'min joint',min(lo[1:]),'max probe error',max(abs(v[1:]-target)),max(err[1:]))
    f.close()
def ratios():
    def x(source,q,key='minusLogV'):
        return float(next(r for r in data('radiation') if r['source']==source and float(r['q'])==q and r['amplitude']=='1.0' and r['span']=='512')[key])
    f,w=table('ratios','q R thermal changed inferred independent')
    for q in [0.,1e-5,.01,.25,1.]:
        R=x('sphere',q)/x('plus',q)
        hot=x('sphere',q,'warmMinusLogV')/x('plus',q,'warmMinusLogV')
        assert abs(R*(6-5*q)-15*q)<1e-11 and abs(hot-R)<1e-11
        w(q,R,hot,x('sphere',q)/x('arm',q),6*R/(15+5*R),x('sphere',.25)/x('plus',.25))
    f.close()
if __name__=='__main__':combined();ratios()
