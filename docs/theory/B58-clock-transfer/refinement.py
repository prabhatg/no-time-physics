"""Exploratory refinement after the registered eight-interval test."""
import json
from bounds import interval,raw_telemetry
from transfer import histories,write
fit=json.load(open('source-tomography.json'))['fit']
rows=[]
for (world,route),paths in sorted(histories('source-profile.csv','local_elapsed').items()):
    for n in (16,32,64):
        for band in ('ideal','conversion_box'):
            kr=fit['kappa_bounds'] if band=='conversion_box' else [.00572]*2
            fr=fit['trap_bounds'] if band=='conversion_box' else [.5]*2
            bound=0.
            for w,p in paths:
                a=interval(raw_telemetry(p,n,kr[0],fr[1]))[0]
                b=interval(raw_telemetry(p,n,kr[1],fr[0]))[1]
                bound+=w*(b-a)/2
            rows.append(dict(world=world,route=route,gates=n,band=band,phase_halfwidth=bound,fringe_radius_bound=bound))
write('refinement.csv',rows)
