// π bounds from Machin and the alternating series. All intervals rounded out.
const Q=10n**40n
function atanInv(q){
 let a=0n,b=0n
 for(let j=0n;j<40n;j++){
  let p=2n*j+1n,t=Q/(p*q**p)
  if(j%2n){a-=t+1n;b-=t}else{a+=t;b+=t+1n}
 }
 return [a,b+1n]
}
const [u,v]=atanInv(5n),[x,y]=atanInv(239n)
const L=16n*u-4n*y,H=16n*v-4n*x
for(const [a,b] of [[12n*L,12n*H],[96n*L*L/Q,96n*H*H/Q+1n],[4n*L/3n,4n*H/3n+1n]]){
 const C=[]
 for(let n=0n;n<1100n;n++){
  if(100n*n*Q>99n*b&&100n*n*Q<101n*a)C.push(Number(n))
  else if(!(100n*n*Q<99n*a||100n*n*Q>101n*b))throw Error('interval')
 }
 console.log("endpoints / 1e40",a.toString(),b.toString(),"C",C.join(' ')||"none","V=0 minimal",C.filter(c=>c%3===0).join(' ')||"none")
 if(101n*b>=1100n*100n*Q)throw Error('insufficient scan')
 const extras=[]
 for (let c of C.filter(c=>c%3===0)){
   const j=(c-63)/3
   const v=Math.max(0,Math.ceil(-j/2),-31-j), w=j+2*v,s=62+2*w-2*v
   if(s+w-4*v+1!==c||s-2*w+2*v!==62||Math.min(s,w,v)<0)throw Error("invalid extension")
   extras.push([s+w+v,s,w,v,c])
 }
 if(extras.length)console.log("minimum total s w v C",...extras.sort((a,b)=>a[0]-b[0])[0])
}
console.log("S W gauge sum(6xi) V C proxy")
for(const [S,W,g,X] of [[1,0,0,1],[1,0,0,3],[0,0,1,0],[1,0,1,1],[1,0,1,3],
 [4,45,12,0],[4,45,12,4],[5,45,12,1],[5,45,12,3],[5,45,12,5],[5,45,12,7]]){
 const V=S-2*W+2*g,C=S+W-4*g-X
 console.log(S,W,g,X,V,C,S+W+2*g)
 if(C-V!==3*W-6*g-X||C>1||V===0)throw Error("content")
}
console.log("Numerical benchmarks in GeV units")
const fmt=t=>t.toExponential(7)
const H0=67.4*6.582119569e-25/3.0856775814913673e19
console.log("LCDM check",fmt(3*2.435e18**2*H0**2*.6847))
for(let s of [1, Math.sqrt(8*Math.PI),1/3]){
 const cutoff=1.973269804e-16/(1.616255e-35*s),unit=cutoff**4/(64*Math.PI**2),x=6*(1.616255e-35*s/7.5e-25)**2
 const t=12*Math.PI*s*s
 console.log("cutoff, |unit|, |SM|/observed, hidden loss, C targets sharp/smooth",...[cutoff,unit,unit*62/2.5e-47,x*(1-Math.log(x)),t,t*Math.sqrt(2)].map(fmt))
 if(x*(1-Math.log(x))>=3.2e-18||unit<1e70)throw Error("scale")
}
