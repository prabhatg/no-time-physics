from model import *
from collections import defaultdict
def pooled(path):
    result={}
    for a in read(path):
        key=(a["world"],a["route"],a["material"]);d={k:float(a[k]) for k in LABELS}
        result[key,int(a["grant"])]=d
        s=result.setdefault((key,0),dict.fromkeys(LABELS,0.))
        for k,v in d.items():s[k]+=v
    return result
def obs(q):
    return (complex(float(q["ax"]),float(q["ay"])),complex(float(q["bx"]),float(q["by"])),
            complex(float(q["bz"])),complex(float(q["ex"]),float(q["ey"])),complex(float(q["hx"]),float(q["hy"])))
def captured(q):
    a=complex(float(q["ax"]),float(q["ay"]));b=complex(float(q["bx"]),float(q["by"]))
    return (a,b,complex(float(q["bz"])),a.conjugate()*b,a.conjugate()**2*b)
def main():
    target=pooled("raw.csv");pred=pooled("forecast.csv");bins=[];scores=[];meters=[];conditional=[];aliases=[];baths=[]
    label=("A","B","Bz","E","H")
    for (key,g),raw in target.items():
        if g:continue
        w,r,m=key
        for candidate in WORLDS:
            test=(candidate,r,m);base=dict(world=w,model=candidate,route=r,material=m);n=bad=0;worst=pool=0.
            for h in range(H+1):
                x=target[key,h];y=pred[test,h]
                if x["home"]<1e-6:continue
                for k,xx,yy in zip(label,obs(x),obs(y)):
                    delta=abs(xx/x["home"]-yy/y["home"]) if y["home"]>0 else 2.
                    bins.append(dict(**base,grant=h,meter=k,error=delta))
                    if h:n+=1;bad+=delta>=.01;worst=max(worst,delta)
                    else:pool=max(pool,delta)
            scores.append(dict(**base,eligible=n,failed=bad,worst=worst,pooled=pool,outcome=max(abs(raw[k]-pred[test,0][k]) for k in LABELS[:4]),**{k:raw[k] for k in LABELS[:4]}))
            for k in LABELS[13:]:meters.append(dict(**base,meter=k,actual=raw[k],prediction=pred[test,0][k],error=abs(raw[k]-pred[test,0][k])))
    gathered=read("reunions.csv.gz")
    lab={(q["sid"],int(q["grant"])):q for q in gathered}
    agg=defaultdict(lambda:[0,0,0.,0.,0.])
    for q in read("conditional.csv.gz"):
        a=lab[q["sid"],int(q["grant"])];weight=float(a["weight"])*float(a["home_mass"])
        if weight<=0:continue
        for k,p,z in zip(label,obs(q),captured(a)):
            u=agg[a["world"],a["route"],a["material"],q["aperture"],q["law"],k];err=abs(p-z)
            u[0]+=1;u[1]+=err>=.01;u[2]=max(u[2],err);u[3]+=weight*err;u[4]+=weight
    for (w,r,m,a,c,k),u in agg.items():conditional.append(dict(world=w,route=r,material=m,aperture=a,law=c,meter=k,eligible=u[0],failed=u[1],worst=u[2],mean_error=u[3]/u[4]))
    preps={(a["world"],a["route"],a["material"],int(a["seed"]),int(a["grant"])):a for a in gathered}
    records=defaultdict(list)
    for q in read("pickup.csv.gz"):
        records[q["sid"]].append(tuple(q[k] for k in ("kind","begin","end","d0","d1","who","impulse")))
    for (w,r,m,s,g),a in preps.items():
        if s>=8 or float(a["home_mass"])==0: continue
        b=preps[w,r,m,s+8,g]
        aliases.append(dict(world=w,route=r,material=m,seed_pair=s,grant=g,endpoint_records_equal=int(records[a["sid"]]==records[b["sid"]]),
                        gap_A=abs(captured(a)[0]-captured(b)[0]),gap_B=abs(captured(a)[1]-captured(b)[1]),gap_Bz=abs(captured(a)[2]-captured(b)[2])))
    therm=defaultdict(lambda:[0.,0.,0.])
    for q in read("bath.csv.gz"):
        key=q["world"],q["route"],q["material"];u=therm[key];v=float(q["mass"])
        for j,k in enumerate(("bit","new","heat")):u[j]+=v*int(q[k])
    for q in read("bath-forecast.csv"):
        key=q["world"],q["route"],q["material"]
        data=dict(zip(("initial_one","residual","heat"),therm[key]));data.update(resonant_work=0.,pickup_drive=target[key,0]["samples"]*.005)
        assert abs(data["initial_one"]-data["residual"]-data["heat"])<1e-9
        for k,v in data.items():baths.append(dict(world=key[0],route=key[1],material=key[2],meter=k,actual=v,pred=float(q[k]),error=abs(v-float(q[k]))))
    for nm,file in (("scores",scores),("bins",bins),("meters",meters),("conditional-scores",conditional),("aliases",aliases),("reset",baths)):table(nm+".csv",file)
    if ID=="T177":bars=[(q["route"]+" "+q["material"],q["worst"]) for q in scores if q["model"]==q["world"]=="live"];title="Largest pre-launch bin error"
    elif ID=="T178":bars=[(q["route"]+" "+q["aperture"],q["worst"]) for q in conditional if q["world"]==q["law"]=="live" and q["material"]=="C" and q["meter"]=="A"];title="Conditional rotor errors on material C"
    elif ID=="T179":bars=[(q["model"]+" "+q["route"],q["worst"]) for q in scores if q["material"]=="C" and q["world"]=="live"];title="Pre-launch clock errors on material C"
    elif ID=="G241":bars=[(q["route"]+" "+q["material"],q["actual"]) for q in meters if q["model"]==q["world"]=="live" and q["meter"]=="extension"];title="Static extension per force unit"
    else:bars=[(q["world"]+" "+q["route"],q["actual"]) for q in baths if q["material"]=="C" and q["meter"]=="heat"];title="Reservoir heat per launch for the wrap latch"
    height=70+36*len(bars);s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 {height}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#153047">',f'<text x="18" y="30" font-size="18">{ID} · {title}</text>']
    for i,(name,v) in enumerate(bars):
        y=52+i*36;width=260*abs(v)/max(1e-12,max(abs(b) for _,b in bars));s.append(f'<text x="18" y="{y+12}">{name}</text><rect x="190" y="{y}" width="{width:.5f}" height="15" fill="#147878"/><text x="{205+width:.3f}" y="{y+12}">{v:.6g}</text>')
    Path("figure.svg").write_text("\n".join(s+["</g></svg>"])+"\n")
if __name__=="__main__":main()
