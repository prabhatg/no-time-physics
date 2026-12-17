"""Explore the narrow pass near omega=1. Interpolate actual crossings and keep the last."""
import sys,subprocess,numpy as np,io
from concurrent.futures import ThreadPoolExecutor
D=106.75*np.pi**2*170**4/30/1500**4
def run(case):
 o,step,top,n=case
 p=subprocess.run([sys.argv[1],'.005',str(o),'1',str(top),'.1','950',str(n),str(step)],capture_output=True,text=True,check=True)
 a=np.loadtxt(io.StringIO(p.stdout),delimiter=',',skiprows=1)
 k=np.where((a[:-1,11]>D)&(a[1:,11]<=D))[0]
 assert len(k)==int(p.stderr.split()[13])
 i=k[-1]
 b=a[i]+(a[i+1]-a[i])*(D-a[i,11])/(a[i+1,11]-a[i,11])
 t=170*(a[-1,11]/D)**.25
 return [o,step,top,n,len(k),b[0],D/sum(b[7:12]),b[9]/D,b[7]/D,t,a[-1,15]/a[-1,11]*.75*t/.4374643e-9]
print('omega step high n down xLast heatFraction B_Q roll_Q TeqEnd proxy')
with ThreadPoolExecutor(4) as pool:
 jobs=[(i/100,.02,12,192) for i in range(85,116)]
 a=list(pool.map(run,jobs))
 best=max(a,key=lambda row:row[6])[0]
 for row in a+list(pool.map(run,[(o,.01,top,384) for top in (12,48) for o in sorted(set([best,1.]))])):
  print(*['%.11g'%x for x in row])
