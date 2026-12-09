"""Retrospective pion benchmark, supplemental to the frozen 50 experiments."""
import csv,math
me,mm,mp=.51099895,105.65838,139.57039  # Rounded masses in MeV/c^2.
phase=((mp**2-me**2)/(mp**2-mm**2))**2
tree=(me/mm)**2*phase
observed=1.2344e-4;err=math.hypot(.0023,.0019)*1e-4
with open('pion-comparison.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['model','ratio','PIENU','sigma_exp','sigma_theory','absolute_residual_over_combined_sigma'])
    for name,R,s in [('phase_space_only',phase,0.),('tree_helicity',tree,0.),('published_radiative_SM',1.2352e-4,.0002e-4)]:
        w.writerow([name,*[format(v,'.11g') for v in (R,observed,err,s,abs(observed-R)/math.hypot(s,err))]])
