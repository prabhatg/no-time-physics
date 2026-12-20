"use strict";
const C=4*Math.PI/3, E=Math.exp;
function A(e,v) {
  return C*((1-E(-(1+e)*v))/(1+e))**2 * (1-E(-(1-2*e)*v))/(1-2*e);
}
let count=0,refined=0;
console.log('mu N epsilon max_y first_bound refined_bound');
for(let mu of [.1,.3])for(let N of [30,33,35,40,60])for(let e of [.12,-.12,.17,-.17]){
  let Q=36/mu**4,U=C/((1+2*e)*Math.sqrt(1-4*e)),l=10*(U+C)/Q;
  let B=Math.min(N-5,1/l),p=B-l*B**2/2-1/3,m=l*Math.max(0,N-1/l)**2/2;
  let base=(A(e,5)-A(0,5))*p-(U-C)*m,loss=17.5*C**3*N**3/Q**2;
  let gain=15*((N-11)**2*A(e,5)**2*(1-E(-3))/2)**2/(N*U*Q**2);
  let gain2=16*(C**2*(N*N/2-4*N))**2/(N*U*Q**2);
  let first=base-loss/2+gain, second=base-loss/3+gain2;
  if(N*U/Q>=.1||p<=0)throw Error("bound assumptions");
  console.log([mu,N,e,(N*U/Q).toFixed(6),first.toFixed(6),second.toFixed(6)].join(' '));
  count+=first>0;refined+=second>0;
}
console.log('positive lower bounds '+count+' '+refined);
if(count!==37||refined!==40)throw Error('sign');
