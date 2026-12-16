#include "layers.cpp"
// Sorted from late tip to early tip. W(i) = sum over directed paths to late tip,
// weight is c per edge. Include the two tips and return W(early).
extern "C" void paths(const double *data,int n, double c, double *out){
    std::vector<Event> x;
    std::vector<double> w(n);
    w[0]=1;
    std::vector<int> near;
    for(int i=0;i<n;i++) x.push_back({data[4*i],data[4*i+1],data[4*i+2],data[4*i+3]});
    for(int i=1;i<n;i++){
        near.clear();
        for(int j=i-1;j>=0;j--){
            if(!before(x[i],x[j])) continue;
            bool link=true;
            for(int k:near) if(before(x[k],x[j])){link=false;break;}
            if(!link) continue;
            near.push_back(j);
            w[i]+=c*w[j];
        }
    }
    *out=w.back();
}
