from util import *
import numpy as np
from fractions import Fraction
def run(out):
    q=casefile(); K=float(Fraction(rows(ROOT/'G113_wire.csv')[0]['K']));c=float(rows(ROOT/'G101_calibration.csv')[0]['cos'])
    lines={(r['route'],r['material']):float(r['received']) for r in rows(ROOT/'T50_observations.csv')}
    phi=lines['three','A']; channel={r['source']:float(r['bright']) for r in rows(ROOT/'T42_channel.csv') if float(r['cut_pi'])==.5}
    grid=np.linspace(-np.pi,np.pi,8192,endpoint=False);data=[]
    for name,route,N,m,b in q['cases']:
        ratio=K**N; freq=lines['local',m]/ratio
        offsets=np.angle(np.exp(1j*(grid-freq)))
        power=np.exp(-2*(q['width']*ratio*offsets)**2);power/=sum(power)
        dwell=(1-c*c)/(1+c*c-2*c*np.cos(grid-phi));dt=float(np.dot(power,dwell))
        serial=complex(np.dot(power,np.exp(1j*grid)))
        data.append(dict(case=name,frequency=freq,yield_per_launch=channel[b],latency=dt,radar_ratio=ratio**2,arrival=q['emitted_center']*ratio+dt,Xplus=.5+.5*serial.real,Yplus=.5+.5*serial.imag))
    save(out,'forecast.csv',data)
if __name__=='__main__':run(sys.argv[1])
