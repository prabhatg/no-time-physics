#include <vector>
extern "C" int extrema(const double* P,int n){
 std::vector<int> a(n,1);
 for(int dir:{1,-1}){
    std::vector<int> mins;
    for(int h=0;h<n;h++){
        int i=dir==1?h:n-1-h;
        const double* x=P+4*i;
        bool ok=true;
        for(int j:mins){
            const double* y=P+4*j;
            double t=x[0]-y[0],u=x[1]-y[1],v=x[2]-y[2],w=x[3]-y[3];
            if(t*t>u*u+v*v+w*w){ok=false;break;}
        }
        if(ok)mins.push_back(i);else a[i]=0;
    }
 }
 int s=0;for(int v:a)s+=v;return s;
}
