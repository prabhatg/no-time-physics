"""Numerical summary transfer. All units SI except where labelled."""
from math import pi,sqrt,exp,log,ceil,hypot,sin,cos,atan2
import csv
from statistics import NormalDist
from fringes import scans,fit
h=6.62607015e-34
H=h/(2*pi)
F=2.207e-25*9.8
P=299792458*F/2
J=sqrt(pi*P/(3*H))/log(2)
z=NormalDist().inv_cdf(.975)
def floor(d,eta=.9,B=J):
    w=eta*F*d*1e-6/H
    return w*w/(B+sqrt(B*B-w*w))
def required(d,D):
    w=F*d*1e-6/H
    j=(D*D+(.9*w)**2)/(2*D)
    return j,ceil((j/J)**2),sqrt(2*J*D-D**2)/w,J/j
if __name__=='__main__':
    print('F N %.9g P W %.9g record cap per s %.10g'% (F,P,J))
    for d in (3.9,1.9):
        w=F*d*1e-6/H
        print('d um',d,'nominal Hz %.8f floor /s %.10g at full %.10g'%(w/(2*pi),floor(d),floor(d,1)))
        print('1MHz label-free coherent countermodel')
        B=P/h/1e6
        print('rate %.8g loss %.9g response %.12g'%(B,2*B*sin(w/(2*B))**2,B*sin(w/B)/w))
    for C0 in (1,.5):
        top=(1+log(2*C0))/floor(3.9)
        print('Xu fitted crossing C0 %.2f tau_max %.9g z %.7g lnLR smooth/cap %.6g reference power %.7f'%(C0,top,(8.4-top)/.4,.5*((8.4-top)/.4)**2,NormalDist().cdf((8.4-top)/.4-z)))
        print('Jmin Kmin max eta bits at lower endpoint',required(3.9,(1+log(2*C0))/(8.4-.4*z)))
    print('late scan fixed-frequency tests. Unknown common error scale.')
    for name,series in scans().items():
        data=series[-1]
        d,ref=(3.9,12700) if name=='Xu' else (1.9,38700/(2*pi))
        cap=exp(-floor(d)*min(x[0] for x in data))
        for wt in (False,True):
            t,amp,ss,p,low=fit(data,ref,wt,cap)
            print('%s w=%d t %.6g amplitude %.7g p upper %.7g cap %.7g C lower %.7g'%(name,wt,t,amp,p,cap,low))
            if low>0: print('conditional Jmin Kmin max eta bits from lower amplitude',required(d,-log(low)/data[0][0]))
        print('illustrative point requirement, Panda archive or Xu rounded refit',required(d,-log(.027050413701661783 if name=='Panda' else .06757)/data[0][0]))
    print('Xu panel B last contrast (separate check, no pooling)')
    rows=[row for row in csv.DictReader(open('Xu2b.csv')) if row['T_ms']=='0.516']
    last=rows[-1]
    t,C,s=[float(last[k]) for k in ['tHold_ms','contrast','contrast_1sigmaerr']]
    top=exp(-t*1e-3*floor(3.9))
    print('t_ms %.7g C %.7g err %.6g cap %.7g conditional z %.5g'%(t,C,s,top,(C-top)/s))
    print('Xu Fig2c distances (um) tau(s) cap floor(/s) min rate(/s) Kmin max eta bits, at fitted point, transfer assumed')
    for row in list(csv.reader(open('Xu2c.csv')))[1:]:
        d,t=map(float,row)
        print('%.5f %.5f %.8g %.8g %d %.6g %.7g'%(d,t,floor(d),*required(d,(1+log(2))/t)))
    print('early short scan, band search .6 to 1.4 nominal, free phases offsets')
    for key,series in scans().items():
        ref=F*(3.9 if key=='Xu' else 1.9)*1e-6/h
        for data in series[:3]:
            # Descriptive local least-squares maxima. No inserted phase count.
            best=min((fit(data,k)[2],k) for k in range(int(.6*ref),int(1.4*ref)+1,10))[1]
            best=min((fit(data,k)[2],k) for k in range(best-10,best+11))[1]
            print(key,'%.4fs %dHz response %.6g'%(data[0][0],best,best/ref))
    print('Controls. Regular impulses at random offset. Visibility deficit at half period')
    x=F*3.9e-6/(H*J)
    print('Xu %.8g at cap, delta %.10g'%(x,2*sin(x/4)**2))
    for a in (0.5,1):
        print('quarter turn %.1f regular %.8g Poisson %.8g'%(a,hypot(1-a,a),exp(-a)))
    roots=[complex(cos(a),sin(a)) for a in (pi/6,5*pi/6,3*pi/2)]
    probs=[4/9+2/(3*sqrt(3)),4/9-2/(3*sqrt(3)),1/9]
    for k in (1,2,3):
        g=3*(sum(p*x**k for p,x in zip(probs,roots))-1)
        assert abs(g-k*(-1+1j))<1e-12 and min(probs)>0
        print('B=3r witness k %d (Re,Im) %.5f %.5f'%(k,g.real,g.imag))
