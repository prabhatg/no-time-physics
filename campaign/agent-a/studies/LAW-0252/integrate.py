from pathlib import Path
s=Path('lock.cpp').read_text()
s=s[:s.index('   if(t%')]+'''
   double *p=out+3*t;
   p[0]+=dot(c.e[0],c.b[1])+dot(c.e[1],c.b[0]);
   p[2]+=c.heat+c.birth;
   for(int i=0;i<2;i++){
    double S=dot(c.e[i],c.b[i]);p[1]+=6*S*S;p[2]+=(norm(c.e[i])+norm(c.b[i]))/2;
   }
'''+s[s.index('   if(t==6*steps)'):]
Path('integrate.cpp').write_text(s)
