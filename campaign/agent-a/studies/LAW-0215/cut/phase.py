from extra import *
def lip(s,k):
 e=2*sum(c[j]*R**j*30*j**3 for j in [N,N+1])
 p,r=zip(*(coeff(j,k) for j in range(1,N)))
 return -1/s+evaluate(p,-s)*C(s.log(),pi)+evaluate(r,-s)+C(A(0,e),A(0,e))
for s in map(A,range(4,17)):
 pr('compensated',s,lip(s,1))
R=160
bound=4/pi.sqrt()/R**2*(8/d**3+12*384/(d**7*R**2)+4*1474560/(d**11*R**4))
assert bound<A(1)/6
pr('exterior',bound)
for k in (0,1):
    p,r=zip(*(coeff(j,k) for j in range(1,N)))
    e=2*sum(c[j]*R**j*30*j**3 for j in [N,N+1])
    assert e<A('1e-75')
    eps=A(0,e)
    rows=[]
    for h in (6,12,24,48,96,144):
        P=translate(p,h)
        V=translate(r,h)
        J=[-j*P[j] for j in range(1,len(P))]
        def refine(a,b,depth=0):
            s=A(a).union(b)
            u=h-s
            val=-1/s+evaluate(P,u)*s.log()+evaluate(V,u)+eps
            im=pi*evaluate(P,u)+eps
            der=pi*evaluate(J,u)+eps
            if k==1 and 9<=a and b<=10 and der>0:
                rows.append('rise');return
            if k==1 and b<=9 and im<0:
                rows.append('neg');return
            if ((k==0 or a>=10) and (val>-A(1)/6 or im>0)):
                rows.append('right' if val>-A(1)/6 else 'pos');return
            assert depth<22,(a,b,val,im,der)
            t=(a+b)/2
            refine(a,t,depth+1);refine(t,b,depth+1)
        refine(2*h//3 if h<144 else 128,4*h//3 if h<144 else 160)
    print('mode',k,'cells',len(rows),[(key,rows.count(key)) for key in sorted(set(rows))])
lo=A(9);hi=A(10)
for _ in range(90):
    t=(lo+hi)/2
    x=lip(t,1)
    if x.imag<0:lo=t
    elif x.imag>0:hi=t
    else:raise ValueError
assert lip(lo,1).imag<0<lip(hi,1).imag
s0=lo.union(hi)
m0=-1/lip(s0,1).real
pr('transition s and m',s0,m0)
assert 3<m0<4
for n in map(A,['4.67328653325','.2720096302']):
 a=(n*pi/24).sqrt()
 pr('n, m_max, timelike threshold E^2, t transition, photon fraction above critical',n,1/a,s0*a,m0*a,max(A(0),1-m0*a))
