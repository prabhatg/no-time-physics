import numpy as np
from itertools import product
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from probe import geometry
L=16
d,B,C,R,_=geometry(L)
Lf=B.T@B
H=C.T@C
K=Lf@C@H-4*C@(d.T@d)
k=np.indices((L,L,L)).reshape(3,-1).T*2*np.pi/L
ph=np.exp(1j*k)
# Block symbols in cell-origin phases with explicit oriented edges.
V=L**3
Rk=np.zeros((V,12,3),complex)
for i in range(3):
    j=(i+1)%3
    Rk[:,4*i,i]=1
    Rk[:,4*i+1,j]=ph[:,i]
    Rk[:,4*i+2,i]=-ph[:,j]
    Rk[:,4*i+3,j]=-1
B0=np.roll(np.eye(4),-1,axis=0)-np.eye(4)
Bf=np.kron(np.eye(3),B0)
evals,U=np.linalg.eigh(Bf.T@Bf)
A=(U*np.sqrt(np.maximum(2*evals*(evals>.1),0)))@U.T
T=Bf@A
# n=A^+ p, θ=A q so Hkin=|p|²/2.
M=.5*T.T@(np.eye(12)-Rk@Rk.conj().transpose(0,2,1)/4)@T
lam,O=np.linalg.eigh(M)
assert lam.min()>-1e-10
w=np.sqrt(np.maximum(lam,0)*(lam>1e-10))
for path,ideal in [('x',3),('xx',6),('xy',5),('xxx',9),('xyXY',9),('xX',0)]:
    j=np.zeros((3,L,L,L))
    x=np.zeros(3,int)
    for letter in path:
        a='xyz'.index(letter.lower())
        if letter.isupper():x[a]-=1
        j[(a,*x)]+=1 if letter.islower() else -1
        if letter.islower():x[a]+=1
    j=j-np.roll(j,L//2,axis=-1)
    assert np.all(j.sum((1,2,3))==0)
    j=j.ravel()
    rho=d.T@j
    for alt in (0,1):
        shift=B.T@R@j/4-alt*33/2752*(K@rho)
        assert max(abs(C.T@shift-rho))<1e-10
        modes=np.fft.fftn(shift.reshape(3,L,L,L,4),axes=(1,2,3),norm='ortho')
        modes=modes.transpose(1,2,3,0,4).reshape(-1,12)
        assert np.max(abs(modes[0]))<1e-10
        comp=np.einsum('vji,vj->vi',O.conj(),modes@A)
        power=abs(comp)**2/2
        mean=np.sum(power)
        floor=np.sum(power[w==0])
        ks=4*np.sin(np.pi*np.arange(L)/L)**2
        a,b,c=ks[:,None,None],ks[None,:,None],ks[None,None,:]
        s=a+b+c-3*(a*b+a*c+b*c)/16
        s[0,0,0]=np.inf
        assert abs(floor-np.mean(abs(np.fft.fftn(rho.reshape(L,L,L)))**2/s))<1e-9
        var=np.sum(power*w)
        assert abs(mean-shift@(Lf@shift))<1e-9
        if not alt or path in ('x','xyXY','xX'): assert abs(mean-ideal)<1e-9
        if path=='xX': assert mean==0 and var==0
        else: assert var>1e-3
        print(path,alt,'work %.9f floor %.9f variance %.9f'%(mean,floor,var))
        print('quartic loss at g=1 b=mean + [-1,0,1]',*(('%.9f'%((4+var+r*r)/12)) for r in (-1,0,1)))
