import csv
import cmath
import itertools
import math
import sys
from fractions import Fraction
import material
import powered
def write(name,header,rows):
    with open(name,'w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n');writer.writerow(header)
        for row in rows:writer.writerow([format(v,'.12g') if isinstance(v,float) else v for v in row])
def branches():
    for d,w in ((.33,.6),(1.36,.4)):
        for j,p in ((1,.7),(2,.3)): yield d,j,w*p

keys=['rotor','doublet','fringe_real','fringe_imag','rod','exported_heat','bank_debit']
models=['weak_plus_width','third_transfer','instant_heat']
def predict(layout,world,rule,d,j):
    # Infer action from independent pilot variance, gain from the weak shots.
    width=(2*material.MASS*.9*material.CHI3*material.SCALES[world])**-.5
    chi=material.CHI3 if rule=='third_transfer' else 1/(2*material.MASS*.9*width**2)
    spec=powered.forecast_branch(layout,d,j,rule)
    a=spec['rotor']*material.fit(); b=spec['doublet']*material.fit()
    phase=a-b+.4*spec['heat']+(2*math.pi/2.8)**2*spec['stop']/(2*material.MASS*chi)
    return [a,b,math.cos(phase),math.sin(phase),spec['rod'],spec['heat'],spec['spent']]
def collect(layout,world,d,j):
    read=powered.evaluate_branch(layout,d,j)
    hbar=1/(material.CHI3*material.SCALES[world])
    storage=material.EFF/material.SCALES[world]
    a=storage*read['rotor']/hbar; b=storage*read['doublet']/hbar
    velocity=hbar*2*math.pi/2.8/material.MASS
    kin=.5*material.MASS*velocity**2
    atom=cmath.exp(1j*a)*cmath.exp(-1j*b)*cmath.exp(.4j*read['heat'])
    atom*=cmath.exp(1j*kin*read['stop']/hbar)
    return [a,b,atom.real,atom.imag,read['rod'],read['heat'],read['spent']]
def main():
    prediction=sys.argv[1]=='forecast'; out=[];raw=[]
    if not prediction:
        with open('forecast.csv') as f:
            predictions={(r['case'],r['rule'],r['reading']):float(r['value']) for r in csv.DictReader(f)}
    for L,B,v,world in itertools.product((1.65,2.68),(.31,.90),(.22,.39),('A','B')):
        layout=(L,B,v,1);label=f'{L}/{B}/{v}/{world}'
        for rule in models if prediction else ['observed']:
            summed=[0.]*7
            for d,j,p in branches():
                vals=predict(layout,world,rule,d,j) if prediction else collect(layout,world,d,j)
                if not prediction: raw.append((label,d,j,p,*vals))
                summed=[a+p*b for a,b in zip(summed,vals)]
            for key,val in zip(keys,summed):
                if prediction:out.append((label,rule,key,val))
                else:
                    for candidate in models:
                        y=predictions[label,candidate,key]
                        out.append((label,candidate,key,y,val,abs(y-val),int(abs(y-val)<=.01)))
    if prediction:
        write('forecast.csv',['case','rule','reading','value'],out)
        write('depletion-forecast.csv',['hold','A_increment','B_increment','rod_increment','rotor_increment','doublet_increment'],[(t,0,0,0,.73*t,.51*t) for t in (.4,1.7)])
    else:
        write('joint-scores.csv',['case','rule','reading','prediction','observed','error','pass'],out)
        write('joint-launches.csv',['case','delay','opportunity','weight',*keys],raw)
        atoms=[]
        for span in (Fraction(2,5),Fraction(17,10)):
            osc=[0,0];clock=[0.,0.]
            for _ in range(100):
                clock[0]+=.73*float(span)/100; clock[1]+=.51*float(span)/100
            exact=[span*Fraction(k,100) for k in (73,51)]
            assert all(abs(c-float(e))<1e-12 for c,e in zip(clock,exact))
            atoms.append((str(span),*osc,0,*clock,*map(str,exact)))
        write('depletion-check.csv',['hold','A','B','spring','rotor','doublet','exact_rotor','exact_doublet'],atoms)
if __name__=='__main__':main()
