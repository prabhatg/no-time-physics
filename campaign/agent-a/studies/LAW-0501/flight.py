"""Wertz Fig 1e pixel centers and text. Velocity in micrometres/ps. Exploratory rigid encounter."""
from math import pi,cos,sin,acos,sqrt,hypot,log
from statistics import NormalDist
K=1.5
# eV detunings expressed in meV. x=-16 at 977, 8 at 1109.5.
# y=308.5 at 0 and 158.5 at 4. Coordinates of the six visible green markers.
xy=[(985.5,147.5),(1026.5,177.5),(1048.5,196),(1048.5,207.5),(1065.5,214.5),(1065.5,224)]
rows=[((x-1065.33)*24/132.5,(308.5-y)/37.5) for x,y in xy]
rows+=[(3.,1.8)]
def mode(d,g,eta):
    if not eta:
        r=hypot(d,2*g)
        return (d-r)/2,(1-d/r)/2
    x=eta*d/(2*g)
    theta=acos(cos(eta)*cos(x))
    return d/2-g*theta/eta,(1-cos(eta)*sin(x)/sin(theta))/2
def reduce(d,g=7.5,eta=0,K=K):
    # Flat stored excitation. Determine photon kinetic energy from measured ejection kinetic energy.
    initial=mode(d,g,eta)[0]
    low,high=0.,4*g
    assert mode(d+high,g,eta)[0]>initial+K
    for i in range(70):
        m=(low+high)/2
        if mode(d+m,g,eta)[0]>initial+K:high=m
        else:low=m
    t=(low+high)/2
    final,p=mode(d+t,g,eta)
    assert abs(final-initial-K)<1e-10
    if eta==0:
        X=-initial
        assert abs(t-K*(2*X+d-K)/(X-K))<1e-10
    return p*sqrt(t/K)
def data():
    v0=(rows[4][1]+rows[5][1])/2
    # Zero detuning controls the scale of each fit. Treat the two nearly-zero x as zero.
    print('zero control %.6f'%v0)
    print('delta vobs Q_small Q_finite halfExchange H_shape H_max')
    comp=[]
    for i,(d,v) in enumerate(rows):
        p=mode(d,7.5,0)[1]
        q=v0*sqrt(2*p)
        qf=v0*reduce(d)/reduce(0)
        encounter=v0*reduce(d,eta=pi/4)/reduce(0,eta=pi/4)
        mh=v0*sqrt(.5/(1-p))
        # H at fixed parabolic mass even for X=.01 me and mC arbitrarily small
        hmax=sqrt(2*K*1.602176634e-22/(.01*9.1093837e-31*(1-p)))/1e6
        print('%.4f %.5f %.5f %.5f %.5f %.5f %.5f'%(d,v,q,qf,encounter,mh,hmax))
        if i not in (4,5):comp.append([v-q,v-qf,v-encounter,v-mh])
    print('five transfer rms',*['%.5f'%sqrt(sum(x*x for x in v)/5) for v in zip(*comp)])
    # digitization and uncalibrated g/K sensitivity, not a confidence interval
    print('sensitivity envelopes of Q and finite encounter')
    for i,(d,v) in enumerate(rows):
        if i in (4,5): continue
        wid=.37 if i!=6 else 0
        print(i,end=' ')
        for eta in (0,pi/4):
            vs=[(v0+u)*reduce(d+w,g,eta,k)/reduce(0,g,eta,k) for g in (6.,7.5,9.) for k in (1.,1.5,2.) for u in (-.054,.054) for w in (-wid,wid)]
            print('%.4f..%.4f'%(min(vs),max(vs)),end=' ')
        print('observed %.4f'%v)
    for eta in (0,pi/4):
        e,p=mode(15,7.5,eta)
        print('gap at one splitting %.8f, p %.8f'%(15-2*e,p))
    z=NormalDist().inv_cdf(1-.05/6)+NormalDist().inv_cdf(.9)
    print('required gap sd for 90pct design %.6f meV'%((sqrt(2)*15-20)/z))
    print('required velocity sd for 90pct at largest negative detuning %.6f'%(abs(comp[0][1]-comp[0][2])/z))
    # Even if mixing almost unchanged, broadband spatial transport need not be unchanged.
    print('BODIPY end ratio %.6g, independent working z %.6g'%(0.65/.12,(.65-.12)/hypot(.20,.01)))
if __name__=='__main__':data()
