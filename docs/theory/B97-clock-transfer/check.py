import cmath,csv,math
from pathlib import Path
from collections import defaultdict
import numpy as np
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).parent
def read(eid,file):return list(csv.DictReader((ROOT/'experiments'/eid/file).open()))
def write(file,header,rows):
    with (HERE/file).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header)
        for row in rows:w.writerow([format(x,'.12g') if isinstance(x,(float,np.floating)) else x for x in row])
base=read('T246','paths.csv')
words=sorted({r['history'] for r in base if r['read']=='1'})
chi=1.0592833460160171;a=.31*chi;b=.57*chi
rows=[];tilt=[]
for eps in [0,.01,.03,.10,.30,.60,1.20]:
    ux=np.array([[math.cos(a/2),-1j*math.sin(a/2)],[-1j*math.sin(a/2),math.cos(a/2)]])
    nr=np.array([[math.sin(eps),math.cos(eps)],[math.cos(eps),-math.sin(eps)]])
    ur=math.cos(b/2)*np.eye(2)-1j*math.sin(b/2)*nr
    errors=[]
    for word in words:
        v=np.array([1.,0.],complex)
        for c in word:v=(ux if c=='T' else ur)@v
        angle=word.count('T')*a+word.count('R')*b
        y=(2*v[0].conjugate()*v[1]).imag;z=abs(v[0])**2-abs(v[1])**2
        err=max(abs(y+math.sin(angle)),abs(z-math.cos(angle)))
        bound=4*word.count('R')*abs(math.sin(b/2)*math.sin(eps/2))
        assert err<=bound+1e-12
        errors.append(err);rows.append((eps,word,angle,y,z,err,bound))
    tilt.append((eps,len(words),sum(x<=.01 for x in errors),max(errors)))
write('tilt-paths.csv',['tilt_rad','word','phase_rad','spin_y','spin_z','max_error','bound'],rows)
write('tilt.csv',['tilt_rad','words','within_0.01','largest_error'],tilt)

scols=['width','bank','p','policy','capacity'];kcols=['steps','reflections','mask','writes']
joint=defaultdict(lambda:np.zeros(7))
inputs=[read(e,'paths.csv') for e in ['T245','T246','T247','G308']]
forecast={tuple(r[k] for k in scols+kcols):float(r['midpoint']) for r in read('T246','forecast.csv')}
for records in zip(*inputs,strict=True):
    r=records[0]; setting=tuple(r[k] for k in scols);word=r['history'];p=float(r['probability'])
    assert all((tuple(s[k] for k in scols),s['history'])==(setting,word) for s in records)
    out=joint[setting];out[0]+=p
    if r['read']=='0':continue
    out[1]+=p
    out[2]+=p*all(float(s['radius'])<=.01 for s in records)
    out[3]+=p*all(float(s['error'])<=.01 for s in records)
    n=min(int(r['capacity']),len(word))
    for i in range(n):
        k=setting+(r['steps'],r['reflections'],str(int(r['mask'])^(1<<i)),r['writes'])
        if k not in forecast:out[4]+=p/n
        elif abs(forecast[k]-float(records[1]['truth']))>.01:out[5]+=p/n
        else:out[6]+=p/n
write('joint-and-noise.csv',scols+['launch','funded','guaranteed_all_four','correct_all_four','flip_rejected','flip_accepted_wrong_spin','flip_accepted_correct_spin'],[(*k,*v) for k,v in sorted(joint.items())])
