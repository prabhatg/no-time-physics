"""Independent gate audit. Exact matrices except angles. No field data or random choices."""
import sympy as s
from math import acos, pi
from collections import deque
x = s.Symbol('x')
cells = ['0','1','2','3']
ports = ['A','B']
sheets = ['p','m']
def flip(site):
    return site if site in ports else site[0]+('p' if site[1]=='m' else 'm')
def build(sign):
    edges = []
    for a in sheets:
        for i,j in ['01','12','20','13','30']:
            edges.append((i+a, flip(j+a) if (i+j=='20' and sign==-1) else j+a))
        edges.extend([('A','0'+a),('B','1'+a)])
    nbr = {}
    for i,j in edges:
        nbr.setdefault(i,[]).append(j)
        nbr.setdefault(j,[]).append(i)
    assert all(len(q)==len(set(q)) for q in nbr.values())
    dist = {'2p':0}
    queue = deque(['2p'])
    while queue:
        i=queue.popleft()
        for j in nbr[i]:
            if j not in dist:
                dist[j]=1+dist[i]
                queue.append(j)
    assert len(dist)==len(nbr)
    # Directed bonds. A self-label at an external port pairs its incoming
    # and outgoing channels, with no propagation step outside the graph.
    arcs = edges+[(j,i) for i,j in edges]+[(i,i) for i in ports]
    N=len(arcs)
    U=s.zeros(N)
    for k,(i,j) in enumerate(arcs):
        d=len(nbr[j])+int(j in ports)
        for l,(m,n) in enumerate(arcs):
            if m==j: U[l,k]=s.Rational(2,d)-int(i==n)
    assert U.T*U==s.eye(N)
    # Use the order of edge orbits from construction. A normalized pair
    # of equal amplitudes and each independent lead span the even subspace.
    P=s.zeros(N,len(edges)+len(ports))
    M=s.zeros(N,len(edges))
    h=0
    for k,(i,j) in enumerate(arcs[:-2]):
        l=arcs.index((flip(i),flip(j)))
        if l<k: continue
        P[k,h]=P[l,h]=M[k,h]=1/s.sqrt(2)
        M[l,h]=-1/s.sqrt(2)
        h+=1
    P[-2,-2]=P[-1,-1]=1
    assert P*P.T+M*M.T==s.eye(N)
    assert P.T*U*M==s.zeros(P.cols,M.cols)
    # Odd non-edge-node eigenproblem: average over neighbors with signs.
    H=s.zeros(4)
    for k in range(4):
        n=nbr[str(k)+'p']
        for q in n:
            if q not in ports:
                H[k,int(q[0])]=s.Rational(1 if q[1]=='p' else -1,len(n))
    poly=H.charpoly(x).as_expr()
    print('sign',sign,'hop_distance',dist['0p'],'det',s.factor(poly))
    # Check the spectral mapping against the actual directed odd walk.
    w=M.T*U*M
    mapped=s.cancel((x*x-1)**3*(2*x)**4*poly.subs(x,(x+1/x)/2))
    assert s.expand(w.charpoly(x).as_expr()-mapped)==0
    roots=H.eigenvects()
    assert len(roots)==4
    supported=[r for r,m,v in roots if v[0][2]!=0]
    lines=sorted(acos(float(r)) for r in supported)
    gap=lines[1]-lines[0]
    print('angle_over_pi',*(f'{q/pi:.10f}' for q in lines),'gap_over_pi',f'{gap/pi:.10f}')
    # Physical path test. Apply a coherent sign on both directions of
    # the 1p–2p link before the next coin. Iterate exact transfer moments.
    def moments(changed):
        T=U[:-2,:-2]
        B=U[:-2,-2:]
        C=U[-2:,:-2]
        D=s.eye(T.rows)
        if changed:
            for edge in [('1p','2p'),('2p','1p')]:
                k=arcs.index(edge)
                D[k,k]=-1
        V=D*B
        seq=[]
        for _ in range(15):
            seq.append(C*V)
            V=D*T*V
        return seq
    return P.T*U*P,dist['0p'],gap,moments(False),moments(True)

a,b=build(1),build(-1)
assert a[0]==b[0] and a[3]==b[3]
assert (a[1],b[1])==(1,2)
assert abs(a[2]-b[2])>1e-6
print('even_unitaries_equal',a[0].shape)
k=next(j for j,(u,v) in enumerate(zip(a[4],b[4])) if u!=v)
print('phase_break_first_hops',k+1,'difference',a[4][k]-b[4][k])
