#define LAW_GRID_ONLY
#include "fields.cpp"
#undef main
// Flat laboratory evolution with the physical spacing held at its start value.
// The linearization is applied to each substep, not to a fitted continuum wave.
void pairKick(Grid& a,Grid& b,double d){
    a.wrap(a.X);a.wrap(a.Y);b.wrap(b.X);b.wrap(b.Y);
    int n=a.n,w=a.w,s=a.s;
    double H=1/(a.h*a.h);
    auto lap=[&](vector<double>& x,int i){
        return H*(x[i-s]+x[i+s]+x[i-w]+x[i+w]+x[i-1]+x[i+1]-6*x[i]);
    };
    for(int k=1;k<=n;k++)for(int j=1;j<=n;j++)for(int l=1;l<=n;l++){
        int i=k*s+j*w+l;
        double x=a.X[i],y=a.Y[i],v=b.X[i],z=b.Y[i],r=x*x+y*y;
        double u=.25*r*(1-r*r),du=.5*(1-3*r*r)*(x*v+y*z);
        a.P[i]+=d*(lap(a.X,i)+u*x);a.Q[i]+=d*(lap(a.Y,i)+u*y);
        b.P[i]+=d*(lap(b.X,i)+u*v+du*x);b.Q[i]+=d*(lap(b.Y,i)+u*z+du*y);
    }
}
void step(Grid& a,Grid& b,double dt){
    const double c=1/(2-cbrt(2.)),e=1-2*c;
    auto shift=[&](double f){a.drift(f);b.drift(f);};
    shift(.5*c*dt);pairKick(a,b,c*dt);shift(.5*(c+e)*dt);pairKick(a,b,e*dt);
    shift(.5*(c+e)*dt);pairKick(a,b,c*dt);shift(.5*c*dt);
}
int main(int argc,char** argv){
    if(argc!=10)return 2;
    int n=stoi(argv[1]),m=stoi(argv[3]),k=stoi(argv[4]),end=stoi(argv[5]);
    double L=stod(argv[2]),eps=stod(argv[8]);
    Grid a(n,L),b(n,L);
    fstream f(argv[6],ios::binary|ios::in);a.io(f,false);f.close();
    fstream out;
    bool dump=string(argv[7])!="-";
    if(dump)out.open(argv[7],ios::binary|ios::out|ios::trunc);
    bool reverse=stoi(argv[9]);
    vector<double> mode(n);
    for(int i=0;i<n;i++)mode[i]=(k?sqrt(2.):1)*cos(2*acos(-1.)*k*i/n);
    auto each=[&](auto task){
        for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)for(int l=1;l<=n;l++)
            task(i*a.s+j*a.w+l,mode[l-1]);
    };
    each([&](int i,double u){
        double x=a.X[i],y=a.Y[i],r=sqrt(x*x+y*y);
        b.P[i]=u*x/r;b.Q[i]=u*y/r;
        if(reverse){a.P[i]*=-1;a.Q[i]*=-1;}
        a.P[i]+=eps*b.P[i];a.Q[i]+=eps*b.Q[i];
    });
    double norm=1./(n*n*n);
    cout<<setprecision(14);
    for(int j=0;j<=end*m;j++){
        if(j%(m/4)==0){
            if(dump)a.io(out,true);
            double proj=0,v=0,p=0,ang=0,rms=0,raw=0,charge=0,power=0;
            each([&](int i,double u){
                double x=a.X[i],y=a.Y[i],r=sqrt(x*x+y*y);
                double vr=(a.P[i]*x+a.Q[i]*y)/r;
                double dr=(b.X[i]*x+b.Y[i]*y)/r;
                double dy=(b.Y[i]*x-b.X[i]*y)/r;
                double dv=(b.P[i]*x+b.Q[i]*y+a.P[i]*b.X[i]+a.Q[i]*b.Y[i]-vr*dr)/r;
                proj+=u*dr;v+=u*dv;p+=u*vr;ang+=dy*dy;rms+=dr*dr;
                raw+=u*(r-1);charge+=x*a.Q[i]-y*a.P[i];power+=u*u;
            });
            cout<<double(j)/m;
            for(double h:{proj,v,raw,p,ang,rms,charge,power})cout<<" "<<h*norm;
            cout<<"\n";
        }
        if(j<end*m)step(a,b,1./m);
    }
}
