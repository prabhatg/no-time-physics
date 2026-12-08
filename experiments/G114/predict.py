from util import *
from fractions import Fraction
def run(out):
    cfg=casefile();K=float(Fraction(rows(ROOT/'G113_wire.csv')[0]['K']))**cfg['reference_hops']; data=[]
    for a in cfg['alpha']:
        for i,u in enumerate(cfg['pings']):
            tau=-math.log1p(-a*K*u)/a if a else K*u
            v=2*cfg['base_range']+(K*math.expm1(a*tau)/a if a else K*tau)
            d=(v-2*cfg['base_range']-K*K*u)/K
            data.append(dict(accel=a,nonce=i,send=u,proper=tau,returned=v,programmed_wait=d))
    save(out,'forecast.csv',data)
if __name__=='__main__':run(sys.argv[1])
