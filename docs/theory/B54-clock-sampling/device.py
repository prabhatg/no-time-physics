import sys
from shared import save
CASES={'early_center':(8,8,8,8),'early_split':(0,0,16,16),'late_center':(24,24,24,24),'late_split':(16,16,32,32),'mixed_a':(3,11,19,31),'mixed_b':(1,13,21,29)}
TRUE_GAIN=.00572
def instrument(word,read_atom):
    velocity=0.; position=0.; frac=0.; phase=0.; out={}; positions={}
    # Coordinates t/T; tags mark events, laser pulses read at 0,1,2.
    for tick in range(33):
        if tick:
            dt=1/16
            if read_atom:
                position+=velocity*dt+frac*dt**2/2;velocity+=frac*dt
            phase+=frac*dt
        out[tick]=phase;positions[tick]=position
        frac+=word.count(tick)/4
    if read_atom:return (positions[32]-2*positions[16]+positions[0])*TRUE_GAIN/.006
    return out
if __name__=='__main__':
    if sys.argv[1]=='clock':
        save('clock-records.csv',[dict(case=name,intervals=n,tick=t,normalized_F=record[t]) for name,w in CASES.items() for record in [instrument(w,False)] for n in (1,2,4,8) for t in range(32//n,33,32//n)])
    elif sys.argv[1]=='atom':
        save('atom-records.csv',[dict(case=name,phase_rad=instrument(w,True),arrival_ticks=' '.join(map(str,w))) for name,w in CASES.items()])
    else:raise SystemExit('clock or atom')
