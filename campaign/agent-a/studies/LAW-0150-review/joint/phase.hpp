using W=array<int,5>;
W E={0,0,0,0,2};
W weight(Key k){
 W a={};
 for(int i=0;i<4;i++){
   int x=k[3+i]+(k[0]==i+2)-(k[1]==i+2);
   int y=k[7+i]+(k[0]==i+6)-(k[1]==i+6);
   a[i]=(x-y+300)%3;
   if(!i)a[4]=(x+300)%3;
 }
 return a;
}
W add(W u,W v){
 for(int i=0;i<5;i++)u[i]=(u[i]+v[i])%3;
 return u;
}
