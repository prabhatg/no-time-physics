from math import pi, sin, cos, sqrt, log10
import json
from common import P, ID, read, write, rules


def primary(y, f, case, ch):
    if ID=="T130":
        scale=(1+float(case))*P["clock_Gyr"][ch]
        re=cos(2*pi*y/scale)-cos(2*pi*f/scale)
        im=sin(2*pi*y/scale)-sin(2*pi*f/scale)
        return sqrt(re*re+im*im),.01
    if ID=="T131": return abs(y-f),.05  # cm/s over 20 yr
    if ID in ["G193","G194"]: return abs(y-f)/abs(y),.002
    p=json.load(open("published.json"))
    if case=="chronometer":
        sigma=sqrt(p[case]["sigma"]**2+(f*P["sigma_H0"]/P["H0"])**2)
        return abs(y-f)/sigma,2.
    q=p[case]
    # Null residual DM-F DH, retaining both observables and covariance.
    sd=sqrt(q["sDM"]**2+(f*q["sDH"])**2-2*f*q["rho"]*q["sDM"]*q["sDH"])
    return abs(q["DM"]-f*q["DH"])/sd,2.


def main():
    preds=read("predictions.csv");data=read("instrument.csv")
    out=[]
    for m in data:
        if m["resolution"]=="normal": continue
        case,ch=m["case"],m["channel"]
        y=float(m["reading"])
        for p in preds:
            if (case,ch)!=(p["case"],p["channel"]):continue
            f=float(p["prediction"])
            err,lim=primary(y,f,case,ch)
            normal=next((x for x in data if x["world"]==m["world"] and x["case"]==case and x["channel"]==ch and x["resolution"]=="normal"),None)
            refinement=primary(y,float(normal["reading"]),case,ch)[0] if normal else ""
            out.append(dict(case=case,channel=ch,world=m["world"],rule=p["rule"],reading=y,prediction=f,
                            difference=y-f,error=err,threshold=lim,passes=int(err<=lim),refinement=refinement))
    write("observations.csv",out)
    rows=[r for r in out if r["world"]==out[0]["world"]]
    cases=list(dict.fromkeys((r["case"],r["channel"]) for r in rows))
    colors=["#196899","#bc4f2b","#27795e"]
    height=143+len(cases)*44
    lines=[f'<svg xmlns="http://www.w3.org/2000/svg" width="730" height="{height}" viewBox="0 0 730 {height}">',
           '<rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#172c3a">',
           f'<text x="14" y="24" font-size="20">{ID} · Forecast errors in the {rows[0]["world"].replace("_"," ")} fixture</text>']
    for j,rule in enumerate(rules()):
        lines.append(f'<circle cx="{20+j*194}" cy="48" r="4" fill="{colors[j]}"/><text x="{28+j*194}" y="53" font-size="13">{rule.replace("_"," ")}</text>')
    def x(err,lim):return 170+(max(-5.,min(3.,log10(max(err/lim,1e-8))))+5)*59
    for i in range(-5,4):
        xx=x(10**i,1)
        lines.append(f'<line x1="{xx}" x2="{xx}" y1="68" y2="{height-47}" stroke="{"#6e4a42" if i==0 else "#dce2e6"}"/>')
        lines.append(f'<text x="{xx}" y="{height-30}" text-anchor="middle" font-size="11">10^{i}</text>')
    for j,(case,ch) in enumerate(cases):
        y=88+j*44
        label=case+(" / "+ch if ID=="T130" else "")
        lines.append(f'<text x="14" y="{y+4}" font-size="13">{label}</text>')
        for k,r in enumerate([r for r in rows if r["case"]==case and r["channel"]==ch]):
            lines.append(f'<circle cx="{x(r["error"],r["threshold"]):.4f}" cy="{y-8+k*8}" r="3.8" fill="{colors[k]}"/>')
    lines.append(f'<text x="405" y="{height-6}" text-anchor="middle" font-size="12">Error / registered limit (log scale; left edge includes smaller errors)</text></g></svg>')
    open("figure.svg","w").write("\n".join(lines)+"\n")
if __name__=="__main__":main()
