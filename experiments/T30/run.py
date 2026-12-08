"""Score mobile and pinned full-grid simulations against the sealed spectra and ledgers."""
import argparse,csv,hashlib,os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from common import CASES,DEPTH,N,save
from grid import initial,gates,step,counters,layer_counts

HERE=Path(__file__).resolve().parent


def load(path,key):
    with path.open() as f:
        return {tuple(r[k] for k in key):r for r in csv.DictReader(f)}


def picture(out,ledger,spectra):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"]="T30"
    import matplotlib.pyplot as plt
    fig,(a,b)=plt.subplots(1,2,figsize=(9,3.9),layout='constrained')
    x=np.fft.fftshift(np.fft.fftfreq(N))*2
    for model,epoch,name,color,style in (("mobile","in","Incoming","#666","--"),
        ("mobile","out","Mobile partner","#246593","-"),("pinned","out","Pinned reflector","#bc6223",":")):
        vals=[r for r in spectra if (r["case"],r["model"],r["epoch"])==("approach",model,epoch)]
        for ax,field in ((a,"P_B"),(b,"P_total_K")):
            ax.plot(x,np.fft.fftshift([r[field] for r in vals]),style,label=name,color=color)
    a.set(xlabel="Partner crystal momentum k/π",ylabel="Probability per momentum bin")
    b.set(xlabel="Total crystal momentum K/π",ylabel="Probability per momentum bin")
    a.legend(frameon=False,fontsize=8)
    fig.savefig(out/"T30_recoil.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock,out):
    out.mkdir(parents=True,exist_ok=True)
    for line in (lock/"lock.sha256").read_text().splitlines():
        digest,file=line.split()
        source=(lock/file) if (lock/file).exists() else (HERE/file)
        if hashlib.sha256(source.read_bytes()).hexdigest()!=digest:
            raise ValueError("Frozen checksum mismatch: "+file)
    led=load(lock/"forecast.csv",("case","model","epoch"))
    mom=load(lock/"forecast_spectra.csv",("case","model","epoch","bin"))
    exp=load(lock/"forecast_layers.csv",("case","model","layer"))
    rows,spec,layers,checks=[],[],[],[]
    def test(scope,name,value,op,limit):
        ok=value<limit if op=="<" else value>limit
        checks.append(dict(scope=scope,test=name,value=float(value),relation=op,limit=limit,passed=int(ok)))
    bykey={}
    for case,(ca,cb,ac,bc,enabled) in CASES.items():
        gs=gates(ac,bc,enabled)
        for model in ("mobile","pinned"):
            scope=case+"/"+model
            psi=initial((ca,cb))
            data_in,k_in=counters(psi,step(psi,gs,model))
            exposure=[]
            for d in range(DEPTH):
                m=layer_counts(psi)
                layers.append(dict(case=case,model=model,layer=d,**m))
                exposure.append(m["coincidence"])
                psi=step(psi,gs,model)
            data_out,k_out=counters(psi,step(psi,gs,model),k_in[:,2])
            test(scope,"finite_support_boundary_mass",max(r['boundary_mass'] for r in layers if
                 r['case']==case and r['model']==model),"<",1e-12)
            err_exposure=max(abs(float(exp[case,model,str(d)]['coincidence'])-v) for d,v in enumerate(exposure))
            test(scope,"independent_contact_exposure",err_exposure,"<",1e-10)
            for epoch,(data,kdata) in (("in",(data_in,k_in)),("out",(data_out,k_out))):
                tag=scope+"/"+epoch
                rows.append(dict(case=case,model=model,epoch=epoch,**data))
                errs=[abs(data[k]-float(v)) for k,v in led[case,model,epoch].items()
                      if k not in ('case','model','epoch')]
                test(tag,"independent_scalar_ledgers",max(errs),"<",1e-10)
                test(tag,"norm_error",abs(data['norm']-1),"<",1e-10)
                for i,(pA,pB,pK) in enumerate(kdata):
                    spec.append(dict(case=case,model=model,epoch=epoch,bin=i,P_A=pA,P_B=pB,P_total_K=pK))
                kerr=max(abs(kdata[i,j]-float(mom[case,model,epoch,str(i)][fld]))
                         for j,fld in enumerate(("P_A","P_B","P_total_K")) for i in range(N))
                test(tag,"independent_momentum_bins",kerr,"<",1e-10)
                test(tag,"momentum_spectra_normalized",max(abs(kdata.sum(axis=0)-1)),"<",1e-10)
            bykey[case,model]=(data_out,exposure)
            test(scope,"quasienergy_moment_drift",abs(complex(data_out['U_re']-data_in['U_re'],
                 data_out['U_im']-data_in['U_im'])),"<",1e-10)
            if model=="mobile":
                test(scope,"total_crystal_momentum_TV",data_out["K_TV_from_initial"],"<",1e-10)
    def val(case,model,name):
        return bykey[case,model][0][name]
    def change(case,model,name):
        return val(case,model,name)-val(case+"_off",model,name)
    test("approach","positive_partner_rail_recoil",change("approach","mobile","B_right"),">",.15)
    test("approach","positive_partner_spectral_recoil",change("approach","mobile","H_B"),">",.15)
    test("approach","negative_A_spectral_recoil",change("approach","mobile","H_A"),"<",-.15)
    test("approach","correlated_backward_forward_rails",val("approach","mobile","covariance"),">",.05)
    for fld in ("B_right","H_B"):
        test("approach/pinned","partner_unchanged_"+fld,abs(change("approach","pinned",fld)),"<",1e-10)
    test("approach/pinned","total_momentum_changed",val("approach","pinned","K_TV_from_initial"),">",.05)
    test("diverge","no_coincidence",sum(bykey["diverge","mobile"][1]),"<",1e-12)
    test("diverge","no_partner_recoil",val("diverge","mobile","B_right"),"<",1e-12)
    test("rotating","partner_response",max(abs(change("rotating","mobile",fld)) for fld in
         ("B_right","H_B")),">",.01)
    for fn,data in (("ledger",rows),("spectra",spec),("layers",layers),("checks",checks)):
        save(out/(fn+'.csv'),data)
    picture(out,rows,spec)
    print(f"{sum(r['passed'] for r in checks)}/{len(checks)} checks passed")
    for r in checks:
        if not r['passed']:
            print('Frozen miss:',r)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    ap.add_argument("--lock",type=Path,default=HERE)
    a=ap.parse_args()
    score(a.lock,a.out)
