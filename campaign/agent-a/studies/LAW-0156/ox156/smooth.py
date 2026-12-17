from itertools import product,combinations
from hashlib import sha256
import os,subprocess
def equations(seed):
 A={m:int(sha256(str((seed,m)).encode()).hexdigest(),16)%79-39 or 1 for m in product(range(2),repeat=5) if sum(m)%2==0}
 return A,{tuple(1-b for b in m):c for m,c in A.items()}
def smooth(seed,p=10007):
 A,B=equations(seed)
 assert all(c%p for c in (A|B).values()) and len(A|B)==32
 for bits in product([1,-1],repeat=5):
  for k in [0,1]:
   assert sum(c*(-1)**(k*(sum(m)//2)+sum(a for a,x in zip(m,bits) if x<0)) for m,c in A.items())%p
 lines=[f'ring R={p},(a,b,c,d,e),dp;poly f,g;ideal I; matrix M[2][5];']
 for bits in product(range(2),repeat=5):
  def poly(A):return '+'.join(str(c)+''.join('*'+x for x,h,t in zip('abcde',m,bits) if h!=t) for m,c in A.items()).replace('+-','-')
  lines.append(f'f={poly(A)};g={poly(B)};M=jacob(ideal(f,g));I=std(ideal(f,g)+minor(M,2)); if(I[1]==1){{print("yes");}}else{{print("no");}}')
 lines+=['quit;']
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True).stdout
 assert [x.strip() for x in out.splitlines() if x.strip() and not x.startswith('//')]==['yes']*32,out[:400]
 print('smooth free',seed,p,'32 charts, 96 fixed points missed')
if __name__=='__main__':
 for seed in (156,15607):smooth(seed)
