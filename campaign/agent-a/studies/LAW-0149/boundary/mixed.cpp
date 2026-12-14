#include "operators.hpp"
int main(){
 init();readbasis();
 Chain V[26],H[8][26];
 int count=0;
 for(int j=0;j<26;j++){
   axpy(V[j],A[j],{12});
   for(int i=0;i<9;i++){
      Chain w;U(w,i,V[j],1);record(0,i,j,0,w);
      if(i<8)verify(w,H[i][j]);
   }
   for(int i=0;i<8;i++)for(int k=i;k<8;k++){
      Chain w;U(w,i,H[k][j]);if(i!=k)U(w,k,H[i][j]);
      record(2,i,k,j,w);
   }
 }
 for(int j=0;j<26;j++){
   for(int k=j;k<26;k++){
      Chain w,z;cup(w,V[j],V[k],1);if(j!=k)cup(w,V[k],V[j],1);
      verify(w,z);
      for(int i=0;i<8;i++){
         Chain q;U(q,i,z);sym(q,V[j],H[i][k]);if(j!=k)sym(q,V[k],H[i][j]);
         record(1,i,j,k,q);count++;
      }
   }
 }
 cerr<<count<<" mixed coefficients\n";
}
