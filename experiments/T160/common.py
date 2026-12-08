from pathlib import Path
import csv,json,hashlib,math
def get(p):return json.loads(Path(p).read_text())
def table(p,rr):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rr[0],lineterminator='\n');w.writeheader()
  for r in rr:w.writerow({k:format(float(v),'.14g') if isinstance(v,(float,complex)) or type(v).__module__.startswith('numpy') else v for k,v in r.items()})
def read(p):
 with open(p,newline='') as f:return list(csv.DictReader(f))
def source():
 v=get('source-meter.json')
 assert v['schema']=='b51-source-meter-v1' and v['work_quanta']==4
 assert v['raw_sha256']=='8a0b3697d139636f9b7792d678502f5a07dd86120b8ee7625f36993fbb8bb54c'
 return v['fit']['energy_per_quantum'],v['fit']['sigma']
def strength(k,d):return 4*d['energy_fraction']*d['R0']*d['c']**2*k
# Absolute tolerances use the units named below, before rounding.
metric={
 'phase_rad':('rad',.01),'signal_re':('unit phasor',.01),'signal_im':('unit phasor',.01),'bright':('per atom',.01),
 'mech_x':('normalized displacement',.01),'mech_y':('normalized velocity',.01),'optical_nrad':('nrad',.01),
 'optical_re':('unit fringe',.01),'optical_im':('unit fringe',.01),
 'extension_nm':('nm',.1),'period_ns':('ns',.3),'roundtrip_as':('attoseconds',.7),'light_residual_1e33':('10^-33 s',.15),
 'excited_on':('per launch',.01),'excited_final':('per launch',.01),'first_work':('kBTref',.01),'recover_work':('kBTref signed to source',.01),
 'total_work':('kBTref',.01),'bath_gain':('kBTref',.01),'matter_gain':('kBTref',.01),'fluctuation':('kBTref squared',.01),
 'G_atom':('10^-11 m^3 kg^-1 s^-2',2.)}
