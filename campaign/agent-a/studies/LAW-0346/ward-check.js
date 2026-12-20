"use strict";
// Post-score reconstruction. Run with Node.js. No external packages.
const check = b => { if (!b) throw Error('gate failed'); };
const D = 1n<<72n;
for (const g of [0n,1n]) for (const s of [-1n,1n]) {
  // q in units 2^-72, coupling g/2. All solutions through 64 are dyadic.
  const x=[0n,0n], y=[0n,s*D/2n], u=[0n,1n,0n,-1n];
  let imax=0n;
  for(let n=1;n<=64;n++){
    let yr=y[1]*u[n%4];
    for(let m=1;m<n;m++) yr-=g*u[(n-m)%4]*x[m]/2n;
    check(y[n]===yr);
    if(n<64) {
      check(x[n]%2n===0n && y[n]%2n===0n);
      x.push(x[n]-x[n-1]-g*y[n]/2n);
      y.push(-y[n-1]-g*x[n]/2n);
      check(x[n-1]===x[n]-x[n+1]-g*y[n]/2n && y[n-1]===-y[n+1]-g*x[n]/2n);
    }
    const ex=2n*((x[n]-x[n-1])**2n+x[n]*x[n-1]);
    const ey=2n*((y[n]-y[n-1])**2n+2n*y[n]*y[n-1]);
    const ei=g*(x[n]*y[n-1]+x[n-1]*y[n]);
    check(ex+ey+ei===D*D/2n);
    if(ei>imax) imax=ei;
    if(-ei>imax) imax=-ei;
  }
  check(x[2]===-g*s*D/4n && (imax>0n)===(g===1n));
  console.log('twice_g sign x2 x64 max_interaction',Number(g),Number(s),Number(x[2])/Number(D),
    (Number(x[64])/Number(D)).toFixed(8),(Number(imax)/Number(4n*D*D)).toFixed(8));
}
const mat=f=>[0,1,2,3].map(i=>[0,1,2,3].map(j=>f(i,j)));
const mul=(a,b)=>mat((i,j)=>a[i].reduce((z,t,k)=>z+t*b[k][j],0));
const tr=a=>mat((i,j)=>a[j][i]);
const same=(a,b)=>check(mat((i,j)=>Math.abs(a[i][j]-b[i][j])).flat().every(x=>x<1e-11));
const I=mat((i,j)=>+(i===j)),J=mat((i,j)=>+(i+2===j)- +(j+2===i));
const R=mat((i,j)=>I[i][j]*(i<2?1:-1));
for(const g of [0,.5]){
  const C=[[.5,-g/2],[-g/2,0]];
  const L=mat((i,j)=>i<2?(j<2?C[i][j]:I[i][j-2]):
      (j<2?C[i-2][0]*C[0][j]+C[i-2][1]*C[1][j]-I[i-2][j]:C[i-2][j-2]));
  let U=I;
  for(let t=1;t<=64;t++){
    U=mul(L,U);
    same(mul(mul(U,J),tr(U)),J);
    same(mul(mul(R,U),mul(R,U)),I);
  }
  const a=L[0], b=mul(L,L)[0],br=a[0]*b[2]-a[2]*b[0];
  check(Math.abs(br-1+g*g/2)<1e-11);
  for(const n of [0,1]){
    const z=Math.sqrt(.75),V=[.5/z,n+.5,.5*z,n+.5];
    const v=b.reduce((w,t,j)=>w+t*t*V[j],0);
    check(Math.abs(v-((g*g-1)/2)**2*.5/z-.5*z-1.25*g*g*(n+.5))<1e-11);
    console.log('g occupation reduced_bracket noise_det var_x2',g,n,br,g**4*(n+.5)**2,v.toFixed(8));
  }
}
// Earlier interval anchors give each displacement of a weight below 4e-12.
// Conservatively use 1e-10 for either weighted anchor perturbation.
const pi=Math.PI;
let j=0;
while(pi*(Math.SQRT2-1)**j>2e-14) j++;
const t=pi*(Math.SQRT2-1)**j;
check(j===38 && Math.sin(t*1e14)>.77);
console.log('Pell j t sin',j,t.toExponential(7),Math.sin(t*1e14).toFixed(7));
for(const hard of [false,true])for(const hidden of [false,true]){
  const D=1e-10,A=hard?.77:.99,delta=hard?1e-17:1e-6;
  const deriv=hard?(9+(hidden?1e16:0)):1;
  const bound=(D+(D+1e-6+delta*deriv)/A)/2/(hidden?50:.49);
  check(bound<.01);
  console.log('hard hidden relative_bound',+hard,+hidden,bound.toExponential(6));
}
for(const T of [64,256,1024,4096])for(const L of [1,256])for(const E of [.25,.5,1]){
  const r=(2*pi/T)**2,I=(1-Math.exp(-T))*r/(2*(1+r));
  const err=pi*pi/(9*T*T)+16*I*I/(pi*pi*L*L*3*T/8);
  const f=E/(2*pi),u=f/Math.expm1(2*pi*E);
  const [lo,hi]=[u-err,u+err].map(x=>x>0?2*pi*E/Math.log1p(f/x):0);
  console.log('T L gap interval',T,L,E,lo.toFixed(7),hi.toFixed(7));
  if(T===4096)check(lo>.99 && hi<1.01);
}
