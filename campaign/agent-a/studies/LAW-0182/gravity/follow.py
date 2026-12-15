"""Post-score determinant recurrence independent of spin-matrix assembly."""
import math
from itertools import product
for L,T in [(4,12),(6,12),(16,12),(16,32),(32,32),(48,48)]:
    for W in (2,3):
        def mode(y,z,t):
            k=[2*math.pi*y/L,2*math.pi*z/L,2*math.pi*(t+.5)/T]
            b=(4.1-sum(map(math.cos,k)))**2
            s=sum(math.sin(u)**2 for u in k)
            f,g=1,b+s
            for _ in range(W-2):
                f,g=g,(b+s+1)*g-b*f
            return -2*math.log1p(b**(W-2)*s/g**2)
        value=math.fsum(mode(y,z,t) for y,z,t in product(range(L),range(L),range(T)))/(L*L*T)
        with open('audit.log') as src:
            row,=[r for r in src if r.startswith(f'W L T {W} {L} {T} ')]
        assert abs(value-float(row.split('sea ')[1].split()[0]))<5.01e-10
        print(W,L,T,'sea gap %.9f'%value)
