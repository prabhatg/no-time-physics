import plane as r,numpy as np
a=.85;k=.1
print('n m t energy N grad w')
for n in [96,192,384]:
 h=2*np.pi/(n*k)
 for m in [1,2]:
  x,y=np.meshgrid(*([2*np.pi*np.arange(n)/n]*2))
  data=np.stack((a*np.cos(x+np.sin(m*y)/m),np.zeros_like(y)))
  log=np.zeros((41,15))
  r.evolve(n,h,20,len(log)-1,data,log)
  for i in (0,1,2,4,8,12,16,20,30,40):
   U,K,D,Q,N=log[i,:5];E=K+D+U
   print(n,m,i/2,*['%.12g'%z for z in (E,N,D,(K-U-D/3)/E)])
