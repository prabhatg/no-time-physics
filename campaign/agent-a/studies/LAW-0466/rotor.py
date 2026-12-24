"""A prepared CP-odd rotor as an energy reservoir, not a net-charge generator."""
from exchange import *
I=100 # inverse threshold units, threshold 1
def energy(j):return F(j*j,2*I)
def steps(j):
    i=j
    n=0
    heat=F(0)
    while True:
        allowed=[z for z in (-1,1) if energy(j)-energy(j-z)>1]
        if not allowed:break
        assert len(allowed)==1
        z=allowed[0]
        heat+=energy(j)-energy(j-z)-1
        j-=z
        n+=z
    assert energy(i)==energy(j)+abs(n)+heat
    assert n+j==i
    return n,j,float(heat)
if __name__=='__main__':
    for j in [-160,-100,0,100,160]:
        out('initial spin signed extent final spin spare energy',j,*steps(j))
    assert steps(160)[0]+steps(-160)[0]==0
    # Test resources required by a chosen charge yield, no origin of bias assumed
    y=8.6e-11
    for q in [1,1.15,1.5,2]:
        tau=depth(reversal(5.36))
        a=(148+17*c)/165
        rem=exp(-a*tau*(q**7-1))
        required=y/(rem*(c-loss(tau)))
        out('Ti/Ts, required net per entropy, bias for gross .001',q,required,required/.001)
    # Suppression not selection: common entropy multiplication
    for dilution in [1,2,10]:
        y0=1.e-9
        A=y0/dilution
        out('dilution, final baryon yield and ratio',dilution,c*A,u*A/(c*A))
