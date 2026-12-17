from run import *
from scipy.special import spherical_jn
from scipy.integrate import cumulative_trapezoid
def task(job):
 idx,(n,k0,km,seed,amp,order,cap,Y,damp,end)=job
 row,a,_=run(job)
 t,y,s,w,K,D,U,y4,Q,L,e,r,over,neg,lo,hi,cr,n2,hit=a.T
 # extrapolated constant in Y=sqrt(8)/(z+offset)
 offset=sqrt(8)/Y+float(-quad(lambda x:1/p(x),Y,top)[0])
 pred=seeds(n,k0,km,seed,amp,order,Y)[2]
 wave=np.fft.fftfreq(n)*n
 k2=(n*k0/pi*np.sin(pi*wave/n))**2*(1+int(order==4)*np.sin(pi*wave/n)**2/3)
 k=np.sqrt(k2[:,None,None]+k2[None,:,None]+k2[None,None,:])
 P=abs(np.fft.fftn(pred.reshape(n,n,n))/n**3)**2
 u=P>P.max()*1.e-15
 def sr(z):
  j=k[u]*(z+offset)
  return (z+offset)**4/1280*sqrt(P[u]@(15*spherical_jn(2,j)/j**2)**2)
 def event(c):return t[c][0] if c.any() else -999.
 values=[]
 for q in [.01,.10,.25]:
  vals=[event(s>q*abs(y)),brentq(lambda z:sr(z)-q,10,450)]
  values.extend(vals)
 for z in [150,200,250,300,330]:
  values.extend([sr(z),np.interp(z,t,s/y),np.interp(z,t,neg),np.interp(z,t,hi),np.interp(z,t,y)*(z+offset)/sqrt(8)])
 return [idx,n,k0,km,seed,*values[:6],row[20],row[22],max(D),Q[-1],event(hi*(t>100)>.1),*values[6:]],a
def extend():
 for seed in range(257,265):yield 16,.005,.02,seed,1,4,.08,.1,1,330
 for n,k0,km in [(16,.005,.02),(24,.005,.02),(32,.005,.02),(32,.0025,.02),(32,.005,.04)]:
  yield n,k0,km,254,1,4,.08,.1,1,330
if __name__=="__main__":
 print('id n k0 km seed meas01 lin01 meas10 lin10 meas25 lin25 sign1 err grad heat exitIR',' '.join(f'{q}{t}' for t in [150,200,250,300,330] for q in ['lin','sim','neg','hi','mean']))
 with ThreadPoolExecutor(4) as pool,open('late.csv','w') as f:
  print('id,t,y,sigma,p,K,D,U,y4,Q,L,e,rms,over,neg,lo,hi,corr,n2,event',file=f)
  for row,a in pool.map(task,enumerate(extend())):
   print(*['%.10g'%x for x in row],flush=True)
   if row[0] in [10,11,12]:
    for r in a[a[:,0]>200]:print(row[0],*['%.12g'%x for x in r],sep=',',file=f)
