// Strict timelike DP. P is time sorted in a unit centered rest diamond.
#include <cstdint>
#include <vector>
struct Point { std::int64_t t,x,y,z; };
static inline bool before(Point const& p,Point const& q){
    auto t=q.t-p.t,x=q.x-p.x,y=q.y-p.y,z=q.z-p.z;
    return t>0 && t*t>x*x+y*y+z*z;
}
extern "C" int height(int n,std::int64_t const* raw) {
    std::vector<std::vector<Point>> levels;
    for(int i=0;i<n;i++) {
        auto a=raw+4*i;
        Point q={a[0],a[1],a[2],a[3]};
        int k=(int)levels.size();
        for(;k>0;--k){
            bool ok=false;
            for(auto const& p:levels[k-1])if(before(p,q)){ok=true;break;}
            if(ok)break;
        }
        if(k==(int)levels.size())levels.emplace_back();
        levels[k].push_back(q);
    }
    return (int)levels.size();
}
