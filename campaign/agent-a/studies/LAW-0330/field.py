"""Cubic spatial graph, integer time cuts. Normalized units a=hbar=1."""
import numpy as np
from scipy.fft import rfftn,irfftn
from math import pi
J=np.eye(3,dtype=int)
D=np.vstack([np.zeros((1,3),int),J,-J])
E=np.eye(8);P=np.outer(E[7],E[7])
F=np.outer(E[0],E[0])
links=E[1:7]-E[0]
B=links.T@links/2
center=(E[1:4]-E[4:7])/2
BC=center.T@center

def ops(h,m):
    K=-links.sum(0)+m*m*E[0]
    U=P+(h*h/4)*np.outer(K,K)
    # direct second differences on the leapfrog solution
    time=np.outer(E[0],K)+np.outer(K,E[0])-2*U
    box=time+sum(np.outer(v,v) for v in E[1:7])-6*F
    assert abs(box-2*(B-U+m*m*F)).max()<1e-11
    def R(xi,scheme='link'):
        kin=U if scheme!='point' else P
        gradient=BC if scheme=='center' else B
        return -kin+gradient+2*m*m*F-3*xi*box
    assert abs(R(1/6)-m*m*F).max()<1e-12
    return R

class Field:
    def __init__(self,n,h=.4,m=0,beta=None,radius=0):
        self.n=n;self.h=h;self.m=m;self.radius=radius
        self.R=ops(h,m)
        z=4*np.sin(pi*np.arange(n)/n)**2
        K=m*m+z[:,None,None]+z[None,:,None]+z[None,None,:n//2+1]
        if h*h*K.max()>=4:raise ValueError('unstable')
        omega=np.sqrt(K*(1-h*h*K/4))
        if m==0:omega[0,0,0]=1.
        w=np.ones_like(omega) if beta is None else 1/np.tanh(.5*beta*omega)
        if m==0:w[0,0,0]=0.
        if radius:
            X=np.minimum(np.arange(n),n-np.arange(n))**2
            f=np.maximum(0,1-(X[:,None,None]+X[None,:,None]+X[None,None,:])/(radius+.5)**2)**2
            w*=abs(rfftn(f/f.sum()))**2
        self.comm=irfftn(np.ones_like(omega) if not radius else abs(rfftn(f/f.sum()))**2)
        self.Q=irfftn(w/(2*omega))
        self.V=irfftn(w*omega/2)
    def cov(self,d):
        A=np.zeros((8,8));v=(D[:,None,:]-D[None,:,:]+d)%self.n
        A[:7,:7]=self.Q[tuple(v.transpose(2,0,1))]
        A[7,7]=self.V[tuple(np.asarray(d)%self.n)]
        return A
    def corr(self,A):
        u=np.r_[self.comm[tuple((D%self.n).T)],0.]
        return -A[7,7]*(u@A@u)
    def blocks(self,pts):
        return [[self.cov(i-j) for j in pts] for i in pts]
def shape(k,kind,l=None):
    if kind=='eq':return np.array([[0,0,0],[k,k,0],[k,0,k]])
    if kind=='right':return np.array([[0,0,0],[2*k,0,0],[0,2*k,0]])
    if kind=='line':return np.array([[0,0,0],[2*k,0,0],[4*k,0,0]])
    return np.array([[-k,0,0],[k,0,0],[0,l,0]])
def target(pts):
    e=pts-np.roll(pts,-1,axis=0);r=np.linalg.norm(e,axis=1);u=e/r[:,None]
    dot=(u*np.roll(u,-1,axis=0)).sum(1)
    ratio=np.sqrt(2/3)*2/3*(1-4*np.prod(dot))
    pair=96*(1/(4*pi**2))**2/r**8
    return ratio,pair,ratio*np.sqrt(pair.prod())
def results(f,pts,xi=0,scheme='link'):
    a=f.R(xi,scheme)
    edges=pts-np.roll(pts,-1,axis=0)
    C=[f.cov(x) for x in edges]
    X,Y,Z=[a@u for u in C]
    pair=np.array([2*np.trace((a@p)@(a@p.T)) for p in C])
    assert min(pair)>0
    triple=8*np.trace(X@Y@Z)
    mixed=2*np.trace(a@C[0]@F@C[0].T)
    two=2*np.trace(F@C[0]@F@C[0].T)
    return triple/np.sqrt(pair.prod()),pair,triple,mixed/np.sqrt(two*pair[0])
def run():
    rows=[]
    for k in (2,4,8):
        f=Field(16*k)
        for s in ('eq','right','line'):
            pts=shape(k,s);t,y,z=target(pts)
            a,p,b,j=results(f,pts)
            if k==8:print("all pair ratios",s,*(p/y))
            assert abs(results(f,pts,1/3)[0]+a)<1e-9
            print('size, shape, target, ratio, pair/ref, cubic/ref, mixed',16*k,s,t,a,p[0]/y[0],b/z,j)
            rows.append([16*k,t,a,p[0],y[0],b,z,j])
    np.savetxt('shapes.dat',rows,fmt='%.15g')
    angles=[]
    for k in (5,10,20):
        y=[]
        for l in range(k//2,k+1):
            pts=shape(k,'iso',l)
            u,p,t,j=results(f,pts);v=target(pts)[0]
            angles.append([k,l,l/k,u,v])
            y.append(u)
            if l*5 in [3*k,4*k]:print('bracket',k,l,u,v)
        ix=np.flatnonzero(np.diff(np.signbit(y)))
        if len(ix)==1:
            i=ix[0]
            print('zero',k,(k//2+i-y[i]/(y[i+1]-y[i]))/k,'target',np.sqrt(2*np.sqrt(3)-3))
        else:print('unresolved zero',k,len(ix))
    np.savetxt('angles.dat',angles,fmt='%.14g')
    for n,h,m,beta in [(64,.4,0,None),(128,.2,0,None),(128,.5,0,None),(128,.4,.001,None),(128,.4,.04,None),(128,.4,.16,None),(128,.4,.04,10.),(128,.4,.04,4.)]:
        f=Field(n,h,m,beta)
        for scheme in ('link','center','point'):
            pts=shape(8,'eq')
            out=results(f,pts,0,scheme)
            a=f.R(1/6,scheme);w=f.cov(pts[1])
            print('control',n,h,m,beta,scheme,'ratio, pair, mixed, conf pair',out[0],out[1][0],out[-1],2*np.trace(a@w@a@w.T))
    try:Field(32,.6)
    except ValueError:print('unstable rejected')
    else:raise AssertionError
if __name__=='__main__':run()
