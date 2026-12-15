import numpy as np
from bubble import setup,spectrum,pair,bubble,pole,kap
setup(48)
m=.1
inv=bubble(pair(m,0,1),0)+kap
def branch(angles,L,axis):
    v=2*np.pi/L
    den=[];num=[]
    y=np.arange(L)[None,:,None]*v
    z=np.arange(L)[None,None,:]*v
    px=v if axis==1 else 0
    py=v if axis==2 else 0
    for theta in angles:
        x=np.arange(L)[:,None,None]*v+theta/L
        a,u=spectrum(m,x+px,y+py,z)
        b,w=spectrum(m,x-px,y-py,z)
        den.append(2*np.sinh((a+b)/2)**2)
        num.append(u*w*np.sinh(a+b)/(len(angles)*L**3))
    d=(np.ravel(den),np.ravel(num))
    t=2*np.arcsinh(np.sqrt(d[0].min()/2))
    E,_=pole(d,inv,t*.999999)
    return E,t,inv-bubble(d,0)
print('L d margin M threshold rest | E threshold v parallel | E threshold v across | reference photon')
for L in (16,24,32,48,64):
    p=4*np.pi/L
    ref=4*np.arcsinh(np.sin(p/4))/p
    for d in (1,2,3):
        angles={1:[0],2:[-np.pi/2,np.pi/2],3:[0,-2*np.pi/3,2*np.pi/3]}[d]
        M,T,c=branch(angles,L,0)
        r=[c,M,T]
        for a in (1,2):
            E,t,_=branch(angles,L,a)
            r.extend([E,t,np.sqrt(E*E-M*M)/p])
        r.append(ref)
        print(L,d,*('%.7f'%x for x in r))
