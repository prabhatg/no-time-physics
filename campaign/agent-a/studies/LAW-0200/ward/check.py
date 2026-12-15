"""Second evaluation. Real receiver coordinate and two folded spectator axes."""
from flint import arb as A, ctx
ctx.prec = 210
rows = iter(open('front.log'))
for W in (8,12,16,24,32,48,64):
    n = W//4
    L = 16*n
    h = A.pi()/W
    for kind in (1,0):
        energies = []
        for i in range(L//2+1):
            s = (A.pi()*i/L).sin()**2
            b = (3*(h.sinh()**2+s)/(3-2*s)).sqrt().asinh()
            z = (b/h)**2-1 if kind else s/h**2
            energies.append((z,2 if 0<i<L//2 else 1,(2*A.pi()*i*n/L).cos()))
        spectators = []
        for j,(y,l,_) in enumerate(energies):
            for k,(z,m,_) in enumerate(energies[:j+1]):
                spectators.append((1+y+z,l*m*(2 if k<j else 1)))
        U,V,F,X,Y,J,B,D,O,N = (A(0) for _ in range(10))
        times = [n*h*2*(A(i)/2) for i in [1,3]]
        for x,m,c in energies:
            for y,l in spectators:
                e = (x+y).sqrt()
                v = l*m/e
                U += v
                J += e*l*m
                v *= c
                s0,c0 = (e*times[0]).sin_cos()
                s1,c1 = (e*times[1]).sin_cos()
                V += v*c0
                X += v*c1
                F += v*s0
                Y += v*s1
                B += l*m*c*c0
                D += l*m*c*c1
                O -= l*m*c*s0
                N -= l*m*c*s1
        for i,v,f,b,o in ((1,V,F,B,O),(3,X,Y,D,N)):
            g = U/(2*L**3)
            r = f/L**3
            hxy = v/(2*L**3)
            diff = r*(r*g-2*hxy)
            shift = diff/(4*g+2*diff)
            row = list(map(int, next(rows).split()))
            assert row[:3] == [W,kind,i]
            assert len(row)==10
            for x,k in zip([g,hxy,r,shift,J/(2*L**3),b/L**3,o/(2*L**3)],row[3:]):
                assert k < x*10**40 < k+1
assert not list(rows)
print('28 receiver rows enclosed, via independently ordered spectator sum')
