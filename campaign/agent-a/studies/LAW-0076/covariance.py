"""Certified rational square-root envelopes for the two Gaussian states."""

import math
from fractions import Fraction as F

import numpy as np

GRID=10**14
REFERENCE_PIN=F(1,131072)


def identity(n):
    return np.array([[F(i==j) for j in range(n)] for i in range(n)],dtype=object)


def norm_bound(a):
    return max(max(sum(abs(x) for x in row) for row in a),
               max(sum(abs(x) for x in row) for row in a.T))


def columns(matrix):
    return [[str(F(x)) for x in row] for row in matrix]


def decode(matrix):
    return np.array([[F(x) for x in row] for row in matrix],dtype=object)


def normalized_generator(masses,springs):
    n=len(masses)
    m=[math.isqrt(v) for v in masses]
    k=[math.isqrt(v) for v in springs]
    if any(a*a!=b for a,b in zip(m,masses,strict=True)) or any(a*a!=b for a,b in zip(k,springs,strict=True)):
        raise ValueError("Energy-coordinate fixtures require rational square roots")
    a=identity(2*n-1)*0
    for e,s in enumerate(k):
        a[e,n+e]=F(s,m[e])
        a[e+1,n+e]=-F(s,m[e+1])
        a[n+e,e]=-a[e,n+e]
        a[n+e,e+1]=-a[e+1,n+e]
    scales=[F(1,b) for b in m]+list(map(F,k))
    casimir=list(map(F,m))+[F(0)]*(n-1)
    return a,scales,casimir


def outer_sum(vecs,vals):
    ints=np.array([[round(float(x)*GRID) for x in row] for row in vecs],dtype=object)
    diag=[round(float(x)*GRID) for x in vals]
    product=(ints*np.asarray(diag,dtype=object))@ints.T
    return np.array([[F(v,GRID**3) for v in row] for row in product],dtype=object)


def root_certificate(q,pin,inverse=False):
    """Certify a positive candidate root by a Sylvester residual and the known gap."""
    eig,val=np.linalg.eigh(np.asarray(q,dtype=float))
    if min(eig)<=0:
        raise ValueError("Numerical root failed the positive-domain check")
    sqrt=np.sqrt(eig)
    ident=identity(len(q))
    t=outer_sum(val,sqrt)+ident/GRID
    # t is positive by its weighted Gram construction. True sqrt(q) has gap >= pin.
    r_t=norm_bound(t@t-q)/pin
    if not inverse:
        return t,r_t
    w=outer_sum(val,1/sqrt)
    r_w=(norm_bound(w@t-ident)+norm_bound(w)*r_t)/pin
    return t,r_t,w,r_w


def reference_ground(m,k):
    a,_,_=normalized_generator(m,k)
    q=a.T@a+REFERENCE_PIN**2*identity(len(a))
    t,error=root_certificate(q,REFERENCE_PIN)
    # Pin only the numerical reference certificate, not the physical target.
    # Each unpinned square-root eigenvalue shifts by at most REFERENCE_PIN.
    return {"matrix":columns(t/2),"radius":str((error+REFERENCE_PIN)/2)}


def prepared_ground(a,s,pin,casimir,step):
    n=len(a)
    ident=identity(n)
    if not np.array_equal(s.T@s,ident):
        raise ValueError("Energy-normalized update ceased to be orthogonal")
    b=(s-s.T)/(2*step)
    q=b.T@b+pin**2*ident
    exact_stationarity=np.array_equal(s@q,q@s)
    null=np.asarray(casimir,dtype=object)
    casimir_cert=(all(v==0 for v in a@null) and np.array_equal(s@null,null))
    sites=list(range((n+1)//2))+list(range((n-1)//2))
    reach=max(abs(sites[i]-sites[j]) for i,row in enumerate(q) for j,value in enumerate(row) if value)
    t,error_t,w,error_w=root_certificate(q,pin,inverse=True)
    c=(t+a@w@a.T)/4
    e=(error_t+norm_bound(a)**2*error_w)/4
    return {"matrix":columns(c),"radius":str(e),"stationarity":exact_stationarity,
            "casimir":casimir_cert,"casimir_variance":str(pin/4),"preparation_reach":reach,
            "root_error":str(error_t),"inverse_root_error":str(error_w)}


def compare_covariance(candidate,ref,m,k):
    a,_,casimir=normalized_generator(m,k)
    c,g=decode(candidate["matrix"]),decode(ref["matrix"])
    n=len(a)
    ident=identity(n)
    r=np.asarray(casimir,dtype=object)
    projection=ident-np.outer(r,r)/sum(v*v for v in r)
    diff=c-g
    margin=F(candidate["radius"])+F(ref["radius"])
    # Orthogonal compression cannot increase either certified spectral error.
    projected=norm_bound(projection@diff@projection)+margin
    if not candidate['casimir'] or any(a@r):
        raise ValueError('Missing exact Casimir decomposition')
    # The exact difference is block diagonal in the Casimir and its complement.
    full=max(projected,F(candidate['casimir_variance']))
    naive=ident/2+(a@a.T)/8
    naive_diff=projection@(naive-g)@projection
    naive_lower=max(abs(F(naive_diff[i,i])) for i in range(n))-F(ref["radius"])
    far_pair=(0,len(m)-1)
    ground_corr=max(F(0),abs(g[far_pair])-F(ref["radius"]))
    prepared_corr=max(F(0),abs(c[far_pair])-F(candidate["radius"]))
    return {"projected_upper":str(projected),"full_upper":str(full),
            "naive_lower":str(naive_lower),"reference_end_correlation_lower":str(ground_corr),
            "prepared_end_correlation_lower":str(prepared_corr)}
