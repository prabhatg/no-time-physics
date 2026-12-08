"""Independent array evolution using a prescribed layer counter and followed-by-shift coin."""
import numpy as np
from scipy.linalg import expm

SPEC={"one_A":1,"one_B":1,"light":9,"mass_A":9,"mass_B":9,"rest_A":7,"rest_B":7,
      "placement_AB":2,"placement_BA":2,"patterned":10,"dark_interferometer":3}


def angle_at(case,d,x):
    if case=="light":
        return 0.
    if case in ("one_A","mass_A","rest_A"):
        return .10
    if case in ("one_B","mass_B","rest_B"):
        return .20
    if case=="patterned":
        return .2 if ((3*d+x)//2)%3==0 else .1
    if case=="placement_AB":
        return .2 if d==1 and x==1 else .1
    if case=="placement_BA":
        return .2 if d==1 and x==-1 else .1
    if d==1:
        return np.pi/2
    return np.pi/4 if x==0 else 0.


def evolve(case):
    depth=SPEC[case]
    ring=case.startswith("rest_")
    xs=list(range(5) if ring else range(-depth,depth+1))
    n=len(xs)
    psi=np.zeros(2*n,complex)
    if ring:
        psi[:n]=1/np.sqrt(n)
    else:
        psi[xs.index(0)]=1.
    swap=np.array([[0.,1.],[1.,0.]])
    shift=np.zeros((2*n,2*n))
    for i,x in enumerate(xs):
        for mode,delta in enumerate((1,-1)):
            dest=(i+delta)%n if ring else i+delta
            if 0<=dest<n:
                shift[mode*n+dest,mode*n+i]=1
    coins={}
    norms=[]
    for d in range(depth):
        op=np.eye(2*n,dtype=complex)
        for i,x in enumerate(xs):
            if not ring and (abs(x)>d or (x+d)%2!=0):
                continue
            a=angle_at(case,d,x)
            if a not in coins:
                coins[a]=expm(-1j*a*swap)
            idx=[i,i+n]
            op[np.ix_(idx,idx)]=coins[a]
        psi=shift@op@psi
        norms.append(float(np.vdot(psi,psi).real))
    measured={x:(psi[i],psi[i+n]) for i,x in enumerate(xs) if ring or (x+depth)%2==0}
    return measured,norms
