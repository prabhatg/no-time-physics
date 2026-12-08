"""Local short loop count from coherent histories, including unsorted launches."""
import csv,json
import numpy as np
from pathlib import Path
from single import main as single
def main():
 single();cfg=json.loads(Path('loop-source.json').read_text());k=cfg['kappa']
 # Selected endpoint links (-1,0). Prepare (0,0) + (-1,+1), then split.
 # The relative i is a calibrated phase plate. A balanced recombiner gives ± records.
 a=np.exp(-.5j*k);b=1j*np.exp(-1.5j*k)
 probs=[abs(a+b)**2/8,abs(a-b)**2/8,.5]
 rng=np.random.default_rng(cfg['seed']);counts=rng.multinomial(cfg['launches'],probs)
 with open('loop-counts.csv','w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['terminal','launches'])
  w.writerows(zip(['selected_plus','selected_minus','other_links'],counts))
if __name__=='__main__':main()
