"use strict";
// Independent numerical replay. Run with node replay.js in the study directory.
function calculate(){
const files={}, {PI:pi, sin,cos,sqrt,hypot,abs,max,atan2,log}=Math;
const seq=n=>Array.from({length:n},(_,i)=>i), avg=a=>a.reduce((x,y)=>x+y,0)/a.length;
function csv(name,rows){
  files[name+'.csv']=[Object.keys(rows[0]),...rows.map(Object.values)].map(row=>row.join(',')+'\n').join('');
}
function near(x,y,t=1e-9){if(!(abs(x-y)<t))throw Error([x,y,t]);}
const v2=.45**2, omega=(P,h)=>6.1-.2*cos(P)+h;
const geom=(P,j,t=1)=>[hypot(t+j*cos(P),j*sin(P)),atan2(j*sin(P),t+j*cos(P))];
function W(P,k,s,t0=1,j0=.5){
  return (.4-s*.3*(t0*sin(k)+j0*sin(k-P)))**2+(s*.3*(t0*cos(k)+j0*cos(k-P)))**2;
}
function transmission(P,j,h,x,s,t=1,follow=false){
  const [R,f]=geom(P,j,t),theta=Math.acos(-x/(2*R)),D=2*R*sin(theta);
  const w=k=>follow?W(P,k,s,t,j):W(P,k,s);
  let plus=w(f+theta),minus=w(f-theta),A=(plus+minus)/2;
  // Principal value after removing the symmetric on-shell value.
  const pv=avg(seq(101).map(i=>{
    let q=pi*(i+.39)/101;
    return ((w(f+q)+w(f-q))/2-A)/(x+2*R*cos(q));
  }));
  const a=6+x-omega(P,h)-pv,b=(v2+A)/D,m=v2/(D*(a*a+b*b));
  const re=1-m*b,im=-m*a,reflect=m*v2/D,right=m*plus/D,left=m*minus/D;
  near(re*re+im*im+reflect+right+left,1);
  return {re,im,reflect,right,left,B:(right-left)/(right+left)};
}
function read(P,j){
  const {re,im}=transmission(P,j,0,0,1),[R]=geom(P,j);
  const a=-im*2*R/v2,b=(re-1)*2*R/v2;
  return [-2*R*b/(a*a+b*b)-v2,6-omega(P,0)-a/(a*a+b*b)];
}
const [A0,nullshift]=read(0,.5),[A1,pv]=read(pi/2,.25);
const b2=A0-A1,a2=A0-2.25*b2,X=pv*1.0625/.25;
near(a2,.16);near(b2,.09);near(X,.12);near(nullshift,0);near(X*X,a2*b2);
const params=(P,j,s)=>{
  const [R,f]=geom(P,j);
  const A=a2+b2*(1.25+cos(P)),c=-2*s*X*(j-.5)*sin(P)/R,d=-2*s*X*(cos(f)+.5*cos(f-P));
  return {R,f,A,c,d};
};
let elastic=[],rivals=[];
for(let P of [0,pi/2,-pi/2,pi/3,pi/6])for(let j of [.25,.5,.75])for(let h of [0,.35])for(let x of [0,.37,-.53]){
  const eq=(z,u)=>hypot(z.re-u.re,z.im-u.im);
  let z=transmission(P,j,h,x,1),r=transmission(P,j,h,x,-1);
  let scale=1-cos(P)**2*(1+cos(3*P));
  for(let s of [1,-1]){
    let first=s===1?z:r,other=transmission(P,j,h,x,s*scale);
    let diff=eq(first,other);
    if(P!==pi/6)near(diff,0);
    if(!P)near(first.B,-other.B);
    if(P===pi/6&&j===.5&&!h&&!x&&diff<=.001)throw Error("off-grid");
    rivals.push({P,j,h,x,s,scale,original:first.B,alternative:other.B,diff});
  }
  if(P===pi/6)continue;
  const {R,A,c,d}=params(P,j,1),u=-x/(2*R),l=sqrt(1-u*u),D=2*R*l;
  let a=6+x-omega(P,h)-c/(2*R),b=(v2+A+c*u)/D,m=v2/(D*(a*a+b*b));
  let err=max(abs(z.B-d*l/(A+c*u)),abs(z.re-1+m*b),abs(z.im+m*a));
  near(err,0);
  if(j===.5)near(eq(z,r),0);
  let cal=+(!h&&!x&&((!P&&j===.5)||(P===pi/2&&j===.25)));
  elastic.push({P,j,h,x,cal,...z,rivalSplit:eq(z,r),err});
}
near(elastic.filter(r=>!r.cal).length,70);
near(transmission(0,.5,0,0,1).B,-144/145);
csv('elastic',elastic);csv('rivals',rivals);
let controls=[];
for(let [t,j,follow] of [[1,.25,false],[.8,.4,false],[1,.25,true]]){
  let [a,b]=[1,-1].map(s=>transmission(pi/2,j,0,0,s,t,follow));
  let diff=hypot(a.re-b.re,a.im-b.im);
  if(follow||t!==1)near(diff,0);else near(diff,.08716740607499);
  controls.push({t,j,follow,diff});
}
csv('controls',controls);

// Project the full excited spectral measure including both poles.
function release(P,j,h,s,N){
  const {R,f,A,c,d}=params(P,j,s),B=v2+A,O=omega(P,h);
  let lo=0,hi=0,Zlo=0,Zhi=0,V=0,right=0,left=0,drift=0,Ev=0,Eh=0,Ed=0,Ebound=0;
  let M=[0,0,0,0],times=[.5,2,7],amp=times.map(()=>[0,0]);
  function add(p,E){
    for(let i=0;i<4;i++)M[i]+=p*(E-O)**i;
    times.forEach((t,l)=>{amp[l][0]+=p*cos((E-O)*t);amp[l][1]-=p*sin((E-O)*t)});
  }
  for(let sign of [-1,1]){
    let a=2*R,b=10;
    for(let n=0;n<65;n++){
      let y=(a+b)/2,x=sign*y,I=sign/sqrt(x*x-4*R*R);
      if(sign*(6+x-O-(B-x*c/(2*R))*I-c/(2*R))>0)b=y;else a=y;
    }
    let x=sign*(a+b)/2,I=sign/sqrt(x*x-4*R*R);
    let Z=1/(1+c*I/(2*R)+(B-x*c/(2*R))*x*I**3);
    if(sign<0){lo=6+x;Zlo=Z}else{hi=6+x;Zhi=Z}
    add(Z,6+x);Ebound+=Z*(6+x);
  }
  for(let i=0;i<N;i++){
    let q=pi*(i+.5)/N,x=-2*R*cos(q),E=6+x,D=2*R*sin(q);
    let norm=1/(2*N*((E-O-c/(2*R))**2+((B+c*cos(q))/D)**2));
    for(let sign of [1,-1]){
      let k=f+sign*q,p=norm*W(P,k,s),vis=v2*norm;
      V+=vis;if(sign>0)right+=p;else left+=p;
      drift+=p*2*j*sin(P-k);Eh+=p*(3-2*cos(k));Ev+=vis*(3-2*cos(k));
      Ed+=(vis+p)*(3-2*j*cos(P-k));add(vis+p,E);
    }
  }
  let err=max(abs(M[0]-1),abs(M[1]),abs(M[2]-B),abs(M[3]-(6-O)*B+R*c),abs(Ev+Eh+Ed+Ebound-O));
  near(err,0,1e-8);
  return {row:{P,j,h,s,lo,hi,Zlo,Zhi,V,right,left,drift,Ev,Eh,Ed,Ebound,M2:M[2],M3:M[3],err},amp};
}
let esc=[],clock=[],mix=[],checks=[];
for(let [P,j] of [[0,.5],[pi/2,.25]])for(let h of [0,.35]){
  let pair=[];
  for(let s of [1,-1]){
    let z=release(P,j,h,s,8192),m=release(P,j,h,s,2048);
    let row=z.row;pair.push(z);esc.push(row);
    const refinement=max(...Object.keys(row).map(k=>abs(row[k]-m.row[k])));
    near(refinement,0,1e-8);
    z.amp.forEach(([re,im],i)=>clock.push({P,j,h,s,t:[.5,2,7][i],re,im,phase:atan2(im,re),occupation:re*re+im*im}));
    const {R,A,c}=params(P,j,s);
    for(let N of [128,512]){
      let re=0,im=0,m3=0;
      for(let i=0;i<N;i++){
        let k=2*pi*i/N,y=-2*cos(k)-2*j*cos(P-k),g=(v2+W(P,k,s))/N;
        let den=(.27-y)**2+.25;
        re+=g*(.27-y)/den;im-=g*.5/den;m3+=g*(6+y-omega(P,h));
      }
      // Compare with analytic I in the upper half plane.
      let u=.27**2-.25-4*R*R,r=hypot(u,.27);
      let ir=sqrt((r+u)/2)/r,ii=-sqrt((r-u)/2)/r;
      let a=v2+A-.27*c/(2*R),b=-.5*c/(2*R);
      let er=a*ir-b*ii+c/(2*R),ei=b*ir+a*ii;
      let offset=6+.27-omega(P,h);
      let resolvent=hypot(er-re,ei-im)/(hypot(offset-er,.5-ei)*hypot(offset-re,.5-im));
      near(resolvent,0);near(m3,row.M3);
      checks.push({P,j,h,s,N,refinement,resolvent,m3});
    }
  }
  let [a,b]=pair;
  near(a.row.M3-b.row.M3,P?-.12:0);
  for(let p of [.5,.75]){
    let mean=k=>p*a.row[k]+(1-p)*b.row[k];
    let drift=mean('drift'),V=mean('V'),H=mean('left')+mean('right'),Z=mean('Zlo')+mean('Zhi');
    if(!P&&p===.5)near(drift,0);
    let lost=.9*(.2*V+.3*H),noClick=.1+lost+.9*Z;
    near(noClick+.72*V+.63*H,1);
    for(let i of [0,1,2]){
      let [re,im]=a.amp[i].map((v,k)=>p*v+(1-p)*b.amp[i][k]);
      mix.push({P,j,h,p,t:[.5,2,7][i],re,im,phase:atan2(im,re),contrast:hypot(re,im),drift,
        failed:.1,lost,bound:.9*Z,visible:.72*V,right:.63*mean('right'),left:.63*mean('left'),
        registeredEnergy:.72*mean('Ev')+.63*mean('Eh'),noClick});
    }
  }
}
csv('escape',esc);csv('clock',clock);csv('support',mix);csv('checks',checks);

// Pulse overlap and phase cycling.
function bessel(n){
  let a=1;
  for(let i=1;i<=n;i++)a/=(2*i);
  let sum=a;
  for(let j=1;j<18;j++){a/=-4*j*(j+n);sum+=a;}
  return sum;
}
function overlap(phi,s,N,weight=k=>v2+W(0,k,s)){
  let re=0,im=0,M=0;
  for(let i=0;i<N;i++){
    let k=2*pi*i/N,w=weight(k),x=cos(k-phi);
    re+=w*cos(x);im+=w*sin(x);M+=w;
  }
  return [re/M,im/M,M/N];
}
let rotation=[];
for(let n=1;n<=8;n++){
  let w=k=>v2+(.4-.3*sin(k)+.15*cos(n*k))**2+(.3*cos(k)+.15*sin(n*k))**2;
  let data=seq(2*n+1).map(i=>{
    let phi=2*pi*i/(2*n+1),[r,u,M]=overlap(phi,1,512,w);
    let re=((1+r)**2+u*u-(1-r)**2-u*u)/4;
    let im=((1+u)**2+r*r-(1-u)**2-r*r)/4;
    return {phi,re,im,M};
  });
  let coef=seq(n+1).map(l=>{
    let f=z=>l*(z.phi+pi/2);
    let a=avg(data.map(z=>z.re*cos(f(z))+z.im*sin(f(z))))/bessel(l);
    let b=avg(data.map(z=>z.im*cos(f(z))-z.re*sin(f(z))))/bessel(l);
    return [a,b];
  });
  let error=max(...seq(513).map(i=>{
    let k=i*2*pi/512;
    let value=coef.reduce((sum,[x,y],l)=>sum+(l?2:1)*(x*cos(l*k)-y*sin(l*k)),0);
    return abs(value*data[0].M-w(k));
  }));
  near(error,0,1e-7);
  rotation.push({n,settings:data.length,amplification:1/bessel(n),error});
}
csv('rotation',rotation);
function decide(p,q,adaptive){
  let active=[1],correct=0,wrong=0,contacts=0;
  for(let n=1;n<=128;n++){
    contacts+=active.reduce((x,y)=>x+y,0);
    active=seq(n+1).map(k=>(active[k]||0)*(1-p)+(active[k-1]||0)*p);
    if(n===128||adaptive)for(let k=0;k<=n;k++){
      let L=k*log(p/q)+(n-k)*log((1-p)/(1-q));
      if(L>=log(19))correct+=active[k];
      if(L<=-log(19))wrong+=active[k];
      if(abs(L)>=log(19))active[k]=0;
    }
  }
  let abstain=active.reduce((x,y)=>x+y,0);
  near(correct+wrong+abstain,1);
  return {correct,wrong,abstain,contacts};
}
let pilot=[];
for(let phi of [0,pi/2]){
  let p=[1,-1].map(s=>{
    let y=0;
    for(let N of [128,512]){
      const [r,u,M]=overlap(phi,s,N);
      near(r,bessel(0));near(u,-s*.36*sin(phi)*bessel(1)/.565);near(M,.565);
      y=((1+u)**2+r*r)/4;
    }
    return y;
  });
  if(!phi)near(p[0],p[1]);else if(p[1]-p[0]<=.2)throw Error("no split");
  for(let mode of ['polarized','unpolarized','dephased']){
    let pair=mode==='polarized'?p:[avg(p),avg(p)];
    for(let i of [0,1])for(let policy of ['fixed','sequential','timed']){
      let click=.72*pair[i],rival=.72*pair[1-i];
      let outcome=decide(click,rival,policy!=='fixed');
      if(!phi||mode!=='polarized')near(outcome.abstain,1);
      pilot.push({phi,mode,policy,s:1-2*i,click,rival,...outcome});
    }
  }
}
csv('pilot',pilot);
let gravity=[],means=[];
for(let mu of [0,.6,-.6]){
  for(let s of [1,-1]){
    let {B}=transmission(0,.5,0,0,s),earlyMean=0,lateMean=0;
    let F=(E,p)=>(1-mu*mu)*p*p/(E-mu*p);
    for(let sign of [1,-1]){
      let weight=(1+sign*B)/2,q=5/3,p=q*sign,m=sqrt(9+6*q),e=hypot(4,q);
      let early=F(e,-p)+F(q,p),late=F(e,-p)+F(3+q,p);
      earlyMean+=weight*early;lateMean+=weight*late;
      for(let u of [-.6,0,.6]){
        let a=(E,k)=>(E-u*k)/sqrt(1-u*u),b=(E,k)=>(k-u*E)/sqrt(1-u*u);
        for(let boost of [a,b]){
          near(boost(6,0),boost(e,-p)+boost(q,p),1e-10);
          near(boost(3,0)+boost(q,p),boost(hypot(m,p),p),1e-10);
        }
      }
      gravity.push({mu,s,sign,weight,q,daughter:-p,detector:p,internal:m-3,bulk:3+q-m,
        delay:2*(1-sign*mu),early,late,absorption:late-early,arm1:late/2,arm2:-late/2});
    }
    means.push({mu,s,earlyMean,lateMean});
  }
  let [a,b]=means.slice(-2);
  if(!mu){near(a.earlyMean,b.earlyMean,1e-10);near(a.lateMean,b.lateMean,1e-10);}
  else if((a.earlyMean-b.earlyMean)*mu>=0||(a.lateMean-b.lateMean)*mu<=0)throw Error("contrast");
}
csv('gravity',gravity);csv('means',means);
let harmonic=[];
for(let n=1;n<=5;n++)for(let angle of [Math.atan(.25),pi/4,1e-5]){
  let data=phi=>2*avg(seq(512).map(i=>{
    let k=2*pi*i/512;
    let w=1+.1*cos(n*k)-.5*sin(n*k);
    return w*cos(n*Math.acos(cos(k-phi)));
  }));
  let det=sin(n*angle),x=data(0),y='singular';
  near(x,.1);
  if(abs(det)>1e-10){y=(data(angle)-x*cos(n*angle))/det;near(y,-.5);}
  else near(data(angle),x*cos(n*angle));
  harmonic.push({n,angle,det,x,y});
}
csv('harmonic',harmonic);
// A vector figure generated directly from the two analytic probabilities.
let svg='<svg xmlns="http://www.w3.org/2000/svg" width="850" height="370" viewBox="0 0 850 370"><rect width="850" height="370" fill="white"/>';
let label=(x,y,t,col='#162e42',size=16)=>svg+='<text font-family="sans-serif" font-size="'+size+'" x="'+x+'" y="'+y+'" fill="'+col+'">'+t+'</text>';
label(40,35,'Click probability per attempted launch','#162e42',23);
for(let p of [.2,.25,.3,.35,.4]){
  let y=300-(p-.18)*1000;
  svg+='<path stroke="#dbe2e7" d="M90 '+y+'H685"/>';label(40,y+5,Math.round(p*100)+'%');
}
for(let s of [1,-1]){
  let color=s===1?'#007572':'#b54222';
  let curve=seq(161).map(i=>{
    let phi=pi*(i/160-.5);
    let p=.72*((1-s*.36*bessel(1)*sin(phi)/.565)**2+bessel(0)**2)/4;
    return (90+595*i/160).toFixed(2)+','+(300-(p-.18)*1000).toFixed(2);
  });
  svg+='<polyline fill="none" stroke="'+color+'" stroke-width="4" points="'+curve.join(' ')+'"/>';
  label(697,s===1?288:87,s===1?'+  19.86%':'−  40.05%',color,19);
}
label(68,322,'−π/2');label(382,322,'0');label(670,322,'π/2');label(265,355,'Imposed propagation phase');
files['direction.svg']=svg+'</svg>\n';

// Independent finite star using real bright modes at each k.
// Rotate each pair (visible,hidden) into the coupling and its orthogonal dark mode.
let ring=[];
for(let z of clock)for(let N of [128,512]){
  const {P,j,h,s,t}=z;
  const k=seq(N).map(i=>2*pi*i/N);
  const g=k.map(u=>sqrt((v2+W(P,u,s))/N)),d=k.map(u=>6-2*cos(u)-2*j*cos(P-u)-omega(P,h));
  let a=new Float64Array(N+1),b=new Float64Array(N+1);a[N]=1;
  let steps=Math.ceil(4*t);
  for(let l=0;l<steps;l++){
    let x=a.slice(),y=b.slice();
    for(let m=1;m<=20;m++){
      let f=t/(steps*m),xe=0,ye=0;
      for(let i=0;i<N;i++){
        xe+=f*g[i]*y[i];ye-=f*g[i]*x[i];
        let rx=f*(d[i]*y[i]+g[i]*y[N]),ry=-f*(d[i]*x[i]+g[i]*x[N]);
        a[i]+=rx;b[i]+=ry;x[i]=rx;y[i]=ry;
      }
      x[N]=xe;y[N]=ye;a[N]+=xe;b[N]+=ye;
    }
  }
  let error=hypot(a[N]-z.re,b[N]-z.im);
  near(error,0);
  ring.push({P,j,h,s,t,N,re:a[N],im:b[N],error});
}
csv('ring',ring);
let sites=[];
for(let [br,bi,cr,ci] of [[0,.3,0,.15],[.45,-.15,-.45,-.30],[.1,-.25,.3,.2]]){
  let rows=[[0,.5],[pi/2,.25],[-pi/2,.25],[pi/2,.75]];
  function intensity(P,k){
    return (.4+br*cos(k)-bi*sin(k)+cr*cos(k-P)-ci*sin(k-P))**2+
      (br*sin(k)+bi*cos(k)+cr*sin(k-P)+ci*cos(k-P))**2;
  }
  let [r,a,b,c]=rows.map(([P,j])=>{
    let [R,f]=geom(P,j);
    return R*(intensity(P,f)-intensity(P,f+pi))/2;
  });
  let ur=((a+b)/2-.25*r/1.5)/.75,vr=r/1.5-ur;
  let d=(a-b)/2,e=c-ur-.75*vr;
  let ui=2*(d-e),vi=d+.25*ui;
  let plus=intensity(0,pi/2),minus=intensity(0,-pi/2);
  let B=-2*(ui+vi)/(plus+minus);
  near(B,(plus-minus)/(plus+minus));
  sites.push({br,bi,cr,ci,r,a,b,c,B});
}
csv('sites',sites);
return files;
}
const fs=require("node:fs");
for(const [name,data] of Object.entries(calculate()))fs.writeFileSync(name,data);
