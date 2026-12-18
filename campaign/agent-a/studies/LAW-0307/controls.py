from source import *
from fractions import Fraction as F
from math import comb
from flint import arb as A,ctx
ctx.prec=150
def matrix(c,phase=0):
    n=2**c
    f=np.array([np.exp(-1j*phase*((i>>(c-2)).bit_count()-2)**2) for i in range(n)])
    r=np.array([i.bit_count() for i in range(n)])
    return (r[:,None]==r[None,:])*np.outer(f,f.conj())/n
def swap(j,k):
    z=np.zeros((8,8))
    for i in range(8):
        b=((i>>j)^(i>>k))&1;z[i^(b<<j)^(b<<k),i]=1
    return z
def score(R,ops):
    # R indexes |xx> on Alice/Bob after local bit conventions.
    return sum((-1)**(i*j)*np.sum(R*ops[i].T*ops[2+j].T) for i,j in product(range(2),repeat=2))
for c in range(1,11):
    n=1<<c;d=[comb(c,i) for i in range(c+1)]
    assert sum(x%2 for x in d)==1<<c.bit_count()
    f=sum(x%2 for x in d)/n
    M=[np.zeros((n,n)) for _ in range(4)]
    for w in range(c+1):
        idx=[i for i in range(n) if i.bit_count()==w]
        if len(idx)%2:
            last=idx.pop()
            for a in M:a[last,last]=1
        for i,j in zip(idx[::2],idx[1::2]):
            for a,h in zip(M,[Z,X,(Z+X)/sqrt(2),(Z-X)/sqrt(2)]):a[np.ix_([i,j],[i,j])]=h
    w=np.array([i.bit_count() for i in range(n)])
    R=(w[:,None]==w[None,:])/n
    # Physical trace of the electric register and a common random phase match.
    u=np.arange(c+1)
    D=np.exp(2j*pi*w[:,None]*u/(c+1))
    assert abs((D@D.conj().T)/(c+1)/n-R).max()<1e-10
    for e in [1,.85]:
        S=score(R,[e*a+(1-e)*np.eye(n) for a in M])
        assert abs(S-(2*f+(1-f)*(2*sqrt(2)*e**2+2*(1-e)**2)))<1.e-10
        log('ports c eta singletons S',c,e,round(f*n),S)
    p=product([0,1],repeat=c-1)
    for cut in p:
        b=[0]+[j+1 for j,v in enumerate(cut) if v]+[c]
        sizes=[v-u for u,v in zip(b,b[1:])]
        odd=np.prod([sum(comb(z,k)%2 for k in range(z+1)) for z in sizes])
        assert odd==1<<sum(z.bit_count() for z in sizes)
        if sum(cut) in {0,1,c-1}:log('segments',sizes,(odd*2+(n-odd)*2*sqrt(2))/n)
P,Q,R=swap(0,1),swap(1,2),swap(0,2)
T=(P+Q+R)/3;A0=P-T;A1=(Q-R)/sqrt(3)
ops=[T+A0,T+A1,T+(A0+A1)/sqrt(2),T+(A0-A1)/sqrt(2)]
for a in ops:
    assert abs(a@a-np.eye(8)).max()<1.e-10
    for s in paulis:
        J=sum(np.kron(np.kron(f,g),h) for f,g,h in [(I,I,s),(I,s,I),(s,I,I)])
        assert abs(a@J-J@a).max()<1e-10
S=score(matrix(3),ops)
assert abs(S-1-sqrt(2))<1.e-10
log('axisFree',S.real)
for t in [0,pi/4,pi/2,pi]:
    r=matrix(4,t)
    a,b=16*r[12,6],16*r[9,3]
    assert abs(abs(a-b)-2*abs(np.sin(t)))<1.e-10
    log('displacement',t,a.real,a.imag,b.real,b.imag)
    r=matrix(3,t)
    P=r.reshape(2,4,2,4).transpose(2,1,0,3).reshape(8,8)
    m=np.linalg.det(P[np.ix_([1,2,7],[1,2,7])]).real
    assert abs(m+4*np.sin(t)**2/8**3)<1.e-10
    log('slot transpose',t,m,-np.minimum(np.linalg.eigvalsh(P),0).sum())
# Same number of kicks, identical named spans. Compare matching graphs across relabellings.
from graph import words,graph
for n in range(2,6):
    from itertools import permutations
    d={};done=False
    for w in words(n):
        a=graph(n,w)
        for p in permutations(range(n)):
            v=[p[j] for j in w]
            spans=tuple(2*n-1-v[::-1].index(i)-v.index(i) for i in range(n))
            r=int(bool(a[p.index(0)]))
            if spans in d and r!=d[spans][0]:
                print('span rival',n,spans,d[spans],(r,v));done=True;break
            d[spans]=(r,v)
        if done:break
    if done:break
# Conservative dressed bound for a complete quartet on a mobile slab.
M=4*A(13).sqrt();C=A(26).sqrt()
for t in [2,4,6]:
    for k in [1,5,10,15,20,25,30,60,120,240,480,960]:
        g=t*k
        if g<=M:continue
        o=C/(g-M*M/g);e=M*o/g;q=o**2+e**2
        y=C*((1+2*(2*q).sqrt())**2+24*(8*e+8*q)+144*o/C).sqrt()
        coeff=A(t*t)/A(1+t*t).sqrt()
        width=coeff*(q.sqrt()+y/g)/(1-coeff/g)
        esc=coeff/g+10*coeff*(q.sqrt()+y/g)
        if esc<1:
            amp=(1-A(1)/t**2).sqrt()*(1-esc**2).sqrt()-A(1)/(10*t*(t-1))
            assert amp>0
        print('mobile t ratio necessaryWidth A10lower',t,k,width.str(9),(amp**2).str(9) if esc<1 else 'vacuous')
# No-free-relative-coupling optical control. Newton's G and total beam profile prescribed.
for r in [F(0),F(1,4),F(1,2),F(1)]:
    z=(A(r.numerator)/(25*r.denominator)).sqrt()
    print('pulse fraction and screen',r,z.cos().str(10))
