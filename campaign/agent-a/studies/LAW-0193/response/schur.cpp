// Lower enclosure of successive exact Schur complements on 10^-12 grid.
#include <cstdint>
#include <cassert>
#include <vector>
#include <cstdio>
using I=int64_t;
using W=__int128;
int main(){
    int n;
    assert(fread(&n,sizeof(n),1,stdin)==1 && n>=1 && n<2000);
    std::vector<I> a(n*n);
    assert(fread(a.data(),sizeof(I),n*n,stdin)==size_t(n*n));
    assert(getchar()==EOF);
    for(int k=0;k<n;k++){
        auto row=a.data()+k*n;
        assert(row[k]>0);
        for(int i=k+1;i<n;i++){
            for(int j=i;j<n;j++){
                W x=-W(row[i])*row[j];
                W v=W(a[i*n+j])+x/row[k]-(x%row[k]<0)-(i==j?n-k-1:0);
                assert(-(W(1)<<62)<v && v<(W(1)<<62));
                a[i*n+j]=I(v);
            }
        }
    }
    puts("positive");
}
