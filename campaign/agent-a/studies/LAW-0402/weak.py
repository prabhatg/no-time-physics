"""Alam and Martin, arXiv:2211.08576, on-shell and low-energy to SM at 200 GeV.
Input mt is a trial pole mass. Its reference value 172.5 only defines an
expansion coordinate. Output convention Q=T3+Y and V=lambda*H^4/4.
"""
def weak(mt, alpha=.1180, mb=4.183, mh=125.13, mz=91.1876, da=.027660, gf=1.1663787e-5):
    # Eqs. (1.3)-(1.10). Fractional bottom variation, absolute delta_s x1000.
    t,s,b=mt-172.5,1000*(alpha-.1179),mb/4.18-1
    h,z,a,f=10*(mh-125.25),1000*(mz-91.1876),1e4*(da-.027660),gf/1.1663787e-5-1
    # (3.1)-(3.2)
    lam=.12353343830*(1+1.6823e-3*h-1.488e-4*t-3.5e-7*z-2.2e-7*s+3.4e-7*a
        +1.528e-5*t*t-4.02e-6*t*s+7e-7*h*h-6.1e-7*h*t+3e-7*s*s
        +6.4e-8*h*s+1.9e-7*t**3-7.6e-8*t*t*s+4.5e-5*b+.95*f)
    # (3.5)-(3.10)
    g3=1.1525136966*(1+3.7875e-3*s-3.98e-5*t-1.07e-5*s*s+2.5e-8*h+2.7e-9*z-2.0e-9*a)
    g2=.64683244428*(1+5.735e-5*t-2.295e-5*a+1.558e-5*z-5.97e-6*s-8.5e-7*h
        +1.9e-7*t*t-7.8e-8*t*s+.71*f)
    gy=.35885152738*(1-2.609e-5*t+7.714e-5*a-4.70e-6*z+3.29e-6*s+2.6e-7*h)
    # (3.11)-(3.14)
    yt=.92377763013*(1+6.352e-3*t-7.76e-4*s-2.36e-6*h+8.9e-7*t*t
        -1.23e-6*s*s-1.6e-7*z+2.2e-8*a)
    yb=.0153349059085*(1+1.185*b+.075*b*b-3.3e-3*b*s-6.125e-3*s
        -2.4e-5*t-2.1e-5*s*s-1.5e-7*s**3)
    return gy,g2,g3,yt,yb,lam

if __name__=='__main__':
    import numpy as np
    ref=np.array([172.5,.1179,4.18,125.25,91.1876,.027660,1.1663787e-5])
    s=np.array([.35885152738,.64683244428,1.1525136966,.92377763013,.0153349059085,.12353343830])
    assert np.array_equal(weak(*ref),s)
    print("Alam-Martin benchmark gY,g2,g3,yt,yb,lambda at 200", *s)
    # Verify symmetric one-coordinate differences at the grid center.
    for k,step,want in [(0,1,[-2.609e-5,5.735e-5,-3.98e-5,6.352e-3,-2.4e-5,-1.488e-4+1.9e-7]),
                         (1,.001,[3.29e-6,-5.97e-6,3.7875e-3,-7.76e-4,-6.125e-3-1.5e-7,-2.2e-7]),
                         (2,.0418,[0,0,0,0,.01185,4.5e-7])]:
        d=np.zeros(7)
        d[k]=step
        obs=(np.array(weak(*(ref+d)))-np.array(weak(*(ref-d))))/(2*s)
        assert np.max(abs(obs-want))<1e-14
        print("centered fractional response",k,*("%.8g"%x for x in obs))
    x=np.arange(165.,193.)
    assert np.all(np.diff(weak(x)[3])>0)
    print("unit-step monotonicity diagnostic passed")
