"""Closed-form predictions and nuisance fits for the two predeclared fixtures."""
import csv
import math
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

A, B, S, U, V = 0.125, 0.135, 1.60, 1.51, 1.78
HOME, MIRROR = 1.18, 1.96
W = 16*math.pi

def write(path, rows):
    with Path(path).open('w', newline='') as stream:
        writer=csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

def f(m,r):
    return 1-2*m/r

def lapse(m,r):
    return math.sqrt(f(m,r))

def rod(m,r):
    # Primitive of sqrt(r/(r-2m)), in geometric length units.
    return math.sqrt(r*(r-2*m))+2*m*math.log(math.sqrt(r)+math.sqrt(r-2*m))

def radar(m,r):
    # Primitive of 1/(1-2m/r).
    return r+2*m*math.log(r-2*m)

def build(parts):
    constants=[1.]
    for j in range(len(parts)-2,-1,-1):
        _,hi,m=parts[j]
        constants.insert(0,constants[0]*lapse(parts[j+1][2],hi)/lapse(m,hi))
    return [(*layer,c) for layer,c in zip(parts,constants)]

def shelf_observables(layers):
    inside, outside=layers[0],layers[-1]
    rate=inside[3]*lapse(inside[2],HOME)
    radial=sum(rod(m,hi)-rod(m,lo) for lo,hi,m,c in layers)
    optical=2*rate*sum((radar(m,hi)-radar(m,lo))/c for lo,hi,m,c in layers)
    def gradient(lo,hi,m):
        return (m/(lo**2*lapse(m,lo))-m/(hi**2*lapse(m,hi)))/(rod(m,hi)-rod(m,lo))
    mass=next(m for lo,hi,m,_ in layers if lo<=1.55<hi)
    return dict(inner_lapse_multiplier=inside[3], clock_ratio=rate/(outside[3]*lapse(outside[2],MIRROR)),
                inner_support_gradient=gradient(1.12,1.18,inside[2]),
                outer_support_gradient=gradient(1.86,1.96,outside[2]),rod=radial,
                roundtrip_home_proper_time=optical,inner_gap_sectional_curvature=2*mass/(1.55**3),
                sum_shell_proper_mass=sum(hi*(lapse(m,hi)-lapse(nextlayer[2],hi))
                                          for (_,hi,m,_),nextlayer in zip(layers,layers[1:])))

def phase(t,alias):
    return .5*t**2+(0.8*(1-math.cos(W*t))/W**2 if alias else 0)

def residual(ts,gain_bounds):
    times=np.array(ts)
    target=np.array([phase(t,False) for t in times]);model=np.array([phase(t,True) for t in times])
    design=np.column_stack([model,np.ones(len(times)),times])
    inequalities=np.column_stack([np.vstack([design,-design]),-np.ones(2*len(times))])
    ans=linprog([0,0,0,1],A_ub=inequalities,b_ub=np.r_[target,-target],
                bounds=[gain_bounds,(None,None),(None,None),(0,None)],method='highs')
    assert ans.success,ans.message
    return ans.x

def main():
    import sys
    dest=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    ratio=f(B,S)/f(A,S)
    q=ratio*(U-2*A)/(V-2*B)
    middle=(U-q*V)/(2*(1-q))
    assert A<middle<B
    single=build([(HOME,S,A),(S,MIRROR,B)])
    split=build([(HOME,U,A),(U,V,middle),(V,MIRROR,B)])
    a=shelf_observables(single);b=shelf_observables(split)
    rows=[dict(reading=k,single=a[k],split=b[k],difference=b[k]-a[k],
               half_separation=abs(b[k]-a[k])/2) for k in a]
    rows.append(dict(reading='mass_in_gap_at_1.55',single=A,split=middle,difference=middle-A,half_separation=(middle-A)/2))
    write(dest/'shelf-predictions.csv',rows)
    for k in list(a)[:4]:assert abs(a[k]-b[k])<1e-12
    for k in list(a)[4:7]:assert abs(a[k]-b[k])>1e-12
    times=[j/16 for j in range(17)]
    write(dest/'gate-predictions.csv',[dict(time=t,regular=phase(t,False),alias=phase(t,True),
         difference=phase(t,True)-phase(t,False),gate='original' if i%2==0 else 'additional')
         for i,t in enumerate(times)])
    rows=[]
    for name,ts in [('original',times[::2]),('interleaved',times)]:
        for label,bounds in [('fixed',(1,1)),('two_percent',(.98,1.02))]:
            gain,offset,drift,error=residual(ts,bounds)
            rows.append(dict(gates=name,candidate_gain=label,best_gain=gain,best_offset=offset,
                         best_linear_drift=drift,minimax_error=error,equal_symmetric_floor=error/2))
    write(dest/'nuisance-predictions.csv',rows)
    assert rows[1]['minimax_error']<1e-12 and rows[-1]['minimax_error']>0.0003

if __name__=='__main__':
    main()
