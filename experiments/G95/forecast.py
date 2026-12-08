"""Point-source Green function and forecasts using one measured clock response."""
import argparse
from fractions import Fraction as F
from pathlib import Path
from common import HERE,N,K,M,RULES,periods,rows,write


def field(s,q,x):
    return F(q*min(s,x)*(N-max(s,x)),N)


def main(out,calib):
    out.mkdir(exist_ok=True,parents=True)
    r=rows(calib/"calibration.csv")[0];p=periods()
    observed=F(int(r["last"])-int(r["first"]),int(r["reference_periods"]))
    beta=(observed*p["A"]/p[r["material"]]-1)/field(int(r["source_site"]),int(r["charge"]),int(r["clock_site"]))
    write(out,"fitted.csv",[dict(beta=beta,A_period=p['A'],B_period=p['B'],one_source_clock_interval=observed)])
    forecasts=[]
    for row in rows(HERE/"cases.csv"):
        s,q,x=map(int,(row["s"],row["q"],row["x"]))
        for rule in RULES:
            phi=[field(6,1,i) if rule=="fixed_medium" else field(s,q,i) for i in range(N+1)]
            d=[1+beta*v for v in phi]
            ray=[F(1) if rule=="material_only" else z for z in d]
            clock=F(K*p["B"],p["A"])*d[x]
            echo=F(M*12,p["A"])*sum(ray[i]+ray[i+1] for i in range(x))
            assert clock.denominator==echo.denominator==1
            forecasts.append(dict(case=row['case'],model=rule,clock_B_delta_ticks=clock,
                              relative_B_rate=1/d[x],signed_rate_shift=1/d[x]-1,
                              radar_train_ticks=echo,per_echo_ticks=echo/M,
                              per_echo_excess=echo/M-F(24*x,p['A'])))
    write(out,"predictions.csv",forecasts)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    ap.add_argument("--calibration",type=Path,default=HERE)
    args=ap.parse_args();main(args.out,args.calibration)
