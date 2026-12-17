s=open("cohorts.cpp").read().replace('a<1e-50','a<1e-19').replace('900000','4000000')
s=s.replace(' F U(F x)','''
 F median()const{
   F left=all().n/2;
   int t=root;
   while(t){
     F h=v[v[t].l].total.n;
     if(left<=h)t=v[t].l;
     else if(left<=h+v[t].own.n)return v[t].x;
     else {left-=h+v[t].own.n;t=v[t].r;}
   }
   assert(false);return 0;
 }
 F U(F x)''')
s=s.replace('int i=0,turns=0;','int i=0,turns=0;double minimum=0;int next=430;')
s=s.replace('mad=T.U(center)','minimum=T.U(T.median())/sq(sq(a));mad=T.U(center)')
s=s.replace('miss=max(miss,(double)(d*n()));','''miss=max(miss,(double)(d*n()));
    if(level==16&&x>next){
      fprintf(stderr,"%d %d %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g\\n",id,next,x,z.q,z.l,z.y,z.v,z.N,b(),e(),n()*den,U(),P());next++;
    }''')
s=s.replace('%d\\n",id,level','%d %.9g\\n",id,level').replace('xmax,nseg+(Kseg>0));','xmax,nseg+(Kseg>0),minimum);')
s=s.replace('xmax nseg','xmax nseg minimumU_A').replace('{7,8,9,14}', '{8,14}').replace('{1,2,4}','{4,8,16}')
open('refined.cpp','w').write(s)
s=s.replace('double minimum=0','double minimum=0,variance=0').replace('minimum=T.U','double f=T.prefix(center).n/s.n;variance=4*f*(1-f);minimum=T.U').replace('minimumU_A','minimumU_A signVariance').replace('%.9g\\n",id,level','%.9g %.9g\\n",id,level').replace('),minimum);','),minimum,variance);')
open('refined.cpp','w').write(s)
