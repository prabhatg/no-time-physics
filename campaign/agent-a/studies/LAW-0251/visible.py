from flow import *
import subprocess,sys,io,tempfile
from concurrent.futures import ThreadPoolExecutor
def run(cfg):
 o,nu,sign,n,step=cfg
 trace,temp,energy,_=bath(sign)
 C=3*(M*5.e-12)**2
 A0=1500**4
 with tempfile.NamedTemporaryFile() as f:
  np.savetxt(f,np.column_stack([trace.x[:-1]/C,trace.c.T*[C*C,C,1,1/C]]),fmt='%.17g')
  p=subprocess.run([sys.argv[1],'.005',str(o),str(nu),'12','.1','3400',str(n),str(step),f.name],capture_output=True,text=True,check=True)
 a=np.loadtxt(io.StringIO(p.stdout),delimiter=',',skiprows=1)
 D=energy(170)/A0
 k=np.where((a[:-1,11]>D)&(a[1:,11]<=D))[0];i=k[-1]
 b=a[i]+(a[i+1]-a[i])*(D-a[i,11])/(a[i+1,11]-a[i,11])
 e=a[-1];t=temp(A0*e[11]);h=e[6]
 rho=A0*e[11];Fr=trace(rho)/C;Y=e[4]-e[14]*A0/C-Fr;V=e[5]
 ent=(4*rho-C*Fr)/(3*t)
 ent0=(4*D*A0-trace(D*A0))/(3*170)
 ratio=C*(Y*Y+V*V+3*h*Y*V-(Y/2+.75*Fr)*Y*Y)/(4*ent*target)
 def late(T):
  rho=energy(T);return ratio*target*(4*rho-trace(rho))/(3*T*rho)
 assert abs((e[4]-e[14]*A0/C)**2+V**2-4*A0/C*e[15])<1.e-8*(4*A0/C*e[15])
 return [o,nu,sign,n,step,len(k),temp(float(p.stderr.split()[8])*A0),b[0],D/sum(b[7:12]),b[9]/D,b[7]/D,t,ratio,e[9]/e[11],e[8]/e[11],ent/ent0*exp(3*(e[1]-b[1])),float(p.stderr.split()[-4]),e[7]/e[11],sum((a[:-1,11]<energy(.155)/A0)&(a[1:,11]>=energy(.155)/A0)),late(.155),late(.005),V,e[4],h,e[11]*A0/C]
print('omega nu sign n step down Tpeak xLast heatFraction B_Q roll_Q Tend ratio finalB_Q finalE_Q dilution error rollEnd upsQCD qcdRatio bbnRatio V Y h Q')
with ThreadPoolExecutor(4) as pool:
 for row in pool.map(run,[(o,v,0,192,.02) for o,v in [(.9,1),(1,1),(1.1,1),(1,.8),(1,1.2)]]+[(1,v,s,384,.01) for v in (1,1.2) for s in (0,-1,1)]):
  print(*['%.11g'%x for x in row],flush=True)
