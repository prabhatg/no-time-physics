function trace(write){
const {PI:p,exp,sqrt,hypot,cos,abs,max}=Math,alpha=p/24
function gauss(n){
 return Array.from({length:n},(_,i)=>{
 let x=cos(p*(i+.75)/(n+.5)),q;
 for(let k=0;k<8;k++){
 let a=0,b=1;
 for(let j=1;j<=n;j++){let c=((2*j-1)*x*b-(j-1)*a)/j;a=b;b=c}
 q=n*(x*b-a)/(x*x-1);x-=b/q
 }
 return [(1+x)/2,1/((1-x*x)*q*q)]
 })
}
function volume(t,h,d){
 let a=t-h-d
 return p/(12*d)*a*a*(h*(3*d*d+2*d*a-h*h)+a*(d*d-h*h)+d*a*a/2)
}
let seed=34677
function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
let err=0
for(let i=0;i<100;i++){
 let l=3.1+rand()*1.9,t=l+.01+2.99*rand(),h=rand()*(t*t-l*l)/(2*t),d=hypot(h,l),b=0
 for(let [lo,hi] of [[0,h/2],[h/2,(t-d)/2]])for(let [x,w] of gauss(6)){
 let y=lo+(hi-lo)*x,r=t/2-abs(y+h/2),s=t/2-abs(y-h/2)
 b+=2*(hi-lo)*w*p/(12*d)*(r+s-d)**2*(d*d+2*d*(r+s)-3*(r-s)**2)
 }
 err=max(err,abs(volume(t,h,d)-b))
}
write(['lens',err,err<1e-10])
function run(n,l){
 let g=gauss(n),v=[3,4,5,8,16,32,64],r=v.map(()=>0),z=0
 for(let [x,w] of g){
 let s=alpha*l**4+6*x/(1-x),t=(s/alpha)**.25,U=(t*t-l*l)/(2*l)
 for(let [a,b] of g){
 let u=U*a,h=l*u/t,d=hypot(l,h),M=hypot(t,u)
 let j=w*6/(1-x)**2*U*b*p/(alpha*t*t)*(-exp(-s))*(35-49*s+16*s*s-4*s**3/3)*volume(t,h,d)
 z+=j;v.forEach((T,i)=>r[i]+=j*max(T-M,0))
 }}
 return [z,r]
}
for(let l of [3.2,3.5,4]){
 let [a]=run(48,l),[b,r]=run(96,l),m=(r[6]-r[5])/32
 write([l,a,b,abs(a/b-1),m,abs(m/b-1),r])
}
}
trace(x=>console.log(JSON.stringify(x)))
