"""Projective smoothness by unit Jacobian ideals on every affine chart."""
from model import *
import subprocess,os,sys
def run(seed,p):
 f=polys[seed]
 assert all(f.get(tuple(x for k in bits for x in (2*k,2-2*k)),0)%p for bits in product(range(2),repeat=4))
 for roots in product((1,-1),repeat=4):
  for j in range(2):
   assert sum(c*s.prod(r**a for r,a in zip(roots,m[1::2]))*(-1)**(j*(sum(m[1::2])//2)) for m,c in f.items())%p
 lines=['ring R=%s,(a,b,c,d),dp;'%p,'poly F; ideal I;']
 for b in product(range(2),repeat=4):
  terms=[str(v)+''.join('*%s^%d'%(a,m[2*j+k]) for j,(a,k) in enumerate(zip('abcd',b)) if m[2*j+k]) for m,v in f.items()]
  lines+=['F='+'+'.join(terms).replace('+-','-')+';','I=std(ideal(F)+jacob(F));','if(I[1]==1){ print("pass"); }else{print("FAIL");}']
 lines+=['quit;']
 r=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(lines)+'\n',capture_output=True,text=True,check=True)
 assert [x.strip() for x in r.stdout.splitlines() if x.strip() and not x.startswith('//')]==['pass']*16,r.stdout[:600]
 print(seed,p,'smooth 16 charts, misses 48 fixed vertices')
if __name__=='__main__':
 for seed in seeds:run(seed,int(sys.argv[1]) if len(sys.argv)>1 else 10007)
