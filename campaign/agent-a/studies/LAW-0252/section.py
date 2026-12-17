from pathlib import Path
s=Path('plasma.cpp').read_text().replace('double t=0,dt=', 'long double t=0;double dt=').replace('stop-t,on?', 'double(stop-t),on?').replace('dt>1e-14','dt>1e-22').replace('double vals[]={t,','double vals[]={double(t),')
s=s.replace('if(t>=next&&','if(z[7]*den>=1)break;\n    if(t>=next&&')
Path('section.cpp').write_text(s)
