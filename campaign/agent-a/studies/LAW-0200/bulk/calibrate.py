import numpy as np
W,L=16,64
a=2*np.pi/W
p=2*np.pi*np.arange(L)/L
k=3*(2+np.cosh(a))/(2+np.cos(p))-2
e=np.arccosh(k)
f=(e/a)**2-1
d=2*e/a*(k+2)*np.sin(p)/((2+np.cos(p))*np.sinh(e))
x=np.sqrt(1+f[:,None,None]+f[None,:,None]+f)
r=d**2/(16*x**5)
print(round(1e8*np.sum(r*(1-5*d[:,None]**2/(4*x**2)))/(a**2*np.sum(1/x))))
