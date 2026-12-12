# Generate the stabilized variant from the archived baseline. Fail on target drift.
from pathlib import Path
p=Path('evolve.cpp').read_text()
for old,new in [
('if(argc!=10)', 'double mass=atof(argv[10]),beta=2/sqrt(3.); if(argc!=11)'),
('double E2=', 'double extra=pow(mass*(1-exp(-beta*v.x))/beta,2); double E2='),
('g.kin+g.V)', 'g.kin+g.V+extra)'),
('scalar+=cell*r*r*g.f*(v.y*v.y+g.dx*g.dx);','scalar+=cell*r*r*(g.f*(v.y*v.y+g.dx*g.dx)+extra);'),
('s*g.V+b*electric','s*g.V+b*electric-mass*mass*(1-exp(-beta*v.x))*exp(-beta*v.x)/beta')]:
    assert p.count(old)==1
    p=p.replace(old,new)
Path('variant.cpp').write_text(p)
