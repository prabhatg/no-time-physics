"""Explicit addressed source handshakes and exhaustive finite-detour histories."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import HERE,PROBES,NETWORKS,PAIRS,rows,stats,tv,write


def hardware(config,network,retain=False):
    # Build reciprocal edges and fix the single forward port at each interior node.
    names=[f"p{j}" for j in range(int(config["links"])+1)]
    if int(config["reverse"]):names.reverse()
    wires={n:[] for n in names}
    for x,y in zip(names,names[1:]):
        wires[x].append(y);wires[y].append(x)
    source,target=names[0],names[-1]
    stack=[source]; stages=[]; events=[]; counts=Counter(); tick=0
    def event(kind,at,where=""):
        counts[kind]+=1
        if retain:events.append(dict(index=len(events)+1,kind=kind,at=at,peer=where,source_H=tick))
    def send(path):
        for u,v in zip(path,path[1:]):
            assert v in wires[u]
            if network=="slow":
                event("relay_subevent",u,v);event("relay_subevent",u,v)
            event("relay_subevent",u,v)
    def service(kind):
        nonlocal tick
        # Source hears individual local requests. Hidden forwarding is not a clock input.
        for trial in range(1+int(network=="retry")):
            event("issue_request",stack[-1]);send(stack[::-1])
            tick+=1
            event("source_tick_and_permission",source);send(stack)
            if network=="retry" and trial==0:
                event("local_reject",stack[-1]);continue
            stages.append(kind)
            event("material_service",stack[-1],kind)
    event("arm_and_launch",source)
    while stack[-1]!=target:
        opts=[x for x in wires[stack[-1]] if len(stack)==1 or x!=stack[-2]]
        assert len(opts)==1
        stack.append(opts[0]);service("T")
    for cell in config["endpoint_in_processing_order"]:service(cell)
    event("turn",target)
    while len(stack)>1:
        stack.pop();service("T")
    event("source_reunion_and_stop",source)
    return stages,tick,counts,events


def possible(stage,probe):
    if probe=="C":
        return (2,4) if stage=="T" or stage=="C" else (3,)
    base=1 if probe=="light" or stage=="O" else 2
    return base,base+1


def rotations():
    # Unitary [[15,-8i],[-8i,15]]/17; starting ket |0> gives real and -i branches.
    r,i,den=1,0,1
    out=[]
    for _ in range(80):
        assert r*r+i*i==den*den
        out.append((F(r*r,den*den),F(i*i,den*den)))
        r,i,den=15*r-8*i,8*r+15*i,17*den
    return out


def fly(stages,probe,h,oscillator):
    choices=[possible(s,probe) for s in stages]
    counts=Counter()
    for outcome in product(*choices):
        n=0
        for increments in outcome:
            for _ in range(increments):
                n+=1
                if n>=80: raise ValueError("Nonwrapping capacity exceeded")
        counts[n]+=1
    total=sum(counts.values())
    pm={n:F(f,total) for n,f in counts.items()}
    joint={(h,n,b):p*oscillator[n][b] for n,p in pm.items() for b in (0,1)}
    return pm,joint,total,max(counts)


def main(out,ref):
    out.mkdir(parents=True,exist_ok=True)
    predicted=defaultdict(dict)
    for r in rows(ref/"predicted_joint.csv"):
        predicted[r["case"],r["network"],r["probe"]][int(r["H"]),int(r["N"]),int(r["mark"])]=F(r["p"])
    expected={(r["pair"],r["network"],r["probe"]):F(r["total_variation"]) for r in rows(ref/"predicted_pairs.csv")}
    declarations=rows(HERE/"apparatus.csv")
    osc=rotations()
    g88=rows(HERE/"G88_calibration.csv")[0]
    assert abs(float(osc[1][1])-float(g88["single_hit_receipt"]))<1e-14
    data={};est=[];result=[];support=[];cost=[];pairs=[];checks=[];traces=[]
    def check(name,x,rel,target):
        checks.append(dict(test=name,value=x,relation=rel,limit=target,passed=int(x==target if rel=="eq" else x>target)))
    for c in declarations:
        case=c["case"]
        for net in NETWORKS:
            stages,h,events,trace=hardware(c,net,retain=case=="selective_34")
            traces.extend(dict(case=case,network=net,**r) for r in trace)
            cost.append(dict(case=case,network=net,H=h,logical_stages=len(stages),
                             requests=events["issue_request"],rejects=events["local_reject"],
                             hidden_forwarding_events=events["relay_subevent"],material_services=events["material_service"]))
            for sp in PROBES:
                pm,jnt,branches,maximum=fly(stages,sp,h,osc)
                key=(case,net,sp)
                mean,var=stats(pm)
                data[key]=pm,jnt,h,mean,var
                result.append(dict(case=case,network=net,probe=sp,H=h,mean=mean,variance=var,
                             mark_probability=sum(p for (hh,n,b),p in jnt.items() if b),
                             max_exchanges=maximum,enumerated_histories=branches,unread_binary_flags=(branches.bit_length()-1)))
                support.extend(dict(case=case,network=net,probe=sp,H=hh,N=n,mark=b,p=w)
                             for (hh,n,b),w in sorted(jnt.items()))
                check("/".join(key)+"/joint_forecast_TV",tv(jnt,predicted[key]),"eq",0)
                check("/".join(key)+"/normalization",sum(jnt.values()),"eq",1)
                check("/".join(key)+"/nonnegative",int(min(jnt.values())>=0),"eq",1)
    for net in NETWORKS:
        scale_old=data["reference",net,"matter"][3]-data["reference",net,"light"][3]
        scale_new=data["reference",net,"C"][4]
        check(net+"/G89_unit",scale_old,"eq",F(rows(HERE/"G89_calibration.csv")[0]["reference_difference"]))
        check(net+"/C_unit",scale_new,"eq",2)
        for c in declarations:
            k=c["case"]; light=data[k,net,"light"]; matter=data[k,net,"matter"]; probe=data[k,net,"C"]
            old=(matter[3]-light[3])/scale_old;new=probe[4]/scale_new
            est.append(dict(case=k,network=net,light_mean=light[3],matter_mean=matter[3],C_mean=probe[3],
                        C_variance=probe[4],G89_extent=old,C_extent=new,source_H=probe[2],builder_L=c["links"]))
            if "clone" not in k and "mixed" not in k:check(net+"/"+k+"/C_ruler",new,"eq",int(c["links"]))
        for name,(a,b) in PAIRS.items():
            for sp in PROBES:
                fa,fb=data[a,net,sp],data[b,net,sp]
                d=tv(fa[1],fb[1])
                pairs.append(dict(pair=name,network=net,probe=sp,first=a,second=b,TV=d,
                                  equal_means=int(fa[3]==fb[3]),equal_source=int(fa[2]==fb[2])))
                check("/".join((name,net,sp,"contrast_forecast")),d,"eq",expected[name,net,sp])
                if name in ("selective","second"):
                    check("/".join((name,net,sp,"means")),fa[3]-fb[3],"eq",0)
                    check("/".join((name,net,sp,"threshold")),d,"gt" if sp=="C" else "eq",F(3,100) if sp=="C" else 0)
                if name in ("clone","mixed","reverse"):
                    check("/".join((name,net,sp,"null")),d,"eq",0)
                if name=="ordinary" and sp!="C":
                    check("/".join((name,net,sp,"G89_benchmark")),d,"gt" if sp=="matter" else "eq",F(1,5) if sp=="matter" else 0)
    for c in declarations:
        k=c["case"]
        hidden={r["network"]:r for r in cost if r["case"]==k}
        check(k+"/slow_forwarding",hidden["slow"]["hidden_forwarding_events"],"eq",3*hidden["prompt"]["hidden_forwarding_events"])
        if int(c["links"]): check(k+"/positive_traffic",hidden["prompt"]["hidden_forwarding_events"],"gt",0)
        for sp in PROBES:
            p,s,r=(data[k,n,sp] for n in NETWORKS)
            check(k+"/"+sp+"/slow_joint_TV",tv(s[1],p[1]),"eq",0)
            check(k+"/"+sp+"/retry_mobile_TV",tv(r[0],p[0]),"eq",0)
            check(k+"/"+sp+"/retry_H",r[2],"eq",2*p[2])
    for name,x in (("readouts",support),("moments",result),("extents",est),("pair_scores",pairs),
                   ("message_ledger",cost),("causal_trace",traces),("checks",checks)):
        write(out,name+".csv",x)
    plt.rcParams["svg.hashsalt"]="G91"
    fig,axes=plt.subplots(1,2,figsize=(9,3.5),layout="constrained",sharey=True)
    for ax,mode in zip(axes,("selective","clone")):
        for ident,color in zip(("34","42"),("#086f84","#bc5831")):
            pm=data[f"{mode}_{ident}","prompt","C"][0]
            n=sorted(pm);ax.plot(n,[float(pm[i]) for i in n],marker="o" if ident=="34" else "x",
                linestyle="-" if ident=="34" else "--",color=color,label=f"{ident[0]} links, {ident[1]} waits")
        ax.set(title=mode.capitalize()+" endpoint",xlabel="Returned C count (exchanges)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Probability per launch")
    fig.savefig(out/"G91.svg",metadata={"Date":None});plt.close(fig)
    print(sum(r["passed"] for r in checks),"/",len(checks),"exact checks passed")
    if any(not r['passed'] for r in checks): print([r for r in checks if not r["passed"]])


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    ap.add_argument("--reference",type=Path,default=HERE)
    args=ap.parse_args(); main(args.out,args.reference)
