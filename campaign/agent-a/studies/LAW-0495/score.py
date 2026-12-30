"""Frozen comparison and marked sensitivity calculations. Energies in eV."""
from math import pi,sqrt,hypot,erfc,log,exp
from statistics import NormalDist
import csv
rows={r['id']:r for r in csv.DictReader(open('inputs.csv'))}
def value(k):return float(rows[k]['value'])
def err(k):return hypot(float(rows[k]['err'] or 0),float(rows[k]['err2'] or 0))
c,e,me,mu=[value(k) for k in ('c','e','electron','muon')]
hb=value('h')/(2*pi*e)
q=2/(3*value('alphaInv'))
cut=NormalDist().inv_cdf(1-.0125/2)
def orbit(m,g,r,scale=1):
    t=scale*hb/m
    p=sqrt(g*g-1)
    b=c*p/r
    z=b*t
    dr=p*p*z*z/(1+z*z)
    watt=m*e*dr/t
    turn=watt/e*(2*pi*g/b)
    # Alternative direct Lienard orbit formula with beta^3 retained
    base=2*pi*hb*q*c*p**3*g/r
    assert abs(turn/base*q*(1+z*z)/scale-1)<2e-14
    return t,z,dr,watt,turn,base
def report(k,expected,sd0=0):
    d=hypot(err(k),sd0)
    z=(value(k)-expected)/d
    print('%s z %+.8g p %.9g half-band %.10g'%(k,z,erfc(abs(z)/sqrt(2)),d*cut))
    return d
if __name__=='__main__':
    print('Compton T %.10g s QED coefficient %.12g QED T %.10g s ratio %.10g'%(hb/me,q,q*hb/me,1/q))
    pred=value('reference')/q
    scale=value('track')/pred
    print('Project 8 predicted %.10g fW, observed %.5g, ratio %.9g, environment multiplier required %.10g'%(pred,value('track'),1/scale,scale))
    print('conditional scale %.10g +/- %.10g vs charged ratio %.8g'%(scale,err('track')/pred,scale/q))
    print('LEP 91 GeV')
    E=value('beam')*1e9
    g=E/me
    t,z,dr,W,turn,base=orbit(me,g,value('bend'))
    print('gamma %.10g bT %.9g excess %.10g P W %.10g turn GeV %.10g vs %.10g'%(g,z,dr,W,turn/1e9,base/1e9))
    print('RF factor %.10g conditional extra fraction %.10g tune normalized interval [%.10g,%.10g]'%(turn/1e9/value('rf'),q*value('band'),q*(1-value('band')),q*(1+value('band'))))
    for scale0 in [1,q]:
        print('muons scale %.10g'%scale0)
        g=value('boost')
        t,z,dr,W,turn,base=orbit(mu,g,value('muR'),scale0)
        K=value('mu0')
        print('T %.9g s bT %.9g R-1 %.10g P %.9g W loss eV/turn %.10g lifetime shift s %.9g loss eV/mean life %.10g'%(t,z,dr,W,turn,-K*1e-6*dr/(1+dr),W/e*g*K*1e-6/(1+dr)))
        print('6m-8m R-1',*[format(orbit(mu,g,x,scale0)[2],'.8g') for x in [6,8]])
    print('two sided .0125 critical %.8f'%cut)
    for key in ['plus','minus']:
        sd=report(key,K,err('mu0'))
        lo=value(key)-cut*sd
        d=K/lo-1
        def bound(g):
            return sqrt(d/(g*g-1-d))*value('muR')/c/sqrt(g*g-1)
        print('conditional rate upper %.10g inferred T ceiling s %.10g (fixed boost) power shift at threshold in sigma %.9g'%(d,bound(g),K*d/(1+d)/sd))
    print('mass')
    sd=report('mass',0)
    print('mass coefficient interval %.12g %.12g'%(1-value('mass')-cut*sd,1-value('mass')+cut*sd))
    t0=value('baseline')/c*1e9+value('rotation')
    print('ICARUS one-way reference %.12g ns, calibrated time %.12g ns, distance residual %.10g +/- %.10g m'%(t0,t0-value('lead'),-c*value('lead')*1e-9,c*err('lead')*1e-9))
    report('lead',0)
    print('fractional spatial residual %.10g +/- %.10g'%(-c*value('lead')*1e-9/value('baseline'),c*err('lead')*1e-9/value('baseline')))
    # Steady sector identical for all memory times. Clocks here are external.
    assert abs(t0-2439096.08)<.01
    print('exploratory same-dose clock and range')
    for label,en in [('electron',me),('muon',mu)]:
        print(label,'if H=.01, excess seconds %.10g radar bias m %.10g phase rad %.10g'%(hb/en*.01,c*hb/en*.005,.01))
    print('proper Sagnac sign check residual if omitted m %.9g'%(c*value('rotation')*1e-9))
if __name__=='__main__':
    print('LEP Table 20 secondary transfer. No pooling')
    for row in csv.DictReader(open('lep.csv')):
        E=float(row['GeV'])*1e9
        t,z,dr,W,turn,base=orbit(me,E/me,value('bend'))
        print('%s z %+.6f W GeV %.8g em GeV %.8g RF multiple %.8g'%(row['fill'],float(row['deltaMeV'])/float(row['total']),turn*1e-9,base*1e-9,turn*1e-9/value('rf')))
