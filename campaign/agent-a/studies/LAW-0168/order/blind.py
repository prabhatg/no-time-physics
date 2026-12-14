"""Unscaled sufficient statistics. No point coordinates, dates or detector targets."""
import csv
import sys
from subprocess import run
from numpy.random import Generator,PCG64
cases=[]
for d in (2,4):
 for mean in (512,2048):
  for i in range(48):
   seed=1680000+10000*d+mean+i
   n=Generator(PCG64(seed)).poisson(mean)
   cases.append((d,mean,seed,n))
params=''.join(f'{d} {n} {seed}\n' for d,m,seed,n in cases)
results=run([sys.argv[1]],input=params,text=True,capture_output=True,check=True).stdout.splitlines()
assert len(results)==len(cases)
o=csv.writer(sys.stdout,lineterminator='\n')
o.writerow(['d','mean','seed','N','H','T1','T2']+[s+str(i) for i in (1,2) for s in ('p','q','pq','r','s','rs','linksSum','linksN')])
for case,result in zip(cases,results):
 o.writerow(list(case)+result.split())
