"""Use the original G2502630-v1 file directory as argv[1]."""
import numpy as np,sys,hashlib
from pathlib import Path
base=Path(sys.argv[1])
with open('gw.txt','w') as out:
 print('# source, frequency (Hz), C, sigma or frequency and ASD',file=out)
 for line in Path('sources.sha256').read_text().splitlines():
  h,name=line.split()
  f=base/name
  assert hashlib.sha256(f.read_bytes()).hexdigest()==h
  a=np.loadtxt(f)
  ok=(a[:,0]>=30)&(a[:,0]<=50)
  if a.shape[1]==4:ok &= a[:,3]==1
  if a.shape[1]>=3:ok &= np.isfinite(a[:,2])&(a[:,2]>0)
  for row in a[ok,:3]:
   print(name.split('.')[0].replace('C_','')[:7] if 'asd' not in name else name[0],*('%.16g'%x for x in row),file=out)
