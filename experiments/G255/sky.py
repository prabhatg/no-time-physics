"""Spectral aging benchmark and independent static exterior clock/length checks."""
import math
from itertools import product

# Blondin et al. 2008, Table 3, all high-redshift rows. z, age rate, standard error.
SN=[('1996bj',.574,.527,.369),('1997ex',.361,.745,.076),('2001go',.552,.652,.062),
    ('2002iz',.427,.655,.089),('b027',.315,.823,.092),('2003js',.363,.718,.082),
    ('04D2an',.621,.567,.341),('2006mk',.475,.753,.060),('2006sc',.357,.619,.121),
    ('2006tk',.312,.835,.181),('2007tg',.502,.687,.102),('2007tt',.374,.718,.108),
    ('2007un',.283,.759,.135)]

def rod_primitive(r,s):
    return math.sqrt(r*(r-s))+s*math.log(math.sqrt(r)+math.sqrt(r-s))

def forward(key,s,r,R,flat_space=False):
    inner=math.sqrt(1-s/r)
    if key=='rate':return inner/math.sqrt(1-s/R)-1
    if key=='rod':return 0. if flat_space else rod_primitive(R,s)-rod_primitive(r,s)-(R-r)
    if flat_space:
        # Lapse retained while the radial metric coefficient is forced to unity.
        return inner*(rod_primitive(R,s)-rod_primitive(r,s))-(R-r)
    return inner*((R-r)+s*math.log((R-s)/(r-s)))-(R-r)

def midpoint(key,s,r,R,n=2048):
    # Meter reads the relative shift to a matched empty-source experiment.
    if key=='rate':
        low=math.sqrt(1-s/r)*10000
        high=math.sqrt(1-s/R)*10000
        return low/high-1
    dr=(R-r)/n
    integ=0
    for j in range(n):
        lapse=math.sqrt(1-s/(r+(j+.5)*dr))
        length=dr/lapse
        integ+=length if key=='rod' else length/lapse
    if key=='radar': integ*=math.sqrt(1-s/r)
    return integ-(R-r)

def run(eid,mode):
    rows=[]
    if eid=='T190':
        for name,z,rate,se in SN:
            for rule,exponent in [('stretch',1.),('static',0.),('mild_stretch',.85)]:
                val=(1+z)**(-exponent) if mode=='predict' else rate
                rows.append((name,rule,'spectral_rate',val,2*se))
        return rows
    keys={'T191':['rate'],'G253':['rod'],'G254':['radar'],'G255':['rate','radar','rod']}[eid]
    for base,stored,heat,r,R in product((0.,.8),(.0,.6),(.0,.4),(5.,7.),(11.,16.)):
        # Inputs to the settled static exterior: enclosed ADM-equivalent energy
        # increments. Three labeled preparations: retain heat, export heat, dark.
        for boundary in ('retained','exported'):
            enclosed=base+stored+(heat if boundary=='retained' else 0.)
            for rule in ('exterior','flat_space','omit_heat'):
                s=.8*(base+stored) if rule=='omit_heat' and mode=='predict' else .8*enclosed
                for key in keys:
                    val=(forward(key,s,r,R,rule=='flat_space') if mode=='predict' else midpoint(key,s,r,R))
                    rows.append((f'{base}-{stored}-{heat}-{r}-{R}-{boundary}',rule,key,val,.01))
    return rows
