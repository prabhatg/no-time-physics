from math import pi,sin,cos,log,comb
def transfer(z,c):
    return (1-z**16)*(1-z*z)/(1-2*c*z+z*z)
def gapped(c,q):
    x=320*q/(2*log(1.25)+128*320*q)
    return .5*transfer(.8-x/400,c)+sum(transfer(.8-j*j/400,c)/34 for j in range(1,18))
def merged(c,q):
    u=.5*q/(2*log(2)+291*q)
    return sum(comb(34,j+17)*transfer(.5-(1+j*j)*u,c)/2**33 for j in range(-16,17,2))
def charged(c,q):
    return 1/(.01+1.5*(1-(1-q/6)*(2+c)/3))
for n in (1,4,8):
    k=2*pi*n/16
    for f in [charged,gapped,merged]:
        temporal=f(cos(k),0)
        spatial=f(1,4*sin(k/2)**2)
        print(n,f.__name__,'%.9f %.9f ratio %.9f'%(temporal,spatial,temporal/spatial))
        assert (abs(temporal/spatial-1)<1.e-9)==(f==charged)
