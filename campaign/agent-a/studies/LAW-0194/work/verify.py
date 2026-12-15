"""Independent Arb enclosures. No numpy, scipy or proposal code."""
import csv
import math
from flint import arb,ctx
ctx.prec=128
assert __debug__
ticks={}
with open('roots.csv') as f:
    for row in list(csv.reader(f))[1:]:
        *key,t=map(int,row)
        assert tuple(key) not in ticks
        ticks[tuple(key)]=t

def report(x):
    # Each displayed decimal certified to one unit in last place.
    m=int(round(float(x)*10**7))
    assert abs(x*10**7-m)<1
    return ('-' if m<0 else '')+str(abs(m)//10**7)+'.'+str(abs(m)%10**7).zfill(7)

def decision(r,tol):
    if abs(r-1)*100<tol:
        return 1
    assert abs(r-1)*100>tol
    return 0

def emit(*cols):
    print(*[report(x) if isinstance(x,arb) else x for x in cols],sep=',')

def edge(E,P,L,omega):
    # Enumerate all cluster partitions plus arbitrary free photon remainder.
    j=P//2
    value=E[j]+E[j]
    for u in range(L):
        for v in range(L):
            if (u,v)!=(j,j):
                assert E[u]+E[v]+omega[(P-u-v)%L] > value, (P,L,u,v)
    return value

def lift(P,L,omega,bare,M):
    # All photon numbers. Completion at four fixed fractions.
    bounds=[]
    for f in (1,2,4,8):
        one=[bare[p]-f*M[min(p,L-p)] for p in range(L)]
        light=[(1-arb(1)/f)*x for x in omega]
        values=[one[p]+one[q]+light[(P-p-q)%L] for p in range(L) for q in range(L)]
        lower=arb(math.floor(min(map(float,values))*10**7)-1)/10**7
        assert all(x>lower for x in values)
        bounds.append(lower)
    return max(bounds,key=float)

def cert_box(face,W,L):
    a=2*arb.pi()/W
    V=(L*a)**3
    h=L//2
    r=1+math.isqrt(L//2)
    theta=[2*arb.pi()*min(i,L-i)/L for i in range(L)]
    k2=[2*(1-x.cos())/a**2 for x in theta]
    k2[0]=arb(0)
    z2=[(9/(2+x.cos())-2).acosh()**2/a**2 if i else arb(0) for i,x in enumerate(theta)] if face else k2
    axial=[x.sqrt() for x in z2]
    for b in range(1,L):
        for c in range(1,L):
            assert axial[b]+axial[c]>axial[(b+c)%L]
    w=[(3*(a.cosh()+2)/(2+x.cos())-2).acosh()/a for x in theta]
    assert w[0].contains(1)
    P=2*L//W
    def mult(j):
        return 1 if j in (0,h) else 2
    # Distinct unsigned y,z pairs. Keep all degeneracies, no frequency binning.
    yz=[(k2[y]+k2[z],z2[y]+z2[z],mult(y)*mult(z)*(1 if y==z else 2))
        for y in range(h+1) for z in range(y+1)]
    modes=[[],[]]
    self2=arb(0)
    work={d:arb(0) for d in [1,r,r+1]}
    A=[]
    count=0
    for j in range(h+1):
        coul=arb(0)
        slots=[[],[]]
        for s,delta,deg in yz:
            if j==0 and s.is_zero():
                continue
            count+=deg*mult(j)
            d=k2[j]+s
            assert d>0
            om=(z2[j]+delta).sqrt()
            coul+=deg/d
            base=deg*s/(2*V*d*om)
            slots[0].append((om,base))
            slots[1].append((om,base*(1+a*a*d/4)**2))
        for eta in [0,1]:
            modes[eta].append(slots[eta])
        A.append(coul/V)
        self2+=mult(j)*coul/V
        for ell in work:
            work[ell]+=mult(j)*coul*(1-theta[(j*ell)%L].cos())/V
    assert count==L**3-1
    assert (work[1]-(1-arb(1)/L**3)/(6*a)).contains(0)
    totals=[[sum((wt for om,wt in group),arb(0)) for group in field] for field in modes]
    divided=[[sum((wt/om for om,wt in group),arb(0)) for group in field] for field in modes]
    for n in [1,4]:
        e2=arb(n)/8
        force=e2*(work[r+1]-work[r])/a
        assert force>0
        ratio=r*(r+1)*a*a*force*4*arb.pi()/e2
        C=e2*self2/2
        free=edge(w,P,L,axial)
        cph=axial[P]/2
        edges=[]
        for eta in [0,1]:
            E=[]
            Z=[]
            margins=[]
            norm2=[]
            M=[]
            for p in range(h+1):
                m=ticks.pop((face,W,L,n,eta,p))
                low=arb(m-1)/10**9
                high=arb(m+1)/10**9
                mid=arb(m,1)/10**9
                flo=w[p]-low
                fhi=w[p]-high
                deriv=arb(1)
                squared=arb(0)
                shift=arb(0)
                trial=p in (0,P//2)
                diagonal=False
                fpair=2*(w[p]-mid)-e2*A[0]
                dpair=arb(1)
                for j in range(L):
                    b=w[(p-j)%L]
                    if j:
                        J2=(w[p]-b)*(w[p]-b)/k2[j]
                    else:
                        J2=((a*w[p]).cosh()+2)**2*theta[p].sin()*theta[p].sin()/((2+theta[p].cos())**2*(a*w[p]).sinh()**2)
                    s=t=u=arb(0)
                    lo=b-low
                    hi=b-high
                    z=b-mid
                    idx=min(j,L-j)
                    shift+=e2*J2*divided[eta][idx]
                    squared+=e2*J2*totals[eta][idx]
                    pair=z+w[p]-mid+e2*(A[idx]-A[0])
                    v=x=arb(0)
                    for om,weight in modes[eta][idx]:
                        if j and trial:
                            assert om+pair>0
                            v+=weight/(om+pair)
                            x+=weight/(om+pair)**2
                        assert om+lo>0
                        s+=weight/(om+lo)
                        if om+hi<0:
                            diagonal=True
                        else:
                            assert om+hi>0
                            t+=weight/(om+hi)
                            if p==P//2:
                                u+=weight/(om+z)**2
                    assert J2.is_finite() and s.is_finite(),(p,j,J2,s,w[p],b,k2[j])
                    fpair-=2*e2*J2*v
                    dpair+=2*e2*J2*x
                    flo-=e2*J2*s
                    fhi-=e2*J2*t
                    deriv+=e2*J2*u
                assert flo>0 and (diagonal or fhi<0),(W,L,n,eta,p,flo,fhi)
                assert p!=P//2 or not diagonal
                if trial:
                    assert fpair>0 or fpair<0
                    margins.append(-fpair/dpair if fpair<0 else arb(0))
                M.append(shift)
                norm2.append(squared)
                E.append(mid)
                Z.append(1/deriv)
            # Same constant for every p and its recoil block.
            offset=1-E[0]-C
            line=[E[min(p,L-p)]+C+offset for p in range(L)]
            line[0]=arb(1)
            rest=edge(line,0,L,axial)
            assert rest==2
            T=edge(line,P,L,axial)
            c=((T**2-rest**2)/4).sqrt()
            max2=arb(math.ceil(max(map(float,norm2))*10**6)+1)/10**6
            assert all(x<max2 for x in norm2)
            floor=2*(1+offset)-2*max2.sqrt()
            assert floor<2
            weights=[margins[0]/(2-floor),margins[1]/(T-floor)]
            for gap,wt in zip(margins,weights):
                assert wt.is_zero() or (wt>0 and wt<1)
            bare=[x+C+offset for x in w]
            uncut=[lift(k,L,axial,bare,M) for k in [0,P]]
            proof=[]
            for lo,t,margin in zip(uncut,[rest,T],margins):
                assert lo<t
                gap=lo-t+margin
                assert gap>0 or gap<0
                proof.append(gap if gap>0 else arb(0))
            edges.append(T)
            assert T<free
            emit(face,W,L,n,eta,r,e2*work[1],e2*work[r],force,ratio,decision(ratio,10),
                 axial[1],cph,C,offset,Z[P//2],free,T,c,decision(c/cph,1),*margins,floor,*weights,*uncut,*proof)
        assert edges[1]<edges[0]

emit('face','W','L','e2x8','eta','r','U1','Ur','force','alpha_ratio','tail10','omega_min','cph2',
     'C','offset','Z_at_1','free_edge','edge','cluster_speed','speed1','trial0','trial2','pair_floor','weight0','weight2','uncut_lower0','uncut_lower2','uncut_gap0','uncut_gap2')
for face in [0,1]:
  for W in [8,16]:
    for L in [16,32,48,64]:
        cert_box(face,W,L)
assert not ticks
