"""Independent LAW-0338 audit. Pure Python. No other study files used."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

# Numbers p + q w, w^2 = -1 - w. Scale Hessian by 16 first.
roots = ((1, 0), (0, 1), (-1, -1))

def times(a, b):
    x, y = a
    u, v = b
    return x*u - y*v, x*v + y*u - y*v

def graph(bits):
    # Small exact check L=0. bottom=0, top=7, two nodes per arm.
    edges = {}
    for j, bit in enumerate(bits):
        u, v = 1 + 2*j, 2 + 2*j
        edges[0, u] = 0
        edges[v, 7] = j
        if bit:
            edges[0, v] = 0
            edges[u, 7] = j
        else:
            edges[u, v] = 0
    return edges

def lapdet(edges, mu, s, twist):
    # Signed determinant sum over row assignments, aggregated by used columns.
    A = [[(0, 0) for _ in range(8)] for _ in range(8)]
    for i in range(8):
        A[i][i] = (mu + (s if i == 0 else 0), 0)
    for (i, j), c in edges.items():
        for a, b, phase in [(i,j,-twist*c),(j,i,twist*c)]:
            A[a][a] = (A[a][a][0]+16,0)
            A[a][b] = times((-16,0), roots[phase % 3])
    partial = {0:(1,0)}
    for row in A:
        new = {}
        for used, x in partial.items():
            for j, z in enumerate(row):
                if used >> j & 1 or z == (0,0):
                    continue
                e = used | 1<<j
                sig = (-1)**((used >> (j+1)).bit_count())
                a,b = times(x,z)
                p,q = new.get(e,(0,0))
                new[e] = p+sig*a, q+sig*b
        partial = new
    x,y = partial[255]
    assert y == 0 and x > 0
    return Q(x, 16**8)

def local_sum(edges):
    # Every allowed arrow assignment determines unique auxiliary labels.
    # Accumulate twice the weight by number of ordinary and bottom roots.
    nbr = [[] for _ in range(8)]
    phase = {}
    for (i,j), c in edges.items():
        nbr[i].append(j)
        nbr[j].append(i)
        phase[i,j],phase[j,i] = c, -c
    ordinary, extra = Counter(), Counter()
    for par in product(*[[-1]+z for z in nbr]):
        if any(t>=0 and par[t]==i for i,t in enumerate(par)):
            continue
        # Reconstruct unique counter, source membership and Z3 phase labels.
        labels = [(0,i==0,0) if t<0 else None for i,t in enumerate(par)]
        todo = {i for i,k in enumerate(labels) if k is None}
        while todo:
            ready = [i for i in todo if labels[par[i]] is not None]
            if not ready:
                break  # directed cycle violates turn-count constraints
            for i in ready:
                j=par[i]
                h,b,z=labels[j]
                turn = par[j]>=0 and ((i<j)!=(j<par[j]))
                assert h+turn<=8
                labels[i]=(h+turn,b,(z+phase[j,i])%3)
                todo.remove(i)
        if todo:
            continue
        k = par[1:].count(-1)
        ordinary[k,par[0]<0] += 2
        if par[0] < 0:
            for j in nbr[0]:
                h,b,z=labels[j]
                if par[j]!=0 and b and z!=phase[0,j]%3:
                    extra[k] += 3  # 2 (1-cos(2 pi/3))
    def weight(mu,s,twist):
        x,t=Q(mu,16),Q(s,16)
        v=sum(n*x**k*(x+t)**bottom for (k,bottom),n in ordinary.items())
        return (v+twist*sum(n*x**k for k,n in extra.items()))/2
    return weight

def run():
    cases=0
    for bits in product((0,1),repeat=3):
        edges=graph(bits)
        weight=local_sum(edges)
        for mu,s,twist in product((0,1,16),(1,16,256),(0,1)):
            det=lapdet(edges,mu,s,twist)
            assert weight(mu,s,twist)==det
            cases+=1
        print('bits', ''.join(map(str,bits)), 'm=0 s=1 det flat,twisted',
              weight(0,16,0),weight(0,16,1))
    print('L=0 exact arrow sums equal full determinant',cases)
    for L,s in product((0,1,2,4,8,16,32),(Q(1,16),Q(1),Q(16))):
        a,b = Q(1,2*L+3), Q(1,2*L+1)
        R=[]
        for d in (0,3):
            p=3*a*(s+d*a)
            q=(2*a+b)*s+d*(a*a+2*a*b)
            r=(a+2*b)*s+d*(b*b+2*a*b)
            u=3*b*(s+d*b)
            assert p*r**3-u*q**3==3*(a-b)**3*(s*s-d*d*a*b)*(d*(a+b)+s)*(d*a*b+s*(a+b))
            R.append(p*r**3/(u*q**3))
        print('L s Rflat Rtwisted',L,s,*R)
    print('sign checks', 42)

if __name__=='__main__':
    run()
