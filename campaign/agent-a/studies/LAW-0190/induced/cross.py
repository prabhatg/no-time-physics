from cell import assemble
import numpy as np
from numpy import cos,sin,pi
import itertools
from optical import get,weights

# Independent uniform permutation construction.
def compute(p,m,q,coeff):
    x,y,u,v=p
    c=(cos(y/2),cos(u/2),cos(v/2))
    d=(cos((y+q)/2),c[1],c[2])
    h=lambda z:m*m+1.5*(1-(2+cos(x))*(1+2*z[0]**2)*(1+2*z[1]**2)*(1+2*z[2]**2)/81)
    V=W=0
    for a in range(8):
        indices=[j for j in range(3) if a>>j&1]
        prod=lambda z:np.prod(np.broadcast_arrays(1.,*[z[j] for j in indices]),axis=0)
        ps=list(itertools.permutations(indices+[3]))
        def mixed(X,Y):
            return sum(
                prod([Y[j] if j in r[:r.index(3)] else X[j] for j in range(3)])*f for f,r in zip(P,ps))/len(ps)
        P=[sum(val*(-1)**sum((k>>j)&1 for j in r[r.index(3)+1:]) for k,val in enumerate(coeff)) for r in ps]
        A=mixed(c,d);B=mixed(d,c)
        V=V+weights(a)*sin(x)/4*(A*prod(d)+B*prod(c))
        W=W+weights(a)*.5*(cos(x/2)**2*prod(c)**2*np.mean(np.square(P))-sin(x/2)**2*A*A)
    return 2*(W-V*V/h(d))/h(c)
n=3
p=2*pi*np.indices((n,)*4)/n
rng=np.random.default_rng(190)
for j in range(3):
    coef=rng.normal(size=8)/2
    q=2*pi/n
    a=compute(p,.1,q,coef).mean()
    b=assemble(n,.1,[q,0],190,opt=coef)
    assert np.isclose(a,b,rtol=1e-5,atol=1e-8)
    print(j,'optical computed %.9f direct %.9f'%(a,b))

# Integrate the coefficient of q² in the mixed (0,K) channels by an independent stencil.
n=24
z,w=np.polynomial.legendre.leggauss(n)
z=(z+1)/2
w=w*z
x,y,u,v=np.ix_(pi*z*z,pi*z*z,pi*z*z,pi*z*z)
W=w[:,None,None,None]*w[None,:,None,None]*w[None,None,:,None]*w[None,None,None,:]
P=(x,y,u,v)
M,L,D=get(n,.1)
def mixed(q,i):
    e=np.eye(8)
    return np.sum(W*(compute(P,.1,q,e[0]+e[i])-compute(P,.1,q,e[0]-e[i])))/4
for i in (1,2,5,6):
    h=.0005
    c=mixed(0,i)
    d=(mixed(h,i)+mixed(-h,i)-2*c)/(2*h*h)
    print(i,'M %.9g quadrature %.9g L %.9g quadrature %.9g'%(M[0,i],c,L[i],d))
    assert abs(c-M[0,i])<1e-9 and abs(d-L[i])<1e-7
