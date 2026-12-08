from base import *
def run(out):
    cfg=config(); led=read('T52_emissions.csv');p=float(read('G101_calibration.csv')[0]['flip_probability']);obs=[]
    for mode,(mass,K,wait) in cfg['devices'].items():
        for branch in sorted(set(r['branch'] for r in led)):
            src=[r for r in led if r['branch']==branch]
            U=mass*K;V=mass/K;u0=-cfg['initial_x'];v0=cfg['initial_x'];mtau=0.;last=None
            for r in src:
                if int(r['hit'])==0: continue
                e=float(r['emission_energy']);us=float(r['launch_t'])-float(r['launch_x']);tau=(us-u0)*mass/V;mtau+=tau; vh=v0+tau*U/mass
                U+=2*e; excited=math.sqrt(U*V); release=vh+wait*U/excited;u0=us+wait*V/excited;v0=release
                f=(V-mass**2/U)/2;V-=2*f; q=(1-p)**2+p**2+2*p*(1-p)*math.cos(f)
                latency=1+cfg['memory_period']*(1-q)/q
                key=mode+':'+branch+':'+r['stage']
                obs+=record(key,echo=release,returned_energy=f,mirror_recv=mtau,mirror_send=mtau+wait,mirror_p=(U-V)/2,latency=latency,click_mean=release+latency,xplus=(1+math.cos(f))/2,yplus=(1+math.sin(f))/2)
                if last is not None:obs+=record(key+':gap',source_proper=float(r['proper_t'])-last[0],launch_null=us-last[1],return_gap=release-last[2],click_gap=release+latency-last[3])
                last=float(r['proper_t']),us,release,release+latency
                mtau+=wait
    write(out,'forecast.csv',obs)
if __name__=='__main__':run(sys.argv[1])
