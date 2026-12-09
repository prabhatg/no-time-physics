"""Conditional forecasts from bench spectral ratios and material standards."""
from math import cos, log, exp, cosh, sinh, pi, sin, log1p
from scipy.integrate import quad
from scipy.optimize import brentq


def values(mode, case, rival=False):
    L=case.get('length',1.)
    colors=case.get('colors',[1.])
    gs=[1/r-1 for r in colors]
    dts=[2*L*log1p(g)/g if abs(g)>1e-13 else 2*L for g in gs]
    des=[-2*log(r) for r in colors]
    tau=sum(dts)
    if mode=='two':
        tau = 2*L*len(gs) if rival else tau
        return [(1+cos(.62*tau))/2, exp(-.28*tau)]
    if mode=='far':
        return [tau if rival else sum(t/r for t,r in zip(dts,colors))]
    if mode=='echo_color':
        return [colors[-1]**2 if rival else 1.]
    if mode=='accelerometer':
        return [gs[0]/L*(1. if rival else colors[0])]
    if mode=='rod_radar':
        return [dts[0]/2 if rival else L]
    if mode=='reunion':
        return [2*L*len(gs) if rival else tau]
    if mode in ('lab_time','lab_x'):
        eta=0.; t=x=0.
        for g,du in zip(gs,des):
            if not g:
                t+=2*L*cosh(eta); x+=2*L*sinh(eta)
            else:
                t+=L/g*(sinh(eta+du)-sinh(eta))
                x+=L/g*(cosh(eta+du)-cosh(eta))
            eta+=du
        if rival: t=tau*cosh(eta); x=tau*sinh(eta)
        return [t if mode=='lab_time' else x]
    if mode=='snapshot':
        return [L if rival else L/cosh(sum(des))]
    if mode=='fuel':
        return [1-exp(-abs(sum(des)) if rival else -sum(abs(d) for d in des))]
    heat=0.; phase=0.; sink=0.; work=0.
    if mode in ('warm','echo_phase','shutter','dilation','sink'):
        sign=1
        gain=.60
        for step,(heat_in,dt) in enumerate(zip(case['doses'],dts)):
            heat = heat_in if rival else heat+heat_in
            work+=heat_in
            if mode=='shutter' and step==len(dts)-1:
                target=case['gate_phase']
                def angle(t): return .62*(t+gain*heat*(-__import__('math').expm1(-.45*t))/.45)-target
                return [brentq(angle,0,dt) if angle(dt)>=0 else -1.]
            leaked=heat*(-__import__('math').expm1(-.45*dt))
            phase+=sign*.62*(dt+gain*leaked/.45)
            if mode=='echo_phase' and step==0: sign=-1
            heat-=leaked
            sink+=leaked
        if mode=='warm': return [cos(phase), exp(-.28*tau)]
        if mode=='echo_phase': return [sin(phase)]
        if mode=='dilation': return [1+.18*heat+.035*heat*heat]
        if mode=='sink': return [sink]
    if mode=='curved_lapse':
        # Static lapse 1+q*x*(1-x), x is fractional rod mark. Both endpoints unity.
        q=0 if rival else 4*(case['mid_ratio']-1)
        if abs(q)<1.e-12: return [2*L]
        from math import atanh,atan,sqrt
        h=1+q/4
        if q>0: integral=2*atanh(.5*sqrt(q/h))/sqrt(h*q)
        else: integral=2*atan(.5*sqrt(-q/h))/sqrt(h*(-q))
        return [2*L*integral]
    if mode=='scale_clocks':
        # Global geometric scale and propagation speed change in lockstep.
        r=colors[0]; g=1/r-1; interval=2*case['anchor_T']*(log1p(g)/g if g else 1.)
        if rival: interval*=case['scale_knob']
        return [(1+cos(.62*interval))/2,exp(-.28*interval)]
    if mode=='scale_rod':
        return [case['anchor_L']*(1 if rival else case['scale_knob'])]
    if mode=='medium':
        # Data comprise operating transit and independent index bench.
        return [(1 if rival else case['index_bench'])*2*case['survey_L']/case['transit']]
    if mode=='layers':
        n1,n2,m1,m2=case['bench']
        red,blue=case['travel_half']
        if rival: return [red/n1]
        if abs(n1*m2-n2*m1)<.00001: return [-1.]
        return [((m2-m1)*red+(n1-n2)*blue)/(n1*m2-n2*m1)]
    raise KeyError(mode)
