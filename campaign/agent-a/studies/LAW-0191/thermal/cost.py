"""Additional finite-box planning and normalization diagnostics."""
from math import acosh,asinh,sinh,cosh,ceil,pi
import csv
with open("slopes.csv") as fd:
    rows=list(csv.DictReader(fd))
for t in (16,32,64,128):
    at=[r for r in rows if float(r['Mt'])==t]
    a={(r['alpha'],r['poles'],r['c']): r for r in at if r['halfcut']=='0'}
    speed=['v0','v05','v1']
    delta=max(abs(float(a[r['alpha'],r['poles'],r['c']][k])-float(r[k])) for r in at for k in speed)
    print('Mt',t,'max UV change %.8g'%delta)
    for c in ('1','1.02'):
        for poles in ('0','1'):
            b=[r for r in at if r['poles']==poles and r['c']==c]
            v=[float(r[k]) for r in b for k in speed]
            f=[float(r['f0']) for r in b]
            print('c',c,'series',poles,'v %.8g %.8g f0 %.8g %.8g'%(min(v),max(v),min(f),max(f)))
            if t>=64: assert max(abs(x-1) for x in v)<.01 if c=='1' else min(v)>1.01
print('free winding margin in M units',acosh(100)/2)
print('m alpha M_over_Mkin BW_at_betaM18 Zratio sites')
for m,g in zip((.1,.05,.025,.0125),(.877520,.773474,.695846,.633458)):
    M=2*asinh(m)
    for al in (1/32,1/16,1/8):
        b=al*al/4
        L=ceil(10.792*2/(M*al))
        T=2*ceil((4.513/b+acosh(100)/2)/M)
        print(m,al,'%.10g %.8g %.8g %.5g'%(
            M*(cosh(M)+2)/(3*sinh(M)),18*b,(2-b)*al**3*g*g/(30*pi),T*L**3))
