"use strict";
function main(print) {
  const {sqrt,cos,exp,PI}=Math;
  function quad(n){
    const a=[];
    for(let i=0;i<n;i++){
      let u=cos(PI*(i+.75)/(n+.5)),dp;
      for(let j=0;j<12;j++){
        let p=1,q=0;
        for(let k=1;k<=n;k++) [p,q]=[((2*k-1)*u*p-(k-1)*q)/k,p];
        dp=n*(q-u*p)/(1-u*u);
        if(Math.abs(p/dp)<1e-16) break;
        u-=p/dp;
      }
      a.push([(u+1)/2,1/((1-u*u)*dp*dp)]);
    }
    return (lo,hi,f)=>{
      let s=0;
      for(let [v,w] of a)s+=w*f(lo+(hi-lo)*v);
      return s*(hi-lo);
    };
  }
  const F=z=>4/45-z/10-z*z/36;
  const integrate=quad(24);
  for(const r of [.05,.2,.6,.75,.9,.95]){
    const a=(1-r)/2,b=1-a,z=1-r*r;
    const slice=(R,inside)=>{
      const S=1-R,c=(r*r+R*R-S*S)/(2*r*R),dc=(R*R-r*r+S*S)/(2*r*R**2);
      const u=(r*r-R*R-S*S)/(2*R*S),I=R*S/2,J=R**3/3-R**2/2+R/4;
      if(inside)return 8*R**2*(4*J/15-4*I**2/(15*R));
      const A=2*R**2*(1-c)*(4*J/15-2*I**2/(5*R))
              +2*I**2/15*(2*R*(1-c)-R**2*dc);
      const B=-2*R*S/r*2*I**2/15*(3*u**2-1)/2;
      return 2*A+B;
    };
    const vol=integrate(0,a,R=>slice(R,true))+integrate(a,b,R=>slice(R,false));
    if(Math.abs(vol-z*F(z)/24)>1e-13)throw Error('cap reduction');
    print('cap '+r+' '+vol.toPrecision(10)+' OK');
  }
  function run(n){
    const Q=quad(n);
    function kinetic(L){
      const L2=L*L;
      return 2*PI*L2*L2/sqrt(6)*Q(0,Math.min(L2,24),x=>{
        const p=x/L2,y=x*(2-p),z=y/L2,Y=PI*y*y/24;
        const G=2*(1-p)**2*(-.1-z/18)-F(z);
        return G*exp(-Y)*(2-10*Y+4*Y*Y)/3;
      });
    }
    let sum=0,lo=0;
    return [1,2,4,8,16,32,64,128].map(L=>{
      sum+=Q(lo,L,kinetic);
      lo=L;
      return [kinetic(L),sum/L];
    });
  }
  const a=run(64),b=run(96);
  print('depth sharp slab sharp_pass slab_pass agreement_1e-5');
  b.forEach(([x,y],i)=>{
    const e=Math.max(Math.abs(x-a[i][0]),Math.abs(y-a[i][1]));
    if(e>1e-5)throw Error('quadrature refinement '+e);
    print([2**i,x.toFixed(5),y.toFixed(5),Math.abs(x-1)<.01,Math.abs(y-1)<.01,true].join(' '));
  });
}
main(s=>console.log(s));
