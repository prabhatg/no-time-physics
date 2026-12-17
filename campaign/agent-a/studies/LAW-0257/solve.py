import numpy as np,ctypes as c
from itertools import combinations
from concurrent.futures import ThreadPoolExecutor
f=c.CDLL('./wave.so').run
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f.argtypes=[c.c_int]*6+[P]*2
X=(0,1,4,6);Y=(0,1,3,7)
cases=[(12,X),(12,Y),(24,(0,1,3,8,10,12,16,18,21)),(24,(0,2,4,6,9,11,14,17,20)),(24,(0,1,4,7,8,11,14,16,19,22)),(24,(0,1,2,7,9,11,15,16,18,21)),(12,(0,1,2,3))]
def calc(count,S,L,A,frames=60,grav=0,linear=0,sub=2):
 assert (L*sub)%5==0
 n=count*3*L;z=np.zeros(4*n);x=np.arange(n)/L
 for i in S:
  u=((x-3*i+1.5*count)%(3*count)-1.5*count)/.9
  b=np.abs(u)<1;z[n:2*n][b]=A*np.exp(1-1/(1-u[b]**2))
 tab=np.zeros((frames+1,11))
 f(n,L,sub,frames,grav,linear,z,tab)
 assert np.isfinite(tab).all()
 k,g,u,N,Q,h,W,V,D,lo,hi=tab.T
 E=k+g+u;T=4*u+2*g-2*k;w=(E-T)/(3*E)
 return np.array([T,N,Q,h,E,w,k,g,u,W,V,D,lo,hi]).T,z.reshape(4,n)
def emit(file,*x):print(*['%.12g'%v for v in x],file=file)
def mainjob(job):
 L,A,linear,sub=job
 out=[]
 for S in [X,Y]:
  a,z=calc(12,S,L,A,150,1,linear,sub)
  power=abs(np.fft.rfft(z[1]))**2
  out.append((a,power[len(power)//2:].sum()/power.sum()))
 return job,out
if __name__=='__main__':
 js=[(L,A,0,2) for A in [.1,.4] for L in [20,40,80]]+[(80,.4,1,2),(80,-.4,0,2),(80,.4,0,4)]
 with ThreadPoolExecutor(3) as pool,open('cases.log','w') as g,open('history.log','w') as h:
  print('L A linear sub E0 err uv pre DT48 DN48 Dw48 DV48 Dw78 DwLate firstOpposite',file=g)
  print('L A train t theta N Q yp E w K G U W V D min max',file=h)
  for (L,A,l,s),((x,xu),(y,yu)) in pool.map(mainjob,js):
   d=y-x
   t=np.where((x[:,5]+1/3)*(y[:,5]+1/3)<0)[0]
   emit(g,L,A,l,s,x[0,4],max(max(abs(a[:,4]-x[0,4])) for a in (x,y)),max(xu,yu),max(abs(d[:19,0])),*d[24,[0,1,5,10]],max(abs(d[:40,5])),max(abs(d[:,5])),t[0]/5 if len(t) else -1)
   if L==80 and A>0 and not l and s==2:
    for j,a in enumerate([x,y]):
     for b,row in enumerate(a):emit(h,L,A,j,b/5,*row)
