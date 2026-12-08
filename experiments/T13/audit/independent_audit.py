"""Finite coherent receiver, evolved via Chebyshev–Bessel polynomials."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.special import jv

def receiver(upper, lower, upper_bonds, lower_bonds, length=32, gate=16, order=128):
    # List arms first, chain second, junctions last; internal-major basis.
    start = len(upper) + len(lower)
    chain = list(range(start,start+length))
    port,launch=chain[-1]+1,chain[-1]+2
    n=launch+1
    edges=[]
    spatial=[]
    for offset,word,weights in [(0,upper,upper_bonds),(len(upper),lower,lower_bonds)]:
        vertices=[launch,*range(offset,offset+len(word)),port]
        if len(weights)!=len(vertices)-1:
            raise ValueError("Need one specified hopping per consecutive vertex pair")
        spatial.extend((a,b,-w) for a,b,w in zip(vertices,vertices[1:],weights))
        for k,char in enumerate(word):
            if char in ("A","B"):
                j,g=(1,2/3) if char=="A" else (2,1.)
                a=offset+k
                edges.append((a,a+j*n,g))
    spatial.extend((a,b,-1.) for a,b in zip([port]+chain[:-1],chain))
    edges.extend((a+j*n,b+j*n,w) for a,b,w in spatial for j in range(3))
    row,col,val=zip(*edges)
    h=coo_matrix((val+val,(row+col,col+row)),shape=(3*n,3*n)).tocsr()
    scale=float(np.max(abs(h).sum(axis=1)))
    h=h/scale
    t0=np.zeros(3*n); t0[launch]=1.
    t1=h@t0
    coeff=jv(np.arange(order+1),gate*scale)
    psi=coeff[0]*t0-2j*coeff[1]*t1
    for k in range(2,order+1):
        t0,t1=t1,2*(h@t1)-t0
        psi+=2*(-1j)**k*coeff[k]*t1
    return psi,psi.reshape(3,n)[:,chain]


def selection_readout(chain):
    # Receiver acceptance sums all internal probabilities without resolving B.
    m=float(np.sum(abs(chain)**2))
    src,a=chain[:2]
    pos=np.sum(abs(src+1j*a)**2)/(2*m)
    neg=np.sum(abs(src-1j*a)**2)/(2*m)
    return np.array([pos-neg,np.vdot(a,a).real/m,m])


def analyzer_readout(chain, j):
    src,probe=chain[[0,j]]
    other=chain[3-j]
    m=np.sum(abs(chain)**2)
    def proj(vector):
        return np.vdot(vector,vector).real/m
    rp,rm=proj((src+probe)/np.sqrt(2)),proj((src-probe)/np.sqrt(2))
    ip,im=proj((src+1j*probe)/np.sqrt(2)),proj((src-1j*probe)/np.sqrt(2))
    spectator=proj(other)
    return dict(Q_plus=ip,Q_minus=im,X_plus=rp,X_minus=rm,zero=spectator,
                Q=ip-im,X=rp-rm,p=proj(probe))

def route_state(up, lo, controls, order=128):
    a,b,c=controls
    return receiver(up,lo,[a,1,1,c],[b,1,1,1],order=order)


def local_sensitivity(families, controls):
    """Six route-control slopes of T1−T2; second-order central differences."""
    columns=[]
    for r,(up,lo) in enumerate(families):
        def triple(x):
            return selection_readout(route_state(up,lo,x)[1]) * (1 if r==0 else -1)
        for j in range(3):
            direction=np.eye(3)[j]
            def symmetric(h):
                return (triple(controls[r]+h*direction)-triple(controls[r]-h*direction))/(2*h)
            coarse,fine=symmetric(1e-4),symmetric(5e-5)
            columns.append((4*fine-coarse)/3)
    return np.column_stack(columns)

def load_csv(root, name):
    import csv
    with (root/name).open(newline="") as stream:
        return list(csv.DictReader(stream))

def write_csv(root, name, rows):
    import csv
    with (root/name).open("w",newline="") as stream:
        writer=csv.DictWriter(stream,rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v,".15g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def run(root,out):
    locks=load_csv(root,"locked.csv")
    families=[(r["upper"],r["lower"]) for r in locks]
    x=[np.array([float(r[k]) for k in ("a","b","c")]) for r in locks]
    results,checks,probs,triples=[],[],[],[]
    def compare(label,value,tol=1e-10):
        checks.append(dict(test=label,value=value,tolerance=tol,passed=int(value<tol)))
    audit_mats={}
    for i,(row,family,ctrl) in enumerate(zip(locks,families,x)):
        tag=row["route"]
        state,sub=route_state(*family,ctrl)
        long,_=route_state(*family,ctrl,order=154)
        compare(tag+"_order_refinement",np.max(abs(state-long)),1e-12)
        compare(tag+"_unitarity",abs(np.vdot(state,state).real-1),1e-12)
        triple=selection_readout(sub)
        triples.append(triple)
        mass=triple[2]
        audit_mats[tag]=sub@sub.conj().T
        a,b=[analyzer_readout(sub,j) for j in (1,2)]
        probs.append((a,b))
        for name,reading in (("A",a),("B",b)):
            for basis in ("Q","X"):
                plus,zero,minus=reading[basis+"_plus"],reading["zero"],reading[basis+"_minus"]
                results.append(dict(route=tag,analyzer=basis+"_"+name,mass=mass,
                                    minus=minus,zero=zero,plus=plus,mean=plus-minus,
                                    population=reading["p"]))
                compare(tag+"_"+basis+name+"_probability",abs(plus+zero+minus-1),1e-12)
            compare(tag+"_X_"+name+"_parity",abs(reading["X"]),1e-12)
    residual=triples[0]-triples[1]
    gap=probs[0][1]["Q"]-probs[1][1]["Q"]
    qa=(triples[0][0]+triples[1][0])/2
    forecast=np.sin(1.5*np.arcsin(qa))
    metrics=[dict(quantity=k,value=v) for k,v in zip(("delta_Q_A","delta_p_A","delta_m"),residual)]
    metrics.extend(dict(quantity=k,value=v) for k,v in [
        ("signed_delta_Q_B",gap),("abs_delta_Q_B",abs(gap)),("forecast_at_mean_A",forecast)])
    for name in ("Q","X"):
        keys=(name+"_plus","zero",name+"_minus")
        tv=sum(abs(probs[0][0][k]-probs[1][0][k]) for k in keys)/2
        metrics.append(dict(quantity="total_variation_"+name+"_A_analyzer",value=tv))
    compare("locked_pair_triple_precision",max(abs(residual)))
    jac=local_sensitivity(families,x)
    sv=np.linalg.svd(jac,compute_uv=False)
    metrics.extend(dict(quantity="jacobian_singular_"+str(i+1),value=v) for i,v in enumerate(sv))
    metrics.append(dict(quantity="jacobian_condition_2",value=sv[0]/sv[-1]))
    jacrows=[dict(output=obs,control=var,sensitivity=jac[i,j])
             for i,obs in enumerate(("delta_Q_A","delta_p_A","delta_mass"))
             for j,var in enumerate(("R1a","R1b","R1c","R2a","R2b","R2c"))]
    verify_sources(root,locks,triples,probs,audit_mats,compare)
    out.mkdir(parents=True,exist_ok=True)
    for name,items in (("analyzer_audit.csv",results),("contrast_audit.csv",metrics),
                       ("response_jacobian.csv",jacrows),("audit_checks.csv",checks)):
        write_csv(out,name,items)
    print(f"{sum(r['passed'] for r in checks)}/{len(checks)} independent checks passed.")
    if not all(r["passed"] for r in checks):
        raise SystemExit(1)

def trace_check(root):
    tables=load_csv(root,"selection_A_only.csv")
    attempted=load_csv(root,"attempts.csv")
    families={}
    for row in attempted:
        for i in ("1","2"):
            families[row["family"+i]]=(row["upper"+i],row["lower"+i])
    worst=np.zeros(3)
    for row in tables:
        for suffix in ("1","2"):
            family=families[row["family"+suffix]]
            ctrl=[float(row[k+suffix]) for k in "abc"]
            triple=selection_readout(route_state(*family,ctrl)[1])
            expected=np.array([float(row[k+suffix]) for k in ("Q_A","p_A","m")])
            worst=np.maximum(worst,abs(triple-expected))
    return len(tables),worst


def verify_sources(root,locks,triples,probs,matrices,compare):
    n,worst=trace_check(root)
    for label,val in zip(("Q_A","p_A","m"),worst):
        compare(f"all_{n}_search_records_{label}",val)
    errors=[]
    for row in load_csv(root,"calibration.csv"):
        ang=(2/3 if row["probe"]=="A" else 1)*float(row["u"])
        errors.extend([abs(np.sin(2*ang)-float(row["Q"])),
                       abs(np.sin(ang)**2-float(row["population"]))])
    compare("separate_calibration",max(errors),1e-12)
    for r,tr in zip(locks,triples):
        expected=[float(r[k]) for k in ("Q_A","p_A","mass")]
        compare(r["route"]+"_locked_triple",max(abs(tr-expected)))
        compare(r["route"]+"_rest_forecast",
                abs(np.sin(1.5*np.arcsin(tr[0]))-float(r["predicted_Q_B"])))
    for row in load_csv(root,"readings.csv"):
        k=int(row["route"][1:])-1
        for j,key in enumerate(("A","B")):
            datum=probs[k][j]
            for q in ("X","Q","p"):
                compare(row["route"]+"_"+q+key,abs(datum[q]-float(row[q+"_"+key])))
    maxerr=0
    for row in load_csv(root,"analyzers.csv"):
        k=int(row["route"][1:])-1
        j=("A","B").index(row["probe"])
        basis=row["analyzer"]
        datum=probs[k][j]
        for key in ("plus","minus","zero"):
            prob=datum["zero" if key=="zero" else basis+"_"+key]
            maxerr=max(maxerr,abs(prob-float(row["p_"+key])))
    compare("all_analyzer_probabilities",maxerr)
    max_mat=0
    for row in load_csv(root,"density.csv"):
        i,j=["SAB".index(row[k]) for k in ("row","col")]
        val=matrices[row["route"]][i,j]
        max_mat=max(max_mat,abs(val-complex(float(row["real"]),float(row["imag"]))))
    compare("all_collected_matrix_entries",max_mat)
    fam=[(r["upper"],r["lower"]) for r in locks]
    xs=[np.array([float(r[k]) for k in "abc"]) for r in locks]
    jac=local_sensitivity(fam,xs)
    cols=("a1","b1","c1","a2","b2","c2")
    primary_jac=np.array([[float(r[k]) for k in cols] for r in load_csv(root,"jacobian.csv")])
    compare("residual_jacobian_max_error",np.max(abs(jac-primary_jac)),1e-7)


if __name__=="__main__":
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.input,args.out)
