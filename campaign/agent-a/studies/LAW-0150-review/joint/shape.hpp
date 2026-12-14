void applyU(Chain& out,int i,const V& in,int factor=-1){
 int d=i<2?10:i<4?11:12, bit=1<<(d-10);
 for(auto &[k,v]:in){
    R r=R{v}*(12*factor*sg(pc(k[11])+pc(k[12])));
    int m=k[2];
    if(m&bit){
       Key q=k;q[2]^=bit;
       for(int l:P[i])bump(q,l,1);
       put(out,q,r*sg(pc(m&(bit-1))));
    }
    for(int l:P[i]){
       if(k[1]!=l+2&&k[0]!=d)continue;
       Key a=k;for(int p:P[i])if(p!=l)bump(a,p,1);
       R y=r/(d==12?1:3);
       if(k[1]==l+2){Key q=a;q[1]=d;put(out,q,y*sg(pc(m)));}
       if(k[0]==d){a[0]=l+2;put(out,a,y*(-sg(internal(k))));}
    }
 }
}
W weights[35];
set<W> masks[8][8];
W wt(const M &m){ W w={};for(int l:m)w=add(w,weights[l]);return w; }
bool useful(const M &m,int d){
 return masks[d-int(m.size())][7-cost(m)].count(wt(m));
}
bool tangent(int j){return cost(j)==1||j==9||j==10||j==21;}
void initialize(int d){
 for(int i=0;i<26;i++){weights[i]=weight(A[i][0].k);for(auto &e:A[i])assert(weight(e.k)==weights[i]);}
 for(int i=0;i<9;i++){Key k={};for(int p:P[i])k[3+p]++;weights[26+i]=weight(k);}
 for(int i=0;i<26;i++){
   if(d==7&&!tangent(i))continue;
   W w=E;for(int j=0;j<5;j++)w[j]=(w[j]+3-weights[i][j])%3;
   for(int b=0;b<8;b++)masks[0][b].insert(w);
 }
 for(int i=1;i<d;i++)for(int b=1;b<8;b++)for(int j=0;j<35;j++)if(cost(j)<=b)
   for(auto w:masks[i-1][b-cost(j)]){
    for(int l=0;l<5;l++)w[l]=(w[l]+3-weights[j][l])%3;
    masks[i][b].insert(w);
   }
}
void shape(Out &o, const M &m, const V &u,int d){
 for(int i=0;i<9;i++){
    if(cost(m)+cost(i+26)>7)continue;
    M a=m;a.push_back(i+26);sort(a.begin(),a.end());if(!useful(a,d))continue;
    Chain rhs;applyU(rhs,i,u,1);
    for(int j=0;j<26;j++){
      if(d==7&&!tangent(j))continue;
      if(add(wt(a),weights[j])!=E)continue;
      I sum=0;
      for(auto &e:A[j]){
         Key k=e.k;
         if((k[11]&(k[11]+1))||(k[12]&(k[12]+1)))continue;
         Key b=k;swap(b[0],b[1]);b[2]^=7;
         for(int l=3;l<11;l++)b[l]=-1-k[l];
         b[11]=16-last(k[11]);b[12]=16-last(k[12]);
         auto it=rhs.find(b);if(it==rhs.end())continue;
         assert(e.d==1);
         sum+=it->second.a*sg(degree(k[1])+parity(k,b))*wedge(b[2],k[2])*e.n;
      }
      o[a][j]+=sum;
    }
 }
}
