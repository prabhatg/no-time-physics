import numpy as np,sys
X=np.loadtxt(sys.argv[1]).reshape(18,320,-1)
def calc(x):
 u=x.mean(0); out=list(u[[7,8,9,10]])
 out.append((u[12:23:2]-np.var(x[:,11:23:2],axis=0)).mean())
 # lag-zero to lag-one exponential decrement. tree charged channel has a static source
 z=u[23:].reshape(7,5)
 for l in [0,1,2]:
  with np.errstate(all='ignore'):
   E=np.log(z[:,l]/z[:,l+1])
   E[(z[:,l]<=z[:,l+1])|(z[:,l+1]<=0)]=np.nan
   out.extend(E)
   for j in [1,4]:
    out.extend(E[j+1:j+3]/np.sqrt(E[j]**2-E[0]**2))
 return np.array(out)
def tau(x):
 d=x-x.mean();a=np.correlate(d,d,'full')[len(x)-1:]/sum(d*d);r=.5
 for i in range(1,len(a)-1,2):
  if a[i]+a[i+1]<=0:break
  r+=a[i]+a[i+1]
 return r
def jack(x):
 a=np.array([calc(np.delete(x,np.s_[i:i+32],axis=0)) for i in range(0,len(x),32)])
 return calc(x),3*a.std(0)
def fmt(x,e):return ' '.join(f'{v:.5g}({s:.2g})' for v,s in zip(x,e))
res=[]
for x in X:
 y,e=jack(x);res.append((y,e))
 print('L T beta hot',x[0,:4].astype(int),'accept',x[:,6].mean(),'tau gauge matter density B C',np.round([tau(x[:,j]) for j in [7,8,9,39,44]],2))
 print('action matter density plaq stiff',fmt(y[:5],e[:5]))
 for j in range(5,len(y),11):
  print('lag',(j-5)//11,'E0 C100 A100 B100 C110 A110 B110 ratios',fmt(y[j:j+11],e[j:j+11]))
 print('correlators',x[:,23:].mean(0).reshape(7,5).round(6))
y,e=np.array(res).transpose((1,0,2))
print('ratio diagnostics over all starts')
for j in [12,23,34]:
 a=y[:,j:j+4];s=e[:,j:j+4]
 print('finite blocks /72 and 1pct band',np.isfinite(s).sum(),((abs(a-1)+1.96*s)<.01).sum())
for i in range(0,18,6):
 for j in [i,i+1]:
  print('L,hot',X[j,0,[0,3]].astype(int),'apparent free energy change beta2 to 8, trapezoid',round(y[j,0]+3*y[j+2,0]+2*y[j+4,0],6))
