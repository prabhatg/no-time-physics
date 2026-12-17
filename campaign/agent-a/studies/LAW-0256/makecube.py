from pathlib import Path
s=Path("area.cpp").read_text().replace("l=n*n,stride=n+4","l=n*n*n,stride=n+4,plane=n*stride").replace('field(stride*(n+4))','field(stride*(n*n+4))')
s=s.replace('i<n;i++','i<n*n;i++')
a=s.index('  for(int i:{-2')
b=s.index(' const double c=',a)
s=s[:a]+''' };
 auto off=[&](int i,int j,int d){return ((i+d+n)%n-i)*stride+((j+d+n)%n-j)*plane;};
'''+s[b:]
s=s.replace('double *a){','double *a,int i){').replace('  return c*','''  int u=i%n,v=i/n;
  return c*''').replace('(a[-stride]+a[stride])','(a[off(u,v,1)%1+((u+1)%n-u)*stride]+a[((u-1+n)%n-u)*stride])+ (a[((v+1)%n-v)*plane]+a[((v-1+n)%n-v)*plane])').replace('off(u,v,1)%1+','').replace('60*a[0]','90*a[0]').replace('(a[-2*stride]+a[2*stride])','(a[((u+2)%n-u)*stride]+a[((u-2+n)%n-u)*stride])+(a[((v+2)%n-v)*plane]+a[((v-2+n)%n-v)*plane])')
s=s.replace('lap(a+j)','lap(a+j,i)').replace('lap(a)','lap(a,i)')
s='\n'.join(l for l in s.splitlines() if 'auto off=' not in l)+'\n'
Path('cube.cpp').write_text(s)
