"""Numerical full finite matrix, no pole binning, all transfers at W=L=8."""
import itertools as it
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

def mesh(W):
    a=2*np.pi/W
    m=np.arange(W);t=2*np.pi*m/W
    z=3*(2+np.cosh(a))/(2+np.cos(t))-2
    w=np.arccosh(z)/a
    v=np.sin(t)*(2+z)/(2+np.cos(t))/np.sinh(w*a)
    d=2*w*v
    k=2*np.sin(t/2)/a
    f=w*w-1
    p=np.indices((W,)*3).reshape(3,-1).T
    x=np.sqrt(1+f[p].sum(axis=1))
    V=(W*a)**3
    mag=.00235164*a*a*(1/x).sum()/V
    C=np.array([np.sum((f[(p[:,0]+j)%W]-f[p[:,0]])/x)/(k[j]**2*V)
                if j else np.sum(d[p[:,0]]**2/(4*x**3))/V for j in m])
    y=np.roll(x.reshape(W,-1),-1,axis=0).ravel()
    Z=(((x-y)**2/(2*x*y*(x+y))).sum()/k[1]**2/V)
    return w,v,k,d,f,p,x,V,mag,C,Z

def tensor(W=8):
    w,v,k,d,f,p,x,V,mag,C,Z=mesh(W)
    err=0
    data={}
    for q in it.combinations_with_replacement(range(W//2+1),3):
        if not any(q):continue
        h=k[list(q)]
        y=np.sqrt(1+f[(p+q)%W].sum(axis=1))
        s=x+y
        J=np.stack([((f[(p[:,i]+l)%W]-f[p[:,i]])/k[l] if l else d[p[:,i]]) for i,l in enumerate(q)],axis=1)
        U=J*np.sqrt(s/(2*x*y*V))[:,None]
        B=np.diag(C[list(q)])+mag*((h@h)*np.eye(3)-np.outer(h,h))
        D=np.linalg.inv(B)
        mass=(U.T/(s*s))@U
        assert np.max(abs((B-mass)@h))<1e-12
        normal=((x-y)**2/(2*x*y*s*V)).sum()
        H=np.diag(s*s)-U@D@U.T
        val,Y=eigh(H)
        assert abs(val[0])<1e-11 and val[1]>1e-4
        R=(Y.T@U@D)
        assert np.max(abs(np.outer(R[0],R[0])-np.outer(h,h)/normal))<1e-8
        o=np.sqrt(val[1:])
        for u in (.1,1,10):
            A=np.linalg.inv(B-(U.T/(s*s+u*u))@U)
            test=D+(R.T/(u*u+val))@R
            err=max(err,np.linalg.norm(A-test,2)/np.linalg.norm(A,2))
        data[q]=1/normal,D.diagonal(),o,R[1:]**2
    assert err<1e-10
    print('resolvent',format(err,'.1e'))
    return data

def cloud(data,cut):
    W=8
    w,v,k,d,f,p,x,V,mag,C,Z=mesh(W)
    A=[];modes=[]
    for j in range(W):
        out=[]
        a=0
        for y,z in it.product(range(W),repeat=2):
            q=tuple(min(n,W-n) for n in (j,y,z))
            if not any(q):continue
            sort=tuple(sorted(q))
            i=sort.index(q[0])
            coul,con,o,R=data[sort]
            a+=coul
            # Positive-frequency current spectrum. Suppress symmetry-zero roundoff.
            mask=R[:,i]>1e-16
            assert mask.any()
            if cut==-1:mask &= o<min(o[mask])+1e-7
            out.append(np.array([o[mask],R[mask,i]/(2*o[mask])]))
            if cut>0:out.append(np.array([[cut],[cut*con[i]/2]]))
        o,g=np.hstack(out)
        g*=Z/(8*V)
        A.append(a*Z/(8*V));modes.append((o,g))
    return np.array(A),modes

def solve(data,cut):
    W=8
    w,v,k,d,f,p,x,V,mag,C,Z=mesh(W)
    A,modes=cloud(data,cut)
    i=np.arange(W);j=(i[:,None]-i)%W
    if not cut:
        print('work',*[format(np.sum(A*(1-np.cos(2*np.pi*n*i/W))),'.10f') for n in (1,2)])
    def kernel(delta):
        out=np.empty_like(delta)
        for l,(o,g) in enumerate(modes):
            r=(i-l)%W
            e=o+delta[i,r,None]
            assert np.min(e)>0
            out[i,r]=(1/e)@g
        return out
    G=np.array([sum(g) for o,g in modes])[j]
    low=np.array([min(o) for o,g in modes])[j]
    diff=w[:,None]-w
    s=w[:,None]+w
    R=s/(2*np.sqrt(w[:,None]*w))
    b=diff/s*R
    J=diff*R/np.where(j,k[j]*np.where(2*j>W,-1,1),1)
    J[i,i]=v
    assert np.min(low-diff)>0
    a=2*np.pi/W
    t=a*i
    sg=(w*w-w[:,None]**2)/np.where(j,k[j]**2,1)
    sg[i,i]=v*v+w*a*((2+np.cosh(a*w))*(np.cos(t)/(2+np.cos(t))+2*(np.sin(t)/(2+np.cos(t)))**2)-np.cosh(a*w)*v*v)/np.sinh(a*w)
    line=(A[j]*(R**2+b**2)/2+sg*G/(2*w[:,None])-J**2*(kernel(-diff)+kernel(s))).sum(axis=1)
    for g in (1,2):
        h=w+g*(line-line[0]/w)
        floor=np.min(low+h-h[:,None])
        print('charge',cut,g,*['%.9f'%u for u in (1-2*g*line[0],h[1],h[4],floor)])
        if 1-2*g*line[0]<=0 or floor<=0 or np.min(h)<=0:continue
        F=kernel(h[:,None]+h)
        base=(J**2*(kernel(h-h[:,None])+F)).sum(axis=1)
        for P in range(4):
            r=(P-i)%W
            ix=np.ix_(r,r)
            JJ=J*J[ix]*np.where(j==W//2,-1,1)
            D=h+h[r];T=min(D)
            B=g*(-A[j]*b*b[ix]+JJ*(F+F[ix]))
            fixed=np.diag(D)-g*A[j]*R*R[ix]
            def H(E):
                mix=kernel(h+h[r,None]-E)
                out=fixed+g*JJ*(mix+mix.T)
                on=base-(J**2*(mix+kernel(2*h[:,None]+h[r,None]+h-E))).sum(axis=1)
                out[i,i]+=g*(on+on[r])
                assert abs(out-out.T).max()<1e-10
                return out
            def gap(E):
                I=np.eye(W)
                return np.linalg.eigvalsh(np.block([[H(E)-E*I,B],[B.T,H(-E)+E*I]]))[0]
            if gap(0)<=0 or gap(T)>=0:
                print('no bracket',cut,g,P)
                if P==0:break
                continue
            e=brentq(gap,0,T)
            if not P:E0=e
            print('level',cut,g,P,*['%.8f'%u for u in (T,e,(T-e)/(np.hypot(2,P)-np.hypot(E0,P)),2*np.pi*np.sqrt(1-E0**2/4))])

if __name__=='__main__':
    data=tensor()
    for cut in [-1,0,16,64,256,1024]:solve(data,cut)
