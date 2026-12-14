from stable import *
import os,subprocess
def onto(f,p):
 lines=['ring R=%d,(u,v,w,z),dp;'%p, 'poly a,b,c,d,e,f,g,h,i,j,k,l; ideal I;']
 for x,y in it.product(range(3),repeat=2):
  xs=['u','v']; xs.insert(x,'1')
  ys=['w','z']; ys.insert(y,'1')
  s=xs+ys
  for t,m in enumerate(f):
   for u,v in enumerate(m):
    lines.append(chr(97+2*t+u)+'='+'+'.join('*'.join([str(c)]+[s[j] for j in e]) for e,c in v.items()).replace('+-','-')+';')
  minors=','.join(f'{chr(97+2*i)}*{chr(98+2*j)}-{chr(97+2*j)}*{chr(98+2*i)}' for i,j in it.combinations(range(6),2))
  lines.append('I=std(ideal('+minors+')); if(I[1]==1){print("yes");}else{print("no");}')
 lines.append('quit;')
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(lines)+'\n',capture_output=True,text=True,check=True)
 a=[t.strip() for t in out.stdout.splitlines() if t.strip() and not t.startswith('//')]
 assert len(a)==9 and set(a)<={'yes','no'},out.stdout
 return a.count('yes')
if __name__=='__main__':
 n=onto(make(*candidate),10007)
 assert n==9
 print("candidate ambient surjective modulo 10007",n)
