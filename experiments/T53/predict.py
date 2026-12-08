from base import *
def run(out):
    cfg=config();data=read('T52_emissions.csv');rows=[]
    for b in [r for r in data if r['branch']=='AB_11']:
        for width in cfg['widths']:
            for setup in cfg['setups']:
                q=0 if setup=='no_kick' else float(b['emission_energy'])
                z=0 if setup=='undo' else q
                v=0 if setup=='tag' else math.exp(-z*z/(2*width*width))
                w=q*q/(2*cfg['meter_mass'])
                for j,phi in enumerate(cfg['phases']):
                    name=f"{b['line']}/{width}/{setup}/{j}"
                    rows+=record(name,visibility=v,xplus=(1+v*math.cos(phi))/2,yplus=(1+v*math.sin(phi))/2,
                                 mean_p_left=z,mean_p_right=-z,kick_work=w,return_work=-w if setup=='undo' else 0)
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
