"""Family 1, retrospective figure reading. Python 3 standard library."""
from math import cos, pi, sqrt, prod, acos
from cmath import exp
from itertools import permutations, product
from statistics import mean
from fractions import Fraction as F

# Menssen et al. arXiv 1609.09804 pp.5,19. 1224x1584, y from page top.
# Fig.4b y axis calibrated from labeled .005 and .025 ticks.
steps = (0,.2,.5,1,1.5,1.8,2)
Y = (469.7,489.1,526.9,553.3,508.6,481.1,492.2)
bars = (10.7,10.5,9.6,8.7,9.8,10.6,10.4)
Y0,Y1 = 659.2,490.0
scale=.020/(Y0-Y1)
def hz(y):
    return .005+(Y0-y)*scale

# Fig.17 row-major panels. Input pairs 110,101,011; outputs 110,101,011.
# lower and upper rate ticks, followed by y coordinates in phase order.
ruler = ((456.5,329.5),(652.5,525.5),(848.5,721.5))
curves = [
(22,25,[402,393,412,377,358,373,401]),
(19,22,[400,401,444,410,371,382,407]),
(16,22,[393,401,415,390,368,376,395]),
(29,31,[583,565,578,582,610,625,632]),
(21,24,[588,570,574,583,619,620,610]),
(22,25,[563,557,576,600,613,586,587]),
(27,28,[795,795,802,810,812,824,818]),
(21.5,22.5,[778,787,781,794,798,808,812]),
(22,23,[775,764,773,791,781,792,795])]
def pairs(j,shift=0):
    for i,(lo,hi,row) in enumerate(curves):
        bottom,top=ruler[i//3]
        yield lo+(hi-lo)*(bottom-row[j]-shift)/(bottom-top)
def eff(j,shift=0):
    return prod(pairs(j,shift))**(1/6)
def corrected(j,shift=0):
    return hz(Y[j]+shift)/eff(j,-shift)
def contrast(r):
    return (r[0]+r[-1])/(2*r[3])
def rms(r):
    return sqrt(mean(v*v for v in r))
def pole(a,b,c):
    return (2-a-b-c+2*(a*b+a*c+b*c-a*b*c))/9
def quant(phase):
    return (1.25+.5*cos(phase))/9

def direct(phase):
    # Distinct output 1,1,1. Fourier convention U[row,column]=omega^(row*column)/sqrt(3).
    # Gram diagonal 1, upper entries (01,12,02)=(1/2, 1/2, exp(-i*phase)/2).
    W=exp(2j*pi/3)
    G=[[1,.5,.5*exp(-1j*phase)],[.5,1,.5],[.5*exp(1j*phase),.5,1]]
    P=list(permutations(range(3)))
    amps={x:prod(W**(i*j)/sqrt(3) for i,j in enumerate(x)) for x in P}
    v=sum(amps[x]*amps[y].conjugate()*prod(G[b][a] for a,b in zip(x,y)) for x in P for y in P)
    assert abs(v.imag)<1e-12
    return v.real

if __name__=='__main__':
    a=F(1,4)
    T=(3*a*a-a**3)/2
    assert T==F(11,128)
    print('Re T one pole',T,'P111',pole(a,a,a),'cos phase',float(T*8))
    phase=acos(float(T*8))
    print('predicted absolute principal angle rad %.8f'%phase)
    assert abs(direct(phase)-pole(a,a,a))<1e-12
    for i in range(101):
        angle=2*pi*i/100
        assert abs(direct(angle)-quant(angle))<1e-12
    print('Fourier 36-term checks 102, all within 1e-12')
    raw=[hz(y) for y in Y]
    norm=mean(eff(j) for j in range(7))
    corr=[corrected(j)*norm for j in range(7)]
    print('phase/pi raw_mHz half_bar_mHz efficiency_proxy corrected_mHz')
    for j,phi in enumerate(steps):
        print('%.1f %.4f %.4f %.6f %.4f'%(phi,1000*raw[j],bars[j]*scale*1000,eff(j)/norm,1000*corr[j]))
    for name,V in [('raw',raw),('proxy',corr)]:
        hi=(V[0]+V[-1])/2
        lo=V[3]
        A=(hi+lo)/2
        B=(hi-lo)/2
        train=mean([V[0],V[3],V[-1]])
        test=(1,2,4,5)
        print('%s hi %.6f lo %.6f ratio %.6f difference_mHz %.5f contrast %.6f'%(name,hi,lo,hi/lo,1000*(hi-lo),B/A))
        print('interior rms mHz constant %.6f attenuated_cosine %.6f'%(
            1000*rms([V[j]-train for j in test]),
            1000*rms([V[j]-A-B*cos(pi*steps[j]) for j in test])))
    for d in (2,4,8):
        print('worst pixel shifts',d,'min adjusted ratio %.6f'%((corrected(0,d)+corrected(6,d))/(2*corrected(3,-d))))
    # Extra sensitivity. An independent bound on all a,b,c within .105 of 1/4
    # would correspond to pair probabilities within 6% with perfect calibration.
    # Multi-affine F has its extrema on vertices of this box.
    box=(.25-.105,.25+.105)
    vals=[pole(*v) for v in product(box,repeat=3)]
    print('6 percent pair stress P111 range %.7f %.7f max ratio %.7f'%(min(vals),max(vals),max(vals)/min(vals)))
    print('at arbitrary independent 3pct per input or output gains times box %.7f'%((1.03/.97)**6*max(vals)/min(vals)))
    print('ideal ordinary ratio %.7f actual gain ratio required on constant model %.7f'%(quant(0)/quant(pi),contrast(raw)))
    print('proxy max ratio assuming 6pct pair box %.7f'%(max(vals)/min(vals)*(1.06/.94)**1.5))
    # Uniform phase-independent background added to a scaled P111.
    # Fit only 0,2pi vs pi; nuisance solution tests positivity.
    for name,V in [('raw',raw),('proxy',corr)]:
        hi=(V[0]+V[-1])/2
        lo=V[3]
        g=(hi-lo)/(quant(0)-quant(pi))
        bg=lo-g*quant(pi)
        assert min(g,bg)>0
        print('%s affine ordinary scale %.7f Hz offset %.6f mHz'%(name,g,1000*bg))
