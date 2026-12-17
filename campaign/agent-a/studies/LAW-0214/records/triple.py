from numpy.random import Generator,PCG64
import numpy as np
from fractions import Fraction as F
from flint import arb as A,ctx
from math import comb
ctx.prec=200
P=2147483647;m=641308975;N=10569
assert 2*m<P and all(P%k for k in range(2,46341))
p=F(m,P);s=F(4,5)
q=((m*m+1)//2)*F(1,P**2)
a,b=s*p**3,s*q
def arb(x):return A(x.numerator)/x.denominator
threshold=(a+b)*N/2
j=threshold.numerator//threshold.denominator+1
def cdf(t):
    t=arb(t);term=(1-t)**N
    ans=term
    for k in range(j-1):
        term=term*(N-k)/(k+1)*t/(1-t)
        ans+=term
    return ans
err1=1-cdf(a);err2=cdf(b)
print('conditional triple probs, per offered, threshold',*[arb(r).str(10) for r in [p**3,q,a,b]],j)
print('tails',err1.str(12),err2.str(12))
assert 0<err1<.05 and 0<err2<.05
rng=Generator(PCG64(21404))
for tag in ['independent','affine','quadratic']:
    seed=rng.integers(0,P,size=(3 if tag!='affine' else 2,N),dtype=np.int64)
    if tag=='independent': x=seed
    else:
        i=np.arange(3,dtype=np.int64)[:,None]
        x=(seed[0]+i*seed[1]+(i*i*seed[2] if tag=='quadratic' else 0))%P
    pos=(x<m).astype(int)
    ok=rng.integers(0,5,N)!=0
    code=4*pos[0]+2*pos[1]+pos[2]
    counts=np.bincount(code[ok],minlength=8)
    assert counts.sum()==ok.sum()
    print(tag,'blank',int(N-ok.sum()),'000..111',*map(int,counts),'decision','affine' if counts[7]>=j else 'iid-compatible')
# Full law with pairwise matching and changed third moment.
def probs(t):return [1-3*p+3*p*p-t,p-2*p*p+t,p*p-t,t]
I=probs(p**3);L=probs(q);M=[min(i,l) for i,l in zip(I,L)]
def total(w):return sum(comb(3,k)*r for k,r in enumerate(w))
g=total(M)
assert total(I)==total(L)==1 and g==1-4*(q-p**3)
print('max common delivery under hidden veto',arb(g).str(12))
assert s<g
for a,l,c in zip(I,L,M):
    w=c*s/g
    assert 0<w<=a and w<=l
    print('independent, affine, delivered, survival fractions',*[arb(v).str(8) for v in (a,l,w,w/a,w/l)])
assert total([c*s/g for c in M])==s
# Largest delivery fraction retaining single & pair controls is the LP bound for +++ and ++-.
R=1-(q-p**3)/(p*p)
t=(p**3)/R
assert t==p*p-(p*p-q)/R
for i,l,r in zip(I,L,probs(t)):
    assert 0<R*r<=i and R*r<=l
print('max common delivery retaining conditional p and p^2',arb(R).str(11))
# Adversarial masks preserving calibration in the delivered sample.
x=p**3
y=s*p*p-(p*p-q)
delta=y-x
print('triple gap per attempt and minimum pair-control error to hide at 80%',arb(delta).str(12),arb(delta/s).str(12))
assert delta>0
U=[s*r for r in probs(x/s)]
V=[s*r for r in probs(y/s)]
for i,l,u,v in zip(I,L,U,V):assert 0<u<=i and 0<v<=l
assert total(U)==total(V)==s
# Witness with exactly the minimum pair-control error and zero single-control error.
e=p*p-delta/s
common=[s-3*s*p+3*s*e-x,s*p-2*s*e+x,s*e-x,x]
assert total(common)==s
for i,l,w in zip(I,L,common):assert 0<w<=i and 0<w<=l
# Full likelihood lower bound from product KL and Pinsker. Blanks are equal.
def kl3(u,v):
    return sum(comb(3,j)*arb(a)*arb(a/b).log() for j,(a,b) in enumerate(zip(u,v)))
def bern(a,b):
    return arb(a)*arb(a/b).log()+arb(1-a)*arb((1-a)/(1-b)).log()
K=min(kl3(U,V),kl3(V,U))
half=(x+y)/2
J=min(bern(half,x),bern(half,y))
lo=2*A('.9')**2/K;hi=A(20).log()/J
print('KL, lower for N=10569 error, necessary trials, sufficient trials by triple alone',*[v.str(11) for v in (K,(1-(N*K/2).sqrt())/2,lo,hi)])
