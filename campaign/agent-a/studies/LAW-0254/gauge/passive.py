from pathlib import Path
s=Path("line.cpp").read_text()
def sub(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
sub('using namespace std;', 'using namespace std;\ndouble conductivity; int parity;')
sub('angle=i*dx*k','angle=parity*i*dx*k')
sub('double t=phase+sqrt(5.)*j;', 'double t=parity*(phase+sqrt(5.)*j);')
sub('o[i][l]=-dx4(F,i,l+1);o[i][l+1]=dx4(F,i,l);','''o[i][l]=-dx4(F,i,l+1);o[i][l+1]=dx4(F,i,l);
   if(l==4){
    o[i][4]-=conductivity*F[i][2];
    o[i][5]-=conductivity*F[i][3];
   }''')
sub('void step(double h){','''double heat=0;
 double work(){
  double sum=0;
  for(auto &v:F)sum+=sq(v[2])+sq(v[3]);
  return sum*32*conductivity/N;
 }
 void step(double h){''')
for i,x in enumerate(('u,a','w,b','w,d','w,e')):
 sub('rhs('+x+');','rhs('+x+');heat+=h*work()*'+['1','2','2','1'][i]+'/6;')
sub('abs(E-E0)','abs(E+t.heat-E0)')
sub('printf("%d %d','printf("%d %.5g %.10g ",parity,conductivity,t.heat);\n printf("%d %d')
sub('puts("N L','puts("parity sigma heat N L')
s=s[:s.index('  for(int N:{64')]+'''  for(double sigma:{0.,.1,1.})for(int m:{1,-1}){
   conductivity=sigma;parity=m;
   run(256,5,.005,m,seed,phase,1e-6);
  }
 }
}
'''
Path("passive.cpp").write_text(s)
