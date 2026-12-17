// Exact finite-volume cross-check against the production reader on flat fields.
// read.cpp itself renames main when pulling in base/measure.cpp.
// replay.sh makes a local copy renaming only the final program entry point.
#include "reader_for_test.cpp"
int main(){
    int L=4,T=16;
    Reader b(L,T);
    cout<<setprecision(16);
    int s=0;
    for(auto a:vector<array<double,4>>{{.4,-.35,.8,1.25},{1.75,-1.25,1.45,-2.2},{3.03,1.51,-.77,.45}}){
        for(int i=0;i<b.F;i++)for(int j=0;j<4;j++)
            b.U[i][j]=cis(.5*a[j]/(j==3?T:L));
        auto y=b.read(b.N-4);
        cout<<s++;
        for(auto x:y)cout<<" "<<x;
        cout<<"\n";
    }
}
