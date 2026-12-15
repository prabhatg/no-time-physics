import numpy as np
def init(W,L,e=1/8,eta=0):
 a=2*np.pi/W;V=(a*L)**3
 i=np.arange(L);t=2*np.pi*i/L
 k=2*np.sin(t/2)/a
 w=np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(t))-2)/a
 light=np.arccosh(9/(2+np.cos(t))-2)/a
 y,z=np.triu_indices(L//2+1)
 d=lambda y:1+(y%(L//2)!=0).astype(int)
 deg=d(y)*d(z)*(1+(y!=z).astype(int))
 s=k[y]**2+k[z]**2
 pot=[];G=[];O=[];jz=[]
 for j in i:
  om=np.hypot(light[j],np.hypot(light[y],light[z]))
  u=k[j]**2+s
  m=u>0
  pot.append((deg[m]/u[m]).sum()*e/V)
  J=(w-np.roll(w,j))/k[j] if j else (2+np.cosh(a*w))*np.sin(t)/((2+np.cos(t))*np.sinh(a*w))
  g=e*deg[m]*s[m]/(2*V*u[m]*om[m])*(1+eta*a*a*u[m]/4)**2
  G.append(g);O.append(om[m]);jz.append(J)
 U=np.array(pot)[(i[:,None]-i)%L]
 return i,w,light,G,O,np.array(jz),U
