import os,sys,subprocess,tempfile
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
cmd=str(Path(sys.argv[1]).resolve())
def cases():
 for tag,r in zip(['off','f100','f40','f20','f10','f5','f25'],[0,.1,.04,.02,.01,.005,.0025]):
  for i in ([1] if r==0 else [1,2]):
   yield(tag+'_'+str(i),r,192*i,.04/i,100,.01,1400,0,.003)
 for a in [('reverse',-.01),('passive',.01),('early',.01),('narrow',.01),('high',.01),('late',.01)]:
  name,r=a
  yield(name,r,192,.04,{'high':200,'narrow':50}.get(name,100),.005 if name=='early' else .01,5200 if name=='late' else 1400,int(name=='passive'),.006 if name=='narrow' else .003)
def run(a):
 with tempfile.TemporaryDirectory() as d:
  log=subprocess.check_output([cmd]+list(map(str,a)),cwd=d,text=True)
  p=Path(d)
  data=np.loadtxt(p/(a[0]+'.csv'),delimiter=',',skiprows=1)
  spec=np.loadtxt(p/(a[0]+'.spec'),delimiter=',',skiprows=1)
  return (log,data,spec)
def fmt(a):return ','.join('%.11g'%v for v in a)
def main():
 jobs=list(cases())
 print('name r nodes step low high seed xinitial Ninitial xexit Nexit x1e-4 xpeak peak_A Tequiv_max maxfrac down170 bestfrac lastfrac xend bend_A fieldend_A forward_A returned_A variation_q maxbalance maxkick steps')
 with ThreadPoolExecutor(4) as pool,open('path.csv','w') as f, open('spectrum.csv','w') as g,open('sections.csv','w') as h:
  f.write('case,x,N,q,l,Y,V,h,field_A,vector_A,positive_A,negative_A,trace_A,Teq,work_A,return_A,absdq,balance\n')
  g.write('case,k_over_m_a46,nplus,nminus\n')
  h.write('case,event,x,N,q,l,Y,V,h,field_A,vector_A,positive_A,negative_A,trace_A,Teq,work_A,return_A,absdq,balance\n')
  for a,(log,data,spec) in zip(jobs,pool.map(run,jobs)):
   print(log,end='',flush=True)
   assert np.isfinite(data).all()
   if not a[7]:assert float(log.split()[-3])<1.e-7
   tag=a[0]
   if tag in ['f10_2','f5_2','f25_2','off_1']:
    for i,row in enumerate(data):
     if i%16==0 or (tag=='f10_2' and 426<row[0]<514):f.write(tag+','+fmt(row)+'\n')
    for row in spec:g.write(tag+','+fmt(row)+'\n')
   T=data[:,12]
   for event,idx in [('peak',np.argmax(T)),('end',-1)]+[('up' if T[j+1]>170 else 'down',j+1) for j in np.where((T[:-1]-170)*(T[1:]-170)<0)[0]]:
    h.write(tag+','+event+','+fmt(data[idx])+'\n')
   if tag=='f10_1': original=data
   if tag=='reverse':
    data[:,[9,10]]=data[:,[10,9]]
    assert np.allclose(data,original,rtol=1e-8,atol=1e-15)
if __name__=='__main__':main()
