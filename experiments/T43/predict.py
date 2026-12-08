"""Coherence follows overlaps of every surviving record, including the spectator copy."""
from base import *
def forecast():
    out=[];c=config();routes=read('G106_routes.csv')[1:]
    assert routes[0]['clock_reunion']!=routes[1]['clock_reunion'] and routes[0]['echo_reunion']!=routes[1]['echo_reunion']
    for r in read('T42_channel.csv'):
        cut=float(r['cut_pi']);src=r['source']
        if cut not in c['cuts'] or src not in c['phase_labels']:continue
        q=float(r['received']);coh=complex(float(r['Re01']),float(r['Im01']))
        for mode in c['modes']:
            cb=mode in ['unrecorded','erase_clock','erase_both','copy_then_erase','uncompute_copy_and_both']
            eb=mode in ['unrecorded','erase_echo','erase_both','copy_then_erase','uncompute_copy_and_both']
            overlap=int(cb and eb and mode!='copy_then_erase')
            for ph in c['phase_scan']:
                z=complex(math.cos(ph*math.pi),math.sin(ph*math.pi))
                out+=record(f'{cut:g}_{src}_{mode}_{ph:g}',bright=q/2+(coh*z).real*overlap,dark=q/2-(coh*z).real*overlap,no_receipt=1-q,clock_blank_received=q*int(cb),echo_blank_received=q*int(eb),copy_blank_received=q*int(mode!='copy_then_erase'))
    return out
if __name__=='__main__':write(sys.argv[1],'forecast.csv',forecast())
