"""Post-score analytical audit. Solve first and second moments at infinite reserve.
States include the incoming heading. A has an additional private independent motor.
"""
from fractions import Fraction as Q

def solve(matrix,rhs):
    a=[row+[v] for row,v in zip(matrix,rhs)]
    for k,row in enumerate(a):
        assert row[k] != 0
        row[:]=[v/row[k] for v in row]
        for i,other in enumerate(a):
            if i!=k and other[k]:
                other[:]=[x-other[k]*y for x,y in zip(other,row)]
    return [row[-1] for row in a]

def moments(m,rotor):
    state=[(x,h) for x in range(1-m,m) for h in (-1,1)]
    ix={s:i for i,s in enumerate(state)}
    def branches(x,h):
        for u in [-1,1]:
            rewards=[-1,3] if rotor else [8*int(u!=h)]
            for r in rewards:
                yield Q(1,2*len(rewards)),r,ix.get((x+u,u))
    M=[[Q(i==j) for j in range(len(state))] for i in range(len(state))]
    for i,s in enumerate(state):
        for p,r,j in branches(*s):
            if j is not None: M[i][j]-=p
    a=solve(M,[sum(p*r for p,r,j in branches(*s)) for s in state])
    b=solve(M,[sum(p*(r*r+(0 if j is None else 2*r*a[j])) for p,r,j in branches(*s)) for s in state])
    def centre(v):
        return (v[ix[0,1]]+v[ix[0,-1]])/2
    return centre(a),centre(b)-centre(a)**2

print('L   mean   varA   varB   E[(A-B)^2]   relative_RMS')
for L in (2,4,6,8,10,12,16,24):
    m=L//2
    u,va=moments(L,True)
    v,vb=moments(m,False)
    assert u==v==L*L
    assert va==Q(2*L**4+10*L**2,3)
    assert vb==Q(32*m**4+208*m**2,3)-64*m
    assert va+vb==Q(4*L**4+62*L**2,3)-32*L
    print(L,u,va,vb,va+vb,format(float((va+vb)/u**2)**0.5,'.8f'))
