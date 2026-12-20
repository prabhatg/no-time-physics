// Two-diamond replay. A color vector is stored as three [real,imag] pairs.
const out=typeof text==="function"?text:console.log
function assert(x){if(!x)throw Error("loop gate")}
const add=([x,y],[u,v])=>[x+u,y+v],mul=([x,y],[u,v])=>[x*u-y*v,x*v+y*u]
const z=t=>[Math.cos(t),Math.sin(t)],conj=([x,y])=>[x,-y]
const vadd=(v,w)=>v.map((a,i)=>add(a,w[i]))
const scale=(v,r)=>v.map(a=>mul(a,[r,0]))
const dot=(v,w)=>v.map((a,j)=>mul(conj(a),w[j])).reduce(add)
const norm2=v=>dot(v,v)[0]
const identity=v=>v
const mix=([a,b])=>[scale(vadd(a,b),Math.SQRT1_2),scale(vadd(a,scale(b,-1)),Math.SQRT1_2)]
const phase=t=>v=>v.map(a=>mul(a,z(t)))
const rotate=(i,j,t)=>v=>{
  let w=v.slice(),s=Math.sin(t),c=Math.cos(t)
  w[i]=add(mul([c,0],v[i]),mul([s,0],v[j]))
  w[j]=add(mul([-s,0],v[i]),mul([c,0],v[j]))
  return w
}
const diag=(d,t)=>v=>v.map((a,i)=>mul(a,z(t*d[i])))
// Generator off-diagonals (g,conj(g)), with g either 1 or i.
const off=(i,j,g,t)=>v=>{
  let w=v.slice(),s=[0,Math.sin(t)],c=[Math.cos(t),0]
  w[i]=add(mul(c,v[i]),mul(mul(s,g),v[j]))
  w[j]=add(mul(c,v[j]),mul(mul(s,conj(g)),v[i]))
  return w
}
const T=[[1,1,1],[1,-1,0],[1,1,-2]].map(d=>({op:t=>diag(d,t),mean:v=>v.reduce((s,a,i)=>s+d[i]*mul(a,conj(a))[0],0)}))
for(let [i,j] of [[0,1],[1,2],[0,2]])for(let g of [[1,0],[0,1]])T.push({op:t=>off(i,j,g,t),mean:v=>2*mul(conj(v[i]),mul(g,v[j]))[0]})
const edges=[[0,1],[0,2],[1,3],[2,3],[3,4],[3,5],[4,6],[5,6]]
let init=scale([[1,0],[0,1],[1,0]],1/Math.sqrt(3))
function links(A,B){let U=Array(8).fill(identity);U[2]=A;U[6]=B;return U}
function act(U,v=init){
  let tail=[],head=[],pair=mix([v,scale(v,0)])
  for(let i of [0,2,4,6]){
    tail.push(...pair)
    pair=pair.map((a,j)=>U[i+j](a))
    head.push(...pair)
    if(i%4===2)pair=mix(pair)
  }
  return {tail,head,pair,p:norm2(pair[0])}
}
function overlap(U,i,T,t){
  function side(e){let V=U.slice();V[i]=v=>U[i](T.op(e*t/2)(v));return act(V).pair.flat()}
  return dot(side(-1),side(1))
}
const eps=1e-5
function J(U,i,G=T[0]){return (overlap(U,i,G,eps)[1]-overlap(U,i,G,-eps)[1])/(2*eps)}
let U=links(rotate(0,1,.4),rotate(1,2,.7)),B=act(U)
let errors=[0,0,0,0]
for(let i=0;i<8;i++)for(let G of T)errors[0]=Math.max(errors[0],Math.abs(J(U,i,G)-G.mean(B.tail[i])))
for(let k=1;k<6;k++)for(let G of T){
  let r=0
  edges.forEach(([a,b],i)=>{if(a===k)r+=G.mean(B.tail[i]);if(b===k)r-=G.mean(B.head[i])})
  errors[1]=Math.max(errors[1],Math.abs(r))
}
function R(k,inv=false){
  let stages=[diag([1,-1,0],.23*k+.1),rotate(0,1,.3*k+.1),rotate(1,2,.2*k)]
  if(inv)stages=[rotate(1,2,-.2*k),rotate(0,1,-.3*k-.1),diag([1,-1,0],-.23*k-.1)]
  return v=>stages.reduce((x,f)=>f(x),v)
}
let Up=edges.map(([a,b],i)=>v=>R(b)(U[i](R(a,true)(v))))
let C=act(Up,R(0)(init))
errors[2]=Math.max(Math.abs(C.p-B.p),...edges.map(([a,b],i)=>Math.sqrt(norm2(vadd(R(a)(B.tail[i]),scale(C.tail[i],-1))))))
errors[3]=Math.abs(norm2(B.pair.flat())-1)
assert(errors.every(x=>x<1e-8))
out('72 derivative, 45 internal conservation, frame rotation and equal trace checks within 1e-8')
out('ordered charges '+B.tail.map(v=>norm2(v).toFixed(9)).join(' '))
let phi=Math.PI/3,A=(p,t)=>links(phase(p),phase(t))
const grad=(f,x,h=eps)=>(f(x+h)-f(x-h))/(2*h)
const F=t=>grad(p=>act(A(p,t)).p,phi)
let h=.001
for(let sign of [-1,0,1]){
  let t=sign*Math.PI/2,M=A(phi,t)
  assert(Math.abs(F(t)-sign/4)<1e-8&&Math.abs(J(M,4)-.75)<1e-8)
  out('phase '+sign+' pi/2 middle '+J(M,4).toFixed(6)+' final '+act(M).p.toFixed(6)+' gradient '+(sign?F(t).toFixed(6):'0'))
}
let lo=grad(p=>J(A(p,0),4),phi,h),hi=grad(t=>J(A(phi,t),2),0,h)
let mid=grad(t=>J(A(phi,t),4),0,h),sym=grad(F,0,h)
let sinc=Math.sin(h)/h
assert(Math.max(Math.abs(lo+Math.sqrt(3)*sinc/4),Math.abs(hi),Math.abs(mid),Math.abs(sym-sinc/4))<1e-8)
out('cross derivatives within 1e-8 of centered sine expressions')
for(let same of [false,true]){
  let data=[]
  for(let n=0;n<3;n++)for(let m=0;m<3;m++){
    if(same&&n!==m)continue
    let x=2*Math.PI*n/3,y=2*Math.PI*m/3
    data.push([norm2(act(A(x,y)).tail[4]),norm2(act(A(y,x)).tail[4]),act(A(x,y)).p])
    for(let T1 of T)for(let t of [x,y])assert(Math.abs(T1.mean(phase(t)(init))-T1.mean(init))<1e-12)
  }
  let means=[0,1,2].map(j=>data.reduce((s,v)=>s+v[j],0)/data.length)
  assert(means.every((x,i)=>Math.abs(x-(i===2&&same?.75:.5))<1e-12))
  out('shared '+same+' single, single, both '+means.map(x=>x.toFixed(6)).join(' '))
}
