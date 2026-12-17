from grid import *
def more():
 for cap,n in [(75,1024),(150,1536)]:
  yield ('uvwide'+str(cap),.0025,n,.02,1e12,.01,1400,0,.003,cap)
 for j in [-1,1]:
  yield ('fine'+str(j),.01*np.exp(j*.0005),768,.01,100,.01,520,0,.003)
from scipy.interpolate import PchipInterpolator
print(open('grid.log').readline().strip())
v=[]
with ThreadPoolExecutor(4) as pool:
 for a,(line,y,spec) in zip(more(),pool.map(run,more())):
  print(line,end='',flush=True)
  assert float(line.split()[-3])<1e-7
  e=y[:,7]+y[:,8]
  for threshold in [.006,.04,.02,.01]:
   if e[-1]>threshold:continue
   j=np.where(e<threshold)[0][0]
   b=y[j-2:j+3]
   R=PchipInterpolator(-e[j-2:j+3],b,axis=0)(-threshold)
   print(a[0],threshold,'N q vector_frac','%.11g %.11g %.11g'%(R[1],R[2],R[8]/threshold))
   if a[0].startswith('fine'):v.append([R[1],R[2],R[8]/threshold])
for e,d in zip([.006,.04,.02,.01],(np.array(v[4:])-np.array(v[:4]))/.001): print('slope',e,'%.11g %.11g %.11g'%tuple(d))
