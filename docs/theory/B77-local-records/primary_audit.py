from common import cases,flight,H,advance,angular
import csv,math
with open('B68-latch-audit.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['length','velocity','threshold','bank','analytic_stop','numerical_stop','polls','captured','fast_bin','slow_bin','sensor_work','ending_bank','clock_bound_low','clock_bound_high'])
    for c in cases():
        t,p,m,left=flight(c,True);a=flight(c)[0];marks=[];kinds=(1.2,.23)
        sens=0.
        for k in kinds:
            if left+.000000001>=.012:
                sens+=.012;left-=.012;marks.append(math.floor(256*math.exp(-k*t)))
            else:marks.append(-1)
        lo,hi=0.,H
        for k,b in zip(kinds,marks):
            if b<0:continue
            lo=max(lo,-math.log((b+1)/256)/k)
            if b:hi=min(hi,-math.log(b/256)/k)
        assert abs(a-t)<1e-8 and lo-1e-9<=t<=hi+1e-9
        assert abs(c[3]-(left+sens+.04*p+.025*m))<1e-9
        w.writerow([format(x,'.11g') for x in (*c,a,t,p,m,*marks,sens,left,lo,hi)])
