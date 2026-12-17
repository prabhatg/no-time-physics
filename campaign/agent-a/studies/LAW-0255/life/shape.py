from pathlib import Path
s=Path('trace.cpp').read_text()
s=s.replace('double decay=2*a*gam*scale*D;', '''// Negative input flag selects an equal-mean two-stage cascade.
  double rate=fabs(gam),u=2*rate*W1;
  double decay=2*a*rate*scale*D*(gam<0?2*u/(1+u):1.);''')
s=s.replace('-sin(x)*source,cos(x)*source','a,0.').replace('  double source=acc+q;','')
Path('flow.cpp').write_text(s)
