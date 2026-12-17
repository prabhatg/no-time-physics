#define main previous
#include "base/measure.cpp"
#undef main
using Wave=vector<array<C,2>>;
struct Reader:M{
 using M::M;
 vector<C> g,z;
 int t0;
 void op(V& x,V& y,double a){
    H(x,y); if(a==0)return;
    for(int i=0;i<N;i++)for(int j=0;j<3;j++){
      int k=fwd[i][j];C e=link[i][j];
      for(int l=0;l<2;l++){
       C r=a*(x[i][l]-e*x[k][l]);y[i][l]+=r;y[k][l]-=conj(e)*r;
      }
    }
 }
 V cg(V r,double a){
    V x(N),u(N),l=r,init=r;double rr=scalar(r,r);
    for(int j=0;j<360&&rr>1e-20;j++){
      op(l,u,a);double h=rr/scalar(l,u);
      for(int i=0;i<N;i++){add(x[i],h,l[i]);add(r[i],-h,u[i]);}
      double v=scalar(r,r);
      for(int i=0;i<N;i++)for(int k=0;k<2;k++)l[i][k]=r[i][k]+(v/rr)*l[i][k];
      rr=v;
    }
    op(x,u,a);for(int i=0;i<N;i++)add(u[i],-1.,init[i]);assert(scalar(u,u)<1e-18);return x;
 }
 // wave pair +/-k, rest, or (-k,0) with a uniform +k/2 connection
 Wave get(int ray,int half,double a,bool anti){
    int S=N/T;
    V w(N),src(N);
    for(int i=0;i<N;i++){
      int x=level[0][i];double arg=pi/L*(ray==0?0:p[x][0]+(ray==2?p[x][1]:0));
      C b=conj(g[i])/sqrt(S);
      w[i]={b*cis(-arg),half?b:b*cis(arg)};
      if(i/S==t0)src[i]=w[i];
    }
    V y=cg(src,a);Wave wave(T);
    for(int i=0;i<N;i++){
      int t=(i/S-t0+T)%T;
      for(int j=0;j<2;j++)wave[t][j]+=(anti&&i/S<t0?-1.:1.)*conj(w[i][j])*y[i][j];
    }
    return wave;
 }
 vector<double> read(int root){
    setup();
    int S=N/T;t0=root/S;double err;
    g=dress(root,err);
    z.assign(T,1);vector<C> tem(T);
    for(int i=0;i<N;i++)tem[i/S]+=g[i]*link[i][3]*conj(g[fwd[i][3]]);
    for(int t=1;t<T;t++){C c=tem[(t0+t-1)%T];assert(abs(c)>1e-10);z[t]=z[t-1]*c/abs(c);}
    vector<double> out={err};
    auto original=U;
    Wave waves[3][5];
    for(int m=0;m<3;m++){
      bool anti=m==1;
      for(int ray=0;ray<=2;ray++)waves[m][ray]=get(ray,0,m==2?.125:0,anti);
      if(m==2)break;
      for(int j=0;j<2;j++){
        C e=cis(pi/(2*L));
        for(auto& u:U)u[j]*=e;
        setup();waves[m][3+j]=get(j+1,1,0,anti);
      }
      U=original;
      if(m==0)for(int x=0;x<F;x++)if(p[x][3]==2*T-1)U[x][3]*=-1.;
      setup();
    }
    for(int m=0;m<3;m++)for(int t=0;t<=T/2;t++){
      C v[5][2]={};
      for(int i=0;i<(m==2?3:5);i++)for(int j=0;j<2;j++)
         v[i][j]=m==1?.5*(waves[0][i][t][j]+waves[1][i][t][j]):waves[m][i][t][j];
      for(int i=0;i<5;i++){
         C a=v[i][0],b=v[i][1];
         out.push_back(real(conj(a)*b));
         out.push_back(.5*real(z[t]*(a+b)));
         if(i==1||i==2)out.push_back(.5*real(conj(v[0][0])*(a+b)));
      }
    }
    return out;
 }
 vector<double> photon(){
    // fine curls at the plaquette midpoint, all cubic rotations, all fine time origins
    vector<double> out;
    vector<array<double,9>> B(F);
    for(int x=0;x<F;x++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
        B[x][i*3+j]=imag(loop(x,i,j));B[x][j*3+i]=-B[x][i*3+j];
    }
    for(int scale:{1,2})for(int ray:{1,2}){
      double k=pi*scale/L;
      vector<C> tab(2*L);for(int j=0;j<2*L;j++)tab[j]=cis(j*k);
      vector<double> sum((T/2+1)*2);int num=0;
      for(int a=0;a<3;a++)for(int b=0;b<3;b++)if(a!=b)for(int s:{-1,1}){
        if(ray==1&&s==-1)continue;
        int c=3-a-b;num++;
        C u=cis(k*.5),v=ray==2?cis(k*s*.5):C(1);
        vector<C> h(2*T),l(2*T);
        for(int x=0;x<F;x++){
           auto &t=p[x];int j=t[3];
           C f=tab[(t[a]+(ray==1?0:s*t[b])+2*L)%(2*L)];
           h[j]+=f*u*v*B[x][3*a+b];
           l[j]+=f*(u*B[x][3*a+c]+(ray==2?s*1.*v*B[x][3*b+c]:C(0)))/sqrt(double(ray));
        }
        for(int lag=0;lag<=T/2;lag++)for(int i=0;i<2*T;i++){
           int j=(i+lag)%(2*T);
           sum[2*lag]+=real(conj(h[i])*h[j]);
           sum[2*lag+1]+=real(conj(l[i])*l[j]);
        }
      }
      for(double a:sum)out.push_back(a/(num*F));
    }
    return out;
 }
};
int main(int argc,char**argv){
 int L=atoi(argv[1]);Reader b(L,16);auto f=fopen(argv[2],"rb");assert(f);
 cout<<setprecision(12);
 for(int j=-1;;j++){
    if(j>=0&&fread(b.U.data(),sizeof(U4),b.F,f)!=(size_t)b.F)break;
    int origin=b.rng()%b.N;auto obs=b.read(origin);auto ph=b.photon();
    if(j==0){
      auto save=b.U;vector<C> g(b.F);
      for(auto& z:g)z=cis(b.uni()*2*pi);
      for(int x=0;x<b.F;x++)for(int i=0;i<4;i++)b.U[x][i]*=g[x]*conj(g[b.up[x][i]]);
      auto ref=b.read(origin);auto pg=b.photon();double err=0;
      for(int i=0;i<obs.size();i++)err=max(err,abs(ref[i]-obs[i]));
      for(int i=0;i<ph.size();i++)err=max(err,abs(ph[i]-pg[i]));
      cerr<<"gauge "<<err<<'\n';assert(err<1e-7);b.U=save;
    }
    cout<<j;for(auto v:obs)cout<<' '<<v;for(auto v:ph)cout<<' '<<v;cout<<'\n';
 }
 fclose(f);
}
