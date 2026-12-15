// For h=1. Integer enclosure in common units of 10^8 witness ticks.
void show(Z x) {
 if(x>=10)show(x/10);
 cout<<int(x%10);
}
struct Record {
 Z down[4]={0,100000000,100000000,100000000}, up[4]={};
 Z norm[4]={}, overlap[4]={}, contact=0;
 void row(int n, int a, int b,int q,int r,int s,Z amp,Z next,Z lower,Z upper) {
  Z den=Z(16)*L*(S/1000000)*amp;
  if(n) down[n]=min(down[n],h*lower/den);
  up[n]=max(up[n],(h*upper+den-1)/den);
  Z y=amp/100000000, z=next/100000000;
  int mult=(a!=b?2:1);
  if(n==2)mult*=q!=r?2:1;
  if(n==3)mult*=q==s?1:(q==r||r==s?3:6);
  norm[n]+=mult*(y+1)*(y+1);
  overlap[n]+=mult*y*z;
  if(!n)contact+=y;
 }
 void finish(){
  for(int n=0;n<4;n++)for(auto z:{down[n],up[n],norm[n],overlap[n]}){cout<<" ";show(z);}
  cout<<" ";show(contact);
 }
};
