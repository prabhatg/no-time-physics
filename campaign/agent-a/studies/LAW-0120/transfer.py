"""Conditional transfer to kinematics and linear far-field strain."""
from stations import *
def run():
    q=5/3;M=3;E=6-q
    C=measure(init(state(4)),4)[1]
    rows=[]
    def F(mu,e,p):return (1-mu**2)*p*p/(e-mu*p)
    for mu,polarity in product([0.,.6,-.6],[1,-1]):
        plus=[]
        for A in [1,-1]:
            early=late=impulse=0.
            for b in [1,-1]:
                p=(1+A*b*C)/2
                k=polarity*b*q
                heat=sqrt(M**2+2*M*q)-M
                check([E*E-k*k,(M+q)**2-k*k],[16,(M+heat)**2])
                for beta in [-.6,0.,.6]:
                    def boost(e,k):return np.array([e-beta*k,k-beta*e])/sqrt(1-beta**2)
                    check(boost(6,0),boost(E,-k)+boost(q,k))
                    check(boost(M,0)+boost(q,k),boost(M+q,k))
                first=F(mu,E,-k)+F(mu,q,k)
                last=F(mu,E,-k)+F(mu,M+q,k)
                early+=p*first;late+=p*last;impulse+=p*k
                rows.append(dict(mu=mu,polarity=polarity,A=A,B=b,conditional=p,packet=k,
                    daughter=-k,internal=heat,bulk=q-heat,retarded=2*(1-mu*polarity*b),
                    early=first,late=last,parallel=last/2,orthogonal=-last/2))
            check(impulse,A*polarity*q*C)
            plus.append(np.array([early,late]))
        contrast=plus[0]-plus[1]
        if mu==0:check(contrast,[0,0])
        else:assert contrast[0]*mu*polarity>0 and contrast[1]*mu*polarity<0
        print('mu polarity early and late differences',mu,polarity,*contrast)
    write('gravity',rows)
    print('mean signed momentum given +',q*C,'internal gain',heat)
    # Smooth compact perturbations permit a Fourier component along z with Qxx nonzero.
    for w in [0.,1.,2.]:
        for x in [0.,.3]:
            perturb=np.array([[-x*x,w*x],[w*x,-w*w]])
            check(np.array([w,x])@perturb,[0.,0.])
            if w==1 and x==0:check(perturb[1,1],-1.)
if __name__=='__main__':run()
