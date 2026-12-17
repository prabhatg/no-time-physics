# Low calibration from LAW-0253/low/pivot.log. Change the actual pulse and seed units.
from pathlib import Path
for a in ['initial','area']:
 Path('low'+a+'.cpp').write_text(Path(a+'.cpp').read_text().replace('mi=10.7819495619,V=1180484.28888,G=1500.', 'mi=.0950096246829,V=7204.3160519,G=11.'))
Path('other.py').write_text(Path('plane.py').read_text().split("if __name__")[0].replace('./initial.so','./lowinitial.so').replace('./area.so','./lowarea.so').replace('10.7819495619','.0950096246829').replace('1180484.28888','7204.3160519').replace('1500**2','11**2'))
