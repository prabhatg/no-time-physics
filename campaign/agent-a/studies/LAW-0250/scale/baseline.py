# Same equations and endpoint, relax absolute tolerance of l only to test slow replay
from pathlib import Path
src=Path('scale_b.py').read_text()
exec(src.replace('atol=1e-22','atol=[1.e-22,1.e-22,1.e-22,1.e-17,1.e-22]').replace('0.107,0.07,0.05','0.107,0.07,0.064,0.06,0.05').replace('%.2e','%.11e'))
