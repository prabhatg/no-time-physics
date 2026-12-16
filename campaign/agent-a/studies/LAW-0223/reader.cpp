// Points sorted by increasing long null coordinate. Charge no distance to the reader.
extern "C" void relation(int n,const double *p,int *out,int *future) {
  for (int i=0;i<n;i++) {
    const double *a=p+4*i;
    for(int j=0;j<i;j++){
      const double *b=p+4*j;
      double x=a[2]-b[2],y=a[3]-b[3];
      bool cmp=(a[0]-b[0])*(a[1]-b[1])>x*x+y*y;
      out[i]+=cmp;
      future[j]+=cmp;
    }
  }
}
