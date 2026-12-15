#include <vector>
#include <cmath>
#include <cassert>
extern "C" long edges(const double* X,long n,long inside,double h){
    // Prioritize nearby points, stop on the second successor.
    int d=2*int(std::ceil(1/h))+10;
    std::vector<std::vector<int>> box(d*d*d);
    auto cell=[=](const double* p){
        int key=0;
        for(int k=1;k<=3;k++){
            int s=int(std::floor(p[k]/h))+d/2;
            assert(1<=s && s<d-1);
            key=key*d+s;
        }
        return key;
    };
    for(int i=0;i<n;i++)box[cell(X+4*i)].push_back(i);
    int count=0;
    for(int i=inside;i<n;i++){
        const double* a=X+4*i;
        if(a[1]*a[1]+a[2]*a[2]+a[3]*a[3]>=(1-a[0])*(1-a[0]))continue;
        int id=cell(a),hit=-1;
        for(int dx:{0,1,-1})for(int dy:{0,1,-1})for(int dz:{0,1,-1}){
            for(auto j:box[id+dx*d*d+dy*d+dz]){
                const double* b=X+4*j;
                double t=b[0]-a[0];
                if(t<=0)continue;
                double x=b[1]-a[1],y=b[2]-a[2],z=b[3]-a[3];
                if(t*t>x*x+y*y+z*z){
                    if(hit>=0)goto reject;
                    hit=j;
                }
            }
        }
        if(hit>=0 && hit<inside)count++;
        reject:;
    }
    return count;
}
extern "C" long maxima(const double* X,long n,long inside,double h){
    // Prioritize nearby points, stop on the first successor.
    int d=2*int(std::ceil(1/h))+10;
    std::vector<std::vector<int>> box(d*d*d);
    auto cell=[=](const double* p){
        int key=0;
        for(int k=1;k<=3;k++){
            int s=int(std::floor(p[k]/h))+d/2;
            assert(1<=s && s<d-1);
            key=key*d+s;
        }
        return key;
    };
    for(int i=0;i<n;i++)box[cell(X+4*i)].push_back(i);
    int count=0;
    for(int i=0;i<n;i++){
        const double* a=X+4*i;
        int id=cell(a);
        for(int dx:{0,1,-1})for(int dy:{0,1,-1})for(int dz:{0,1,-1}){
            for(auto j:box[id+dx*d*d+dy*d+dz]){
                const double* b=X+4*j;
                double t=b[0]-a[0];
                if(t<=0)continue;
                double x=b[1]-a[1],y=b[2]-a[2],z=b[3]-a[3];
                if(t*t>x*x+y*y+z*z){
                    goto reject;
                }
            }
        }
        count++;
        reject:;
    }
    return count;
}
