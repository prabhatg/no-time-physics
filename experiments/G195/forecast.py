"""Friedmann integral forecasts. No held readouts are loaded here."""
from math import pi, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq
from common import P, ID, ARC, cases, rules, write


def predict(rule,case,ch,H):
    om=P["models"].get(rule,0.3)
    rate=H/P["Mpc_km"]*P["year_s"]*1e9
    c=P["c_kms"]
    def E(z): return sqrt(om*(1+z)**3+1-om)
    def chi(z): return c/H*quad(lambda s: 1/E(s),0,z,epsabs=1e-11)[0]
    if ID=="G195":
        return H*E(P["chronometer_z"]) if case=="chronometer" else chi(P["bao_z"])*H*E(P["bao_z"])/c
    if ID=="G194":
        zl,zs=P["lens_pairs"][int(case[-1])-1]
        d=chi(zl)*chi(zs)/(chi(zs)-chi(zl))
        theta=P["einstein_arcsec"]*ARC
        beta=P["source_fraction"]*theta
        scale=P["sheet_lambda"] if rule=="mass_sheet" else 1.0
        return d*P["Mpc_km"]/c/86400 * 2*theta*beta*scale
    z=float(case)
    if ID=="G193":
        if rule=="empty_beam":
            d=c/H*quad(lambda s: 1/((1+s)**2*E(s)),0,z)[0]
        else: d=chi(z)/(1+z)
        return (P["rod_kpc"]/1000)/d/ARC
    if ID=="T131":
        if rule=="zero_drift": return 0.0
        return c*1e5*H/P["Mpc_km"]*P["baseline_years"]*P["year_s"]*(1-E(z)/(1+z))
    dur=P["clock_Gyr"][ch]
    if rule=="linear_rest": return (1+z)*dur
    # Redshifts of the first transmitted mark and initial reception define
    # emission and reception scale factors. Integrate to the second mark.
    a=1/(1+z)
    def diff(x,degree): return 1/(rate*x**degree*sqrt(om/x**3+1-om))
    def integral(a,b,degree):return quad(lambda x:diff(x,degree),a,b,epsabs=1e-12)[0]
    a2=brentq(lambda aa: integral(a,aa,1)-dur,a,a+1,xtol=8e-15)
    horizon=integral(a,a2,2)
    b2=brentq(lambda bb: integral(1,bb,2)-horizon,1,2,xtol=8e-15)
    return integral(1,b2,1)


def main():
    rows=[]
    for case,ch in cases():
        for rule in rules():
            h=P["H0"];s=P["sigma_H0"]
            y=predict(rule,case,ch,h)
            yl=predict(rule,case,ch,h-s)
            yh=predict(rule,case,ch,h+s)
            rows.append(dict(case=case,channel=ch,rule=rule,prediction=y,at_Hminus=yl,at_Hplus=yh))
    write("predictions.csv",rows)

if __name__=="__main__": main()
