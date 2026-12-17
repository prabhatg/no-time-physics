from pathlib import Path
import subprocess as sp
s=Path('shell/shell.cpp').read_text().replace('double* out){','double* out,double* sense){')
s=s.replace('  double row[]','''  for(int b=0;b<3;b++){
   int j=(2+3*b)*L;
   sense[a*6+2*b]=(z[n+j-1]+z[n+j])/2;
   sense[a*6+2*b+1]=(z[j]-z[j-1])/h;
  }
  double row[]''')
Path('sense.cpp').write_text(s)
sp.run('g++ -std=c++17 -shared -fPIC -O3 -ffp-contract=off sense.cpp -o sense.so'.split(),check=True)
src=Path('shell/test.py').read_text().split('def evolve(')[0]
exec(src.replace('shell.so','sense.so').replace('P,P]','P,P,P]'))
print('L A r inward outward hiIn hiOut netIn cross')
for L in (32,64):
 r=(np.arange(40*L)+.5)/L
 y,p=ini(r)
 for a in (0,1e-4,-1e-4,.001,-.001):
  s=np.empty((52*L+1,6));out=np.empty((52*L+2,8))
  run(L,0,np.r_[y,p+a*bump(r,10.25)],out,s)
  if a==0:base=s;continue
  for j,R0 in enumerate((2,5,8)):
   v,d=(s[:-1,2*j:2*j+2]-base[:-1,2*j:2*j+2]).T
   def power(q):
    z=8*R0**2*13*abs(np.fft.fft(q,norm='forward'))**2
    return np.array([z.sum(),z[abs(np.fft.fftfreq(len(q),1/(4*L)))*2*np.pi>1].sum()])
   i,ii=power(v+d);o,oo=power(v-d);cross=32*R0**2*13*np.mean(v*d)
   assert abs(i-o-cross)<1e-12
   print(L,a,R0,*['%.10g'%x for x in [i,o,ii,oo,i-o,cross]])
