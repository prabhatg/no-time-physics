// Evaluate K=(I+gL)^(-1)L in causal sequence or reverse for its transpose.
extern "C" void sweep(int n,const int *a,const int *b,const double *x,double *y,double g,int reverse) {
    for(int j=0;j<n;++j) {
        int i=reverse?n-1-j:j;
        double s=0;
        for(int k=a[i];k<a[i+1];++k) s+=x[b[k]]-g*y[b[k]];
        y[i]=s;
    }
}
