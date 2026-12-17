from bench import *
import os,subprocess
v=[1,1,0,0,0,1,2,1,1,1,1,1,2,2]
w=[-3,2,6,8,4,9,2,4,-11,1,-9,-7]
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
  for t in ['ideal(P)+jacob(P)','ideal(P)+minor(M,2)']+(['minor(M,2)'] if v!=old else []):
   script.append('I=std('+t+'); if(I[1]==1){print("YES");}else{print("NO");}')
 script.append('quit;')
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(script)+'\n',text=True,capture_output=True,check=True)
 assert [line.strip() for line in out.stdout.splitlines() if line.strip() and not line.startswith('//')]==['YES']*(18 if v==old else 27)
 print('smooth, free and locally free',q,'ambient surjectivity checked',v!=old)
if __name__=='__main__':test(v,w)
