"""Rigorous edge series and binned PSF. Synthetic comparisons and finite regulator."""
from flint import arb as R,ctx
ctx.prec=220
a=R(1)/4
c=8*R(2).sqrt()/(3*R.pi())
C=8*c/(15*a)
print('leading',C.str(15))
# rho(a+x)=c sqrt(x) sqrt(1-x/2)/(1+4x)
def primitive(d):
    assert 0<d and d<=R('.022')
    p=q=R(1)
    total=h=R(0)
    for i in range(36):
        if i:
            p*=R(2*i-3)/(4*i)
            q=p-4*q
        h=q/((i+R('1.5'))*(i+R('2.5')))-4*h
        total+=h*d**i/(i+R('3.5'))
    # |h_i| <= 2(i+1)4^i
    return 2*c/a*d**R('3.5')*(total+R(0,'1e-34'))
eps=R('.001')
X=[];K=[]
for i in [5,10,20]:
    l,h=eps*(i-1),eps*(i+1)
    x=(primitive(h)-primitive(l))/(2*eps)
    k=2-a*((a+h)/(a+l)).log()/eps
    X.append(x);K.append(k)
    print('delta/eps',i,'X K',x.str(14),k.str(14))
    assert x>0
def dot(A,B):return sum(x*y for x,y in zip(A,B))
sig=R('1e-6')
w=X[1]/K[1]
print('matched',w.str(13))
for j in (0,2):
    u=(X[j]-w*K[j])/(1+(K[j]/K[1])**2).sqrt()
    print('held bin pulls and 3 sigma tolerance', (u/sig).str(11),(abs(u)/3).str(10))
    assert abs(u)>3*sig
best=dot(X,K)/dot(K,K)
sw=sig/dot(K,K).sqrt()
chi=(dot(X,X)-best**2*dot(K,K))/sig**2
area=(((1/R(3)-best)/(sw*R(2).sqrt())).erf()+(best/(sw*R(2).sqrt())).erf())/2
print('null logZ best w width chi logZ',*[x.str(12) for x in (-dot(X,X)/(2*sig**2),best,sw,chi,-chi/2+(3*sw*(2*R.pi()).sqrt()*area).log())])
# Finite balanced tree, normalized to unit massless residue
import numpy as np
for n in (16,28,29,32,64,128,256,512,4096):
    t=np.arange(1,n)*np.pi/n
    s=1.25-np.cos(t)
    weights=.5*(1-.25**n)/.75*np.sin(t)**2/(n*s)
    assert abs(sum(weights)-(1-.25**n)/.75+1)<1e-12
    out=[]
    for j in [5,10,20]:
        r=.25+(j+1)*.001
        u=np.clip(s,r-.002,r)
        out.append(weights@((r-u-s*np.log(r/u))/.001))
    print('sites',n,'first %.9f ppm'%s[0],*(f'{x*1e6:.5f}' for x in out))
