"""Independent state-vector apparatus. Only accepts prepared settings."""
import numpy as np
from itertools import product
def ports(left,right,L,phase=0.):
    r=np.zeros(L+1,complex)
    r[:L]=(1j)**np.arange(L)/np.sqrt(L)
    moved=np.roll(r,1)
    def dark(q):
        x=(np.kron(left,r)-np.exp(1j*phase)*np.kron(right,q))/2
        return float(np.vdot(x,x).real)
    return dark(r),dark(moved),float(abs(np.vdot(r,moved))**2)
def prepare(z,prec):
    a,b,d,h,L,law,o,i,j,p,chi=z
    seed=np.zeros((3,3,3,2),prec)
    if i>=0:
        seed[i,j,0,0]=1
        return [(1,seed)]
    seed[1,1,0,0]=np.sqrt(p)
    seed[2,2,0,0]=(1j*chi if chi else 1)*np.sqrt(1-p)
    if chi:return [(1,seed)]
    other=seed.copy()
    other[2,2,0,0]*=-1
    return [(.5,seed),(.5,other)]
def run(z,prec=np.complex128):
    a,b,d,h,L,law,o,i,j,p,chi=z
    home=0 if o==1 else 1
    remote=1-home
    I,J,M,F=np.indices((3,3,3,2))
    energy=I+2-J+(M if home==0 else 2-M)
    active=I if remote==0 else J
    hit=(M==active)&(M!=0)
    # Map each output to its unique preimage in the contact permutation.
    perm=[I,J,M,F]
    if law in '+-':
        perm[2]=np.where(hit,3-M,M)
        perm[remote]=np.where(hit,3-active,active)
        perm[3]=np.where(hit,F,1-F)
    else:perm[3]=1-F
    idx=tuple(perm)
    assert np.array_equal(energy[idx],energy)
    assert all(np.array_equal(k[idx][idx],k) for k in (I,J,M,F))
    assert np.array_equal(energy.swapaxes(home,2),energy)
    def rot(x):return np.asarray(np.cos(x)+1j*np.sin(x),dtype=prec)
    angle=2*np.pi/3
    unitA,unitC=rot(a+I*angle),rot(b+J*angle)
    gain=rot(a+I*angle)*rot(b-J*angle)
    residual=0.
    def check(x):
        nonlocal residual
        residual=max(residual,float(np.max(abs(x))))
    def norm(x):return float(np.vdot(x,x).real)
    def mean(x,observable):return float(np.vdot(x,observable*x).real)
    def read(x,y):
        # Balanced coherent difference for two accessible branches.
        return complex((norm(x+y)-norm(x-y))/4,(norm(1j*x+y)-norm(1j*x-y))/4)
    total={}
    for weight,src in prepare(z,prec):
        first=unitA*src
        second=unitC*src
        pair=unitC*first
        check(pair-unitA*second)
        loaded=src.swapaxes(home,2)
        check(loaded.swapaxes(home,2)-src)
        direction=o if law=='+' else -o if law=='-' else 1
        after=prec(d)*loaded+prec(1j*direction*np.sqrt(1-d*d))*loaded[idx]
        if law=='G': after*=rot(angle*((M!=0)&(active!=0)))
        back=after.swapaxes(home,2)
        check(back[:,:,1:,:])
        out=unitA*unitC*(gain*back)
        before=mean(src,energy)
        for cut in (src,loaded,after,back,out,pair):
            check(mean(cut,energy)-before)
            check(norm(cut)-1)
        # One balanced B signal splits into observed and diverted ports.
        kept=prec(h*h)*out
        diverted=prec(np.sqrt(1-h**4))*out
        check(norm(kept)+norm(diverted)-1)
        real,imag,fid=ports(pair,out,L)
        j1=mean(out,I)-mean(src,I)
        j2=mean(out,2-J)-mean(src,2-J)
        check(j1+j2)
        entry=dict(A=read(src,prec(h)*first),C=read(src,prec(h)*second),
          S=read(src,prec(h*h)*pair),Dopp=read(prec(h)*second,prec(h)*first),
          B=read(src,kept),K=read(pair,out),J=j1,J2=j2,flag=norm(out[:,:,:,1]),
          divert=norm(diverted)/2,realPort=real,imagPort=imag,fidelity=fid,
          inputEnergy=before-(0 if home==0 else 2),returnFidelity=norm(back[:,:,0,:]))
        for key,v in entry.items():total[key]=total.get(key,0)+weight*v
    total['residual']=residual
    return total
