from bench import *
import os,subprocess
from screen import trial
v=trial(0)
w=[-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931]
def test(v,w,q=10009):
 p=shape(w)
 z=next(n for n in range(2,q) if pow(n,3,q)==1)
 assert all(w[j]%q for j in [0,2,3])
 tests=[]
 for j,k,h in product(range(3),repeat=3):
  vals=[0,j,2*j-h,0,k,2*k+h]
  r=sum(c*pow(z,sum(vals[i] for i in m)%3,q) for m,c in p.items())%q
  tests.append(r)
 assert all(tests),tests
 script=['ring R='+str(q)+',(a,b,c,d),dp;poly P; ideal I;matrix M[2][6];']
 for l,r in product(x,y):
  n=iter('abcd')
  ns=['1' if i in [l,r] else next(n) for i in range(6)]
  expr=lambda u:('+'.join(str(c)+'*'+'*'.join(ns[i] for i in m) for m,c in u.items()) or '0').replace('+-','-')
  script.append('P='+expr(p)+';')
  for i,a in enumerate(monad(v)):
   for j,b in enumerate(a):script.append(f'M[{j+1},{i+1}]='+expr(b)+';')
  for t in ['ideal(P)+jacob(P)','ideal(P)+minor(M,2)']:
   script.append('I=std('+t+'); if(I[1]==1){print("YES");}else{print("NO");}')
  script.append('I=std(minor(M,2));print(vdim(I));')
 script.append('quit;')
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(script)+'\n',text=True,capture_output=True,check=True)
 result=[line.strip() for line in out.stdout.splitlines() if line.strip() and not line.startswith('//')]
 print(q,result)
 assert result==[s for l,r in product(x,y) for s in ['YES','YES',str(int(l==r-3))]]
 print('smooth, free, locally free, exactly three simple ambient defects')
if __name__=='__main__':
 for q in [10009,10039]:test(v,w,q)
 test(v,[-2,-1,1,1,1,2,2,2,0,0,-1,0],10009)
