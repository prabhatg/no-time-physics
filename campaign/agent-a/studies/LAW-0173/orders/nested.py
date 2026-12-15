"""Nested Poisson diamonds, no spectral projection or endpoint deletion."""
import numpy as np
import sympy as s
from pathlib import Path

def sample(gen,T):
    n=gen.poisson(np.pi*T**4/24)
    depth=T/2*gen.random(n)**.25
    t=np.sort((T/2-depth)*gen.choice([-1,1],n))
    x=gen.normal(size=(n,3))
    x*=((T/2-np.abs(t))*gen.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    return np.column_stack((t,x))

def links(P):
    t=P[:,0]
    delta=t[None,:]-t[:,None]
    R=delta>np.linalg.norm(P[:,None,1:]-P[None,:,1:],axis=2)
    L=R&~((R.astype(float)@R)>0)
    D=L.T.astype(float)-L
    hits=[]
    for i in np.flatnonzero((t<0)&(P[:,1]>t)):
        after=np.flatnonzero(R[i]&(t<0))
        if len(after)==1 and P[after[0],1]<t[after[0]]:
            j=after[0]
            assert D[i,j]==-1
            hits.append((int(i),int(j)))
    return D,hits

def state(D):
    # Diagonalize iD. Compute |iD|/2, the real part of (iD)+.
    w,B=np.linalg.eigh(1j*D)
    V=(B*(np.abs(w)/2))@B.conj().T
    assert abs(V.imag).max()<1e-9
    V=V.real
    assert abs(4*V@V+D@D).max()<1e-8
    return V

def stats(J,V):
    eig=np.linalg.eigvals(1j*np.linalg.solve(J,V))
    assert abs(eig.imag).max()<1e-8
    nu=eig.real[eig.real>0]
    assert len(nu)*2==len(J) and min(nu)>.5-1e-9
    occ=np.maximum(nu-.5,0)
    z=np.full_like(occ,np.inf)
    z[occ>1e-10]=np.log1p(1/occ[occ>1e-10])
    S=np.log1p(occ).sum()+np.sum(occ[occ>0]*np.log1p(1/occ[occ>0]))
    return S,min(z),sum(z<.4104523756)

def joint(D,V,hits,reverse=False):
    H=sorted({x for h in hits for x in h},reverse=reverse)
    K=s.Matrix(D[np.ix_(H,H)].astype(int))
    U=K.rref()[1]
    J=np.array(K.extract(U,U),float)
    B=V[np.ix_(H,H)]
    out=stats(J,B[np.ix_(U,U)])
    if K.nullspace():
        Z=np.array(s.Matrix.hstack(*K.nullspace()),float)
        A=B@Z
        W=Z.T@A
        B=B-A@np.linalg.pinv(W,rcond=1.e-10,hermitian=True)@A.T
    c=stats(J,B[np.ix_(U,U)])
    return [len(H),len(U),*out,*c]

prior={int(x[0]):x[1:] for x in np.loadtxt('prior.dat')}
gen=np.random.default_rng(172376)
shell=np.random.default_rng(173377)
for _ in range(24):sample(gen,4)
summary=['run T N marks kept endpoints rank S min_gap small S_cond min_gap_cond small_cond S_reverse']
pairs=['run T i j kept entropy gap']
rows=[]; readings=[]
for i in range(24):
    P=sample(gen,6)
    n=len(P)
    D0,h=links(P)
    assert (i in prior)==bool(h)
    for T in (6,7,8):
        if T>6:
            X=sample(shell,T)
            P=np.vstack((P,X[(abs(X[:,0])+np.linalg.norm(X[:,1:],axis=1))>(T-1)/2]))
        D,outer=links(P)
        assert np.array_equal(D[:n,:n],D0)
        if not h:
            summary.append(f'{i} {T} {len(P)} 0 0 0 0 0 nan 0 0 nan 0 0')
            continue
        V=state(D)
        if T==6:
            V0=V
        if T==7:
            C=D.copy()
            C[:n,n:]=0
            C[n:,:n]=0
            assert abs(state(C)[:n,:n]-V0).max()<1e-9
        q=joint(D,V,h)
        rev=joint(D,V,h,True)
        assert np.allclose(q[5:],rev[5:],atol=1e-7,rtol=1e-8)
        if T==6:
            assert np.allclose([n,len(h),*q[:3]],prior[i],rtol=1e-7,atol=1e-8)
        row=[i,T,len(P),len(h),len(set(h)&set(outer)),*q,rev[2]]
        summary.append(' '.join('%.10g'%v for v in row))
        rows.append(row)
        for a,b in h:
            U=np.ix_([a,b],[a,b])
            S,z,_=stats(D[U],V[U])
            row=[i,T,a,b,int((a,b) in outer),S,z]
            pairs.append(' '.join('%.10g'%v for v in row))
            readings.append(row)
Path('windows.dat').write_text('\n'.join(summary)+'\n')
Path('pairs.dat').write_text('\n'.join(pairs)+'\n')
def block(T,A):
    A=np.array(A)
    return A[A[:,1]==T]
baseline=block(6,rows)
base=block(6,readings)
for T in (6,7,8):
    a=block(T,rows)
    b=block(T,readings)
    assert np.array_equal(b[:,[0,2,3]],base[:,[0,2,3]])
    print('T',T,'windows, empty, center, modes, marks, retained',len(a),24-len(a),sum(a[:,5]>a[:,6]),int(sum(a[:,6])/2),len(b),int(sum(b[:,4])))
    print('S sum, S_cond sum, S_reverse sum, minimum gap, minimum conditional gap, small, conditional small',*[f'{x:.8g}' for x in (sum(a[:,7]),sum(a[:,10]),sum(a[:,13]),min(a[:,8]),min(a[:,11]),sum(a[:,9]),sum(a[:,12]))])
    print('max pivot shift in S, windows changed by pivot','%.8g'%max(abs(a[:,7]-a[:,13])),sum(abs(a[:,7]-a[:,13])>1e-7))
    for label,delta in [('joint',a[:,7]-baseline[:,7]),('conditional',a[:,10]-baseline[:,10]),('pair',b[:,5]-base[:,5]),('retained pair',(b[:,5]-base[:,5])[b[:,4]>0])]:
        print(label,'changes up/down, mean and median change',sum(delta>1e-7),sum(delta< -1e-7),*[f'{v:.8g}' for v in (np.mean(delta),np.median(delta))])
