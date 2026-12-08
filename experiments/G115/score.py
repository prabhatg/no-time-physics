from util import *
import numpy as np
from fractions import Fraction
def run(out):
    cfg=casefile();w=float(Fraction(rows(ROOT/'G113_wire.csv')[0]['relative_speed']));bench=rows(ROOT/'G101_calibration.csv')[0];c=float(bench['cos']);s=float(bench['sin'])
    lines={(r['route'],r['material']):float(r['received']) for r in rows(ROOT/'T50_observations.csv')}
    channel={r['source']:r for r in rows(ROOT/'T42_channel.csv') if float(r['cut_pi'])==.5}
    arr=np.arange(cfg['duration']);outrows=[];raw=[];radar=[];tests=[]
    for name,route,h,m,b in cfg['cases']:
        speeds=[0.]
        for _ in range(h):speeds.append((speeds[-1]+w)/(1+w*speeds[-1]))
        v=speeds[-1]; t=arr/math.sqrt(1-v*v); x=v*t
        # Backtrace the outbound null characteristic from each receiver bin.
        for v in reversed(speeds[:-1]):
            t=(t-x)/(1-v);x=v*t
        offset=t-cfg['emitted_center']; ip=np.exp(-(offset**2)/(4*cfg['width']**2)+1j*lines['local',m]*offset)
        ip/=np.linalg.norm(ip); mem=0j; detected=[]; balance=0.
        for tick,signal in enumerate(ip):
            port=c*signal-s*mem; new=np.exp(1j*lines['three','A'])*(s*signal+c*mem)
            balance=max(balance,abs(abs(signal)**2+abs(mem)**2-abs(port)**2-abs(new)**2))
            mem=new;detected.append(port)
            if max(abs(signal)**2,abs(port)**2,abs(mem)**2)>1e-12:
                raw.append(dict(case=name,bin=tick,in_mass=float(abs(signal)**2),out_mass=float(abs(port)**2),stored=float(abs(mem)**2)))
        y=np.array(detected);counts=np.abs(y)**2; mass=sum(counts); conditional=counts/mass; pre=float(np.dot(arr,np.abs(ip)**2)); center=float(np.dot(arr,conditional))
        serial=np.vdot(y[:-1],y[1:])/mass
        r=channel[b]; pbright=.5*(float(r['p0'])+float(r['p1']))+float(r['Re01'])
        echo=[]
        for u in cfg['radar_pings']:
            t=float(u);x=0.
            for v in speeds[1:]:
                t=(t-x)/(1-v);x=v*t
            mirror_stamp=t*math.sqrt(1-speeds[-1]**2)
            for v in reversed(speeds[:-1]):
                t=(t+x)/(1+v);x=v*t
            radar.append(dict(case=name,home_sent=u,mirror=mirror_stamp,home_return=t));echo.append(t)
        outrows.append(dict(case=name,frequency=float(np.angle(serial)),yield_per_launch=mass*pbright,latency=center-pre,radar_ratio=(echo[1]-echo[0])/(cfg['radar_pings'][1]-cfg['radar_pings'][0]),arrival=center,Xplus=.5+.5*serial.real,Yplus=.5+.5*serial.imag))
        tests.extend([(name+' local probability balance',balance,'<=',1e-10),(name+' late memory',abs(mem)**2,'<=',1e-10),(name+' total output',abs(1-mass),'<=',1e-10),(name+' conditional frequency T50',abs(float(np.angle(serial))-lines[route,m]),'<=',2e-8)])
    tests+=comparisons(rows(ROOT/'forecast.csv'),outrows,['case'],['frequency','yield_per_launch','latency','radar_ratio','arrival','Xplus','Yplus'],2e-8)
    indexed={r['case']:r for r in outrows};A=indexed['A_three'];B=indexed['B_three'];M=indexed['A_minus']
    tests.extend([('constant delay rival',abs(A['latency']-B['latency']),'>=',1),('static source drift radar miss',A['radar_ratio']-1,'>=',1),('changed herald yield',abs(A['yield_per_launch']-M['yield_per_launch']),'>=',.1),('same heralded conditional time',abs(A['arrival']-M['arrival']),'<=',1e-10)])
    save(out,'observations.csv',outrows);save(out,'counter_bins.csv',raw);save(out,'radar.csv',radar);check(out,tests)
    plot(out,'Delay at a dispersive receiving station','Mean recording delay in receiver ticks, conditional on herald',[(r['case'],r['latency']) for r in outrows])
if __name__=='__main__':run(sys.argv[1])
