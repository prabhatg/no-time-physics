// Points sorted by increasing positive conformal lookback.
// For m<4, count all of the strict interval. Keep only those layers as blockers.
#include <cstdint>
#include <vector>
struct Event {double t,x,y,z;};
static inline bool before(const Event& a,const Event& b) {
    const double t=a.t-b.t,x=a.x-b.x,y=a.y-b.y,z=a.z-b.z;
    return t>0 && (x*x+y*y)+z*z<t*t;
}
extern "C" void layers(const double *data,int n, int* out,int prune){
    std::vector<Event> front;
    for(int i=0;i<n;i++){
        Event p{data[4*i],data[4*i+1],data[4*i+2],data[4*i+3]};
        int m=0;
        for(auto const& q: front) if(before(p,q) && ++m==4) break;
        out[i]=m;
        if(!prune || m<4) front.push_back(p);
    }
}
