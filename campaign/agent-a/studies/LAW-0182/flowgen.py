from pathlib import Path
s=Path("bulk.cpp").read_text()
s=s[:s.index(" int extra=")]+s[s.index(" int extra="):s.index("  if(false)")]+"""
  double H[2]={},av[2]={};
  for(int j=0;j<6;j++){
    double g=0,k=0;
    int t=tm[j];
    for(int x=0;x<V;x++){
       int p=6*x+j; double r=sin(P[p])/c[p],v=cos(P[p]);
       g+=r+K[t]*sin(P[p]);k+=v/c[p]-r*r+K[t]*v;av[t]+=v;
    }
    H[t]+=k-g*g;
  }
  printf("%d %d %.9g %.9g %.9g %.9g\\n",it,accepted,H[0]/(3*V),H[1]/(3*V),av[0]/(3*V),av[1]/(3*V));
 }
}
"""
s=s.replace(' int dx[]',''' int tm[6]={0,0,1,0,1,1};
 int mode=atoi(argv[4]);
 double l=mode==0?1.:.5, h=m*m+1+l;
 double B[2]={b,pow(h*h-1-l*l,2)/(2*l*l)-1},K[2]={mode==2?1.:0.,mode==2?1./.81:0.};
 int dx[]''').replace('=b-cos(P[6*x+p])','=B[tm[p]]-cos(P[6*x+p])').replace('FILE *f=fopen(argv[4],"wb");','').replace('3600','4800')
s=s.replace('nc[6];int k','nc[6],a=0;int k').replace('num*=c[j];den*=(nc[k++]=b-cos(P[j]+s*delta));','num*=c[j];den*=(nc[k]=B[tm[j%6]]-cos(P[j]+s*delta));a+=K[tm[j%6]]*(nc[k++]-c[j]);').replace('den*rand01()<num','den*rand01()<num*exp(-a)').replace('loss+=log((b-cos(P[a]+delta))/c[a]);','double z=B[tm[p]]-cos(P[a]+delta);loss+=log(z/c[a])+K[tm[p]]*(z-c[a]);').replace('c[a]=b-cos(P[a]);','c[a]=B[tm[p]]-cos(P[a]);')
s=s.replace('ns=L<=6?2400:1600','ns=2400').replace('gen(1820000','gen(atoi(argv[4])*1000000+3820000')
print(s)
