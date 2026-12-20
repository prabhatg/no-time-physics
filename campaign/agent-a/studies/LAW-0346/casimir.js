const out=typeof text==="function"?text:console.log
const perms=[[0,1,2,1],[0,2,1,-1],[1,0,2,-1],[1,2,0,1],[2,0,1,1],[2,1,0,-1]]
function assert(x){if(!x)throw Error("failed")}
function poly(b,c){
  let a=Array(6*(b+c+5)).fill(0)
  for(let k=-b-c-1;k<=1;k++)for(let [i,j,l,s] of perms){
    let m=Math.abs(k+b+c+i),n=Math.abs(k+c-1+j),p=Math.abs(k+l-2)
    for(let x of [0,1])for(let y of [0,1])for(let z of [0,1])
      a[m+n+p+2*(x+y+z)]+=s*(1+m*(1-2*x))*(1+n*(1-2*y))*(1+p*(1-2*z))
  }
  for(let r=0;r<5;r++){
    let d=[]
    for(let j=a.length-1;j>=2;j--){
      d[j-2]=-a[j];a[j-2]-=d[j-2]
    }
    assert(!a[0]&&!a[1])
    a=d
  }
  while(a.at(-1)===0)a.pop()
  assert(a.every(Number.isSafeInteger))
  return a
}
function weights(b,c){
 let d=0,s=0
 for(let u=c;u<=b+c;u++)for(let v=0;v<=c;v++)for(let j=v-u;j<=u-v;j+=2){
   d++;if(j)s+=4*Math.abs(j)-2
 }
 return [s,d]
}
const val=(a,q)=>a.reduceRight((p,v)=>p*q+v,0)/a.reduce((s,v)=>s+v,0)
let worst=0
out("b c dim slope_numerator ratio Casimir q=.5 .9 .99 .9999")
for(let k=0;k<=6;k++)for(let b=0;b<=k;b++){
 let c=k-b,a=poly(b,c),[s,d]=weights(b,c)
 assert(d===(b+1)*(c+1)*(b+c+2)/2)
 assert(d===a.reduce((s,v)=>s+v,0))
 assert(s===a.reduce((s,v,j)=>s+v*j,0))
 assert(3*s*2*(k+2)===4*d*(2*k*(k+2)-b*c))
 assert(String(a)===String(poly(c,b)))
 let rs=[.5,.9,.99,.9999].map(q=>Math.log(val(a,q))/Math.log((2*q+q*q)/3))
 let r=3*s/(4*d),C=(b*b+c*c+b*c+3*b+3*c)/4
 if(k)worst=Math.max(worst,Math.abs(rs.at(-1)/r-1))
 out([b,c,d,s,r.toFixed(8),C,...rs.map(v=>Math.abs(v).toFixed(8))].join(" "))
}
out("worst_relative "+worst.toPrecision(7))
assert(worst<.001)
for(let [b,c] of [[1,0],[1,1],[2,0],[3,0],[2,1],[2,2]])out("poly "+b+" "+c+" "+poly(b,c))
function haar(N,q){
 let sums=[0,0,0,0,0]
 let C=Array.from({length:N},(_,i)=>Math.cos(i*2*Math.PI/N))
 let h=C.map(v=>1/(1+q*q-2*q*v)**2)
 let S=Array.from({length:N},(_,i)=>Math.sin(i*2*Math.PI/N))
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
   let k=(2*N-i-j)%N
   let x=C[i]+C[j]+C[k],y=S[i]+S[j]+S[k]
   let w=8/6*h[i]*h[j]*h[k]*(1-C[(i-j+N)%N])*(1-C[(j-k+N)%N])*(1-C[(k-i+N)%N])
   let v=[1,x/3,(x*x+y*y-1)/8,(x*x-y*y-x)/6,(x**3-3*x*y*y-2*(x*x+y*y)+1)/10]
   for(let l=0;l<5;l++)sums[l]+=v[l]*w
 }
 let err=Math.abs(sums[0]*(1-q*q)**4/N**2-1)
 for(let [idx,[b,c]] of [[0,0],[1,0],[1,1],[2,0],[3,0]].entries())
   err=Math.max(err,Math.abs(sums[idx]/sums[0]-val(poly(b,c),q)))
 out("Haar "+N+" "+q+" within 1e-9 "+(err<1e-9))
 assert(err<1e-9)
}
for(let N of [512,1024])for(let q of [.5,.9])haar(N,q)
