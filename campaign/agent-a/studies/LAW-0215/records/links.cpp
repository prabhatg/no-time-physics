#include <algorithm>
#include <vector>
struct Event{ double t,x,y,z; };
extern "C" int links(int n,Event* e){
  if (!n) return 0;
  std::sort(e,e+n,[](Event a, Event b){return a.t<b.t;});
  std::vector<Event> near;
  for(int i=0;i<n;++i){
    Event a=e[i];
    bool ok=true;
    for(auto b:near){
      double t=a.t-b.t,x=a.x-b.x,y=a.y-b.y,z=a.z-b.z;
      if(t*t>x*x+y*y+z*z){ok=false;break;}
    }
    if(ok) near.push_back(a);
  }
  return int(near.size());
}
