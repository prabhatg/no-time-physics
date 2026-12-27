"""Check the four-site experiment and two order-tag rivals by power series.
Couplings in cycles/us, LT LB RT RB from arXiv:2303.02170 Table S2.
"""
from math import pi

chips = {"zero": (11.879,11.792,11.587,11.734),
         "pi": (11.781,11.884,11.736,11.238)}

def walk(g, flux, swaps, size, terms=36):
    # Sites j=0,1,2,3 are L,T,R,B, repeated. Four sites give no memory,
    # eight give a parity record. A large ring approximates an infinite lift.
    a,b,c,d = g
    edge = [a,(-1 if flux else 1)*c,d,b]*(size//4)
    x = 2*pi*swaps/sum(g)
    v = [1.]+[0.]*(size-1)
    s = v.copy()
    for k in range(1,terms+1):
        v = [-1j*x/k*(edge[i-1]*v[i-1]+edge[i]*v[(i+1)%size]) for i in range(size)]
        s = [z+y for z,y in zip(s,v)]
    assert abs(sum(abs(z)**2 for z in s)-1)<1e-12
    return sum(abs(z)**2 for z in s[2::4])

for name,g in chips.items():
    vals = [walk(g,0,1,4),walk(g,1,1,4)]
    print(name, 'tau ns %.6f'%(1000/sum(g)))
    print('unmarked plus/minus %.8f %.8f'%tuple(vals))
    for m in (8,128):
        p = walk(g,0,1,m)
        assert abs(p-walk(g,1,1,m))<1e-12
        if m==8:
            assert abs(p-sum(vals)/2)<1e-12
        else:
            assert abs(p-walk(g,0,1,256,44))<1e-12
        grid=[walk(g,0,h/100,m) for h in range(95,106)]
        print('sites %d p %.8f grid min %.8f max %.8f'%(m,p,min(grid),max(grid)))
        # Unit-swap generator row sum bounds the probability derivative
        # for a projector on a normalized pure state by its spectral radius.
        lip=4*pi*max(g)/sum(g)
        print('continuum probability floor %.6f'%(min(grid)-lip*.005-1e-10))
    if name=='pi':
        print('tag overlap at reported cap %.8f'%((sum(vals)-.10)/(vals[0]-vals[1])))
