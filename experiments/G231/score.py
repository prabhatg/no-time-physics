"""Per-receipt phase errors, source timing, finite work and independent geometry."""
from shared import *
from collections import defaultdict
def index(file):
    d={(r["world"],r["route"],int(r["receipt"])):{k:float(r[k]) for k in FIELDS} for r in readcsv(file)}
    for w in WORLDS:
        for r in ROUTES:d[w,r,0]={k:sum(d[w,r,h][k] for h in range(1,NGRANT+1)) for k in FIELDS}
    return d
def phase(r):
    return {k:complex(r[x],r[y])/r["home"] for k,x,y in (("A","ax","ay"),("B","bx","by"),("E","ex","ey"),("H","hx","hy"))}|{"Z":r["bz"]/r["home"]}
def profile(path,tk):
    v=defaultdict(lambda:defaultdict(float))
    for e in readcsv(path):v[e["world"],e["route"]][float(e[tk])]+=float(e["expected_release"])
    return v
def finite_reset(log):
    p=sum(float(q["mass"]) for q in log if q["i"]=="1");end=sum(float(q["mass"]) for q in log if q["j"]=="1")
    a=next(q for q in log if q["i"]=="0" and q["j"]=="1");b=next(q for q in log if q["i"]=="1" and q["j"]=="0")
    ratio=(float(a["mass"])/(1-p))/(float(b["mass"])/p)
    om0=math.comb(BATH,EXC);om1=math.comb(BATH,EXC-1)
    def ensemble(e):
        return -sum(m*math.log(m) for n,u in ((om0,1-e),(om1,e)) for m in [u/n]*n)
    return dict(initial_one=p,final_one=end,heat_bath=sum(float(q["mass"])*int(q["heat"]) for q in log),
            work=0.,entropy_gain=ensemble(end)-ensemble(p),equilibrium_one=EXC/(BATH+1),
            ratio=ratio,erase_capacity_loss=math.log((om0+om1)/om0))
def main():
    obs=index("raw.csv");pr=index("forecast.csv");p=profile("source-profile.csv","local_elapsed");v=profile("profile-forecast.csv","elapsed")
    rr=readcsv("reservoir.csv");rf=readcsv("reset-forecast.csv");rows=[];bns=[];meters=[];rst=[];source=[];joint=[];races=[]
    logs=readcsv("grants.csv")
    for w in WORLDS:
        for r in ROUTES:
            qq=[q for q in logs if q["world"]==w and q["route"]==r]
            races.append(dict(world=w,route=r,launches=32,grants=len(qq),contested_grants=sum(float(q["force"])!=0 for q in qq),
               exact_ties=sum(float(q["force"])!=0 and q["landP"]==q["landS"] for q in qq),
               earlier_waiter_overtaken=sum(float(q["force"])!=0 and (float(q["landP"])>float(q["landS"]) if q["who"]=="0" else float(q["landS"])>float(q["landP"])) for q in qq)))
            for k in range(NGRANT+1):
                o=obs[w,r,k]
                if o["home"]>=1e-6:
                    joint.append(dict(world=w,route=r,receipt=k,rms=math.sqrt(max(0.,2-2*phase(o)["H"].real))))
            for m in WORLDS:
                key=dict(world=w,model=m,route=r);cnt=bad=0;worst=pool=0.
                for k in range(NGRANT+1):
                    a=obs[w,r,k];b=pr[m,r,k]
                    if a["home"]<1e-6:continue
                    ph=phase(b) if b["home"]>0 else {}
                    for name,val in phase(a).items():
                        pred=ph.get(name,0);err=abs(val-pred) if ph else 2.
                        bns.append(dict(**key,receipt=k,meter=name,home=a["home"],actual_re=val.real,actual_im=val.imag,pred_re=pred.real,pred_im=pred.imag,error=err))
                        if k:cnt+=1;bad+=err>=.01;worst=max(worst,err)
                        else:pool=max(pool,err)
                a=obs[w,r,0];b=pr[m,r,0]
                rows.append(dict(**key,eligible=cnt,failed=bad,max_bin=worst,max_pool=pool,outcome=max(abs(a[k]-b[k]) for k in FIELDS[:4]),**{k:a[k] for k in FIELDS[:4]}))
                for field in FIELDS[13:]:meters.append(dict(**key,meter=field,actual=a[field],pred=b[field],error=abs(a[field]-b[field])))
                z=finite_reset([q for q in rr if q["world"]==w and q["route"]==r]);pred=next(q for q in rf if q["world"]==m and q["route"]==r)
                for name,val in z.items():rst.append(dict(**key,meter=name,actual=val,pred=float(pred[name]),error=abs(float(pred[name])-val)))
                ac=fc=err=0.
                for tm in sorted(set(p[w,r])|set(v[m,r])):
                    ac+=p[w,r][tm];fc+=v[m,r][tm];err=max(err,abs(ac-fc))
                assert abs(ac-a["spring"])<1e-9
                source.append(dict(**key,peak_cumulative_error=err,release=ac,predicted=fc))
    for fn,data in (("scores",rows),("bin-scores",bns),("meters",meters),("reset",rst),("source-scores",source),("joint",joint),("races",races)):table(fn+".csv",data)
    if ID=="T167":bars=[(q["world"]+" "+q["route"],q["max_bin"]) for q in rows if q["world"]==q["model"]];label="Maximum eligible phase error"
    elif ID=="T168":bars=[(q["world"]+" "+q["route"],q["earlier_waiter_overtaken"]) for q in races];label="Older waiter overtaken (unweighted grant count)"
    elif ID=="T169":bars=[(q["world"]+" "+q["route"],q["rms"]) for q in joint if q["receipt"]==0];label="RMS joint phase mismatch with planar rotor harmonic"
    elif ID=="G231":bars=[(q["model"]+" "+q["route"],q["peak_cumulative_error"]) for q in source if q["world"]=="live"];label="Peak cumulative release error (quanta per launch)"
    else:bars=[(q["world"]+" "+q["route"],q["actual"]) for q in rst if q["meter"]=="final_one" and q["world"]==q["model"]];label="Bit occupation after a finite reset contact"
    h=70+36*len(bars);s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 {h}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#173448">',f'<text x="18" y="30" font-size="18">{ID} · {label}</text>']
    for i,(name,num) in enumerate(bars):
        y=54+i*36;width=285*num/max(.000001,max(b for _,b in bars));s.append(f'<text x="18" y="{y+12}">{name}</text><rect x="202" y="{y}" height="15" width="{width:.5f}" fill="#18757b"/><text x="{214+width:.3f}" y="{y+12}">{num:.5g}</text>')
    Path("figure.svg").write_text("\n".join(s+["</g></svg>"])+"\n")
if __name__=="__main__":main()
