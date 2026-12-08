"""Independent rest calibration and zero-field analytic Green-function forecast."""
import argparse
import csv
import hashlib
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def table(path, rows):
    with path.open("w",newline="") as out:
        w=csv.DictWriter(out,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(x,".17g") if isinstance(x,(float,np.floating)) else x
                        for k,x in row.items()})


def specimens():
    with (HERE/"specimens.csv").open() as f:
        for row in csv.DictReader(f):
            vs=[float(Fraction(row["V"+str(i)])) for i in range(3)]
            yield row["case"],vs,np.pi*float(Fraction(row["k_over_pi"]))


def calibrate():
    rows, fit=[], {}
    for probe,g in (("A",2/3),("B",-5/3)):
        for i,(u,lam) in enumerate(((.5,.25),(0.,.25),(.5,-.25),(1.,.5))):
            spin=np.exp(-1j*np.array([1,-1])*lam*g*u/2)/np.sqrt(2)
            q=2*(spin[1]*spin[0].conj()).imag
            if i==0:
                fit[probe]=np.arcsin(q)/(lam*u)
            rows.append(dict(species=probe,u=u,field=lam,fit_case=int(i==0),Q=q,
                             g_fit=fit[probe],Q_forecast=np.sin(lam*fit[probe]*u)))
    return rows,fit


def analytic(vs,k):
    velocity=2*np.sin(k)
    energy=-2*np.cos(k)
    h=np.diag(vs)+np.diag([-1.,-1],1)+np.diag([-1.,-1],-1)
    self_energy=np.diag([-np.exp(1j*k),0.,-np.exp(1j*k)])
    green=np.linalg.inv(energy*np.eye(3)-h-self_energy)
    psi=1j*velocity*green[:,0]
    # dG/dV_center = G |1><1| G for a fixed energy and fixed lead phases.
    deriv=1j*velocity*green[:,1]*green[1,0]
    dwell=abs(psi[1])**2/velocity
    amp={"T":psi[-1],"R":psi[0]-1}
    d_amp={"T":deriv[-1],"R":deriv[0]}
    return dwell,amp,d_amp,velocity,psi


def make(out):
    out.mkdir(exist_ok=True,parents=True)
    calibration,rates=calibrate()
    table(out/"calibration.csv",calibration)
    rows=[]
    for case,vs,k in specimens():
        dwell,amp,d_amp,vel,psi=analytic(vs,k)
        for channel in ("pooled","T","R"):
            if channel=="pooled":
                prob=sum(abs(a)**2 for a in amp.values())
                raw=-sum((amp[j].conj()*d_amp[j]).imag for j in amp)
            else:
                prob=abs(amp[channel])**2
                raw=-(amp[channel].conj()*d_amp[channel]).imag
            tau=raw/prob if prob>1e-12 else None
            rows.append(dict(case=case,channel=channel,k=k,incoming_flux=vel,
                             central_density=abs(psi[1])**2,prob=prob,dwell=dwell,
                             amplitude_real=amp[channel].real if channel in amp else None,
                             amplitude_imag=amp[channel].imag if channel in amp else None,
                             d_amp_real=d_amp[channel].real if channel in amp else None,
                             d_amp_imag=d_amp[channel].imag if channel in amp else None,
                             raw_clock_slope=raw,tau=tau,
                             A_signed_slope=rates["A"]*tau if tau is not None else None,
                             B_signed_slope=rates["B"]*tau if tau is not None else None))
    table(out/"forecast.csv",rows)
    # Locks are byte-level receipts for this reference environment.
    files=("calibration.csv","forecast.csv")
    (out/"lock.sha256").write_text("".join(f"{hashlib.sha256((out/n).read_bytes()).hexdigest()}  {n}\n" for n in files))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    make(ap.parse_args().out)
