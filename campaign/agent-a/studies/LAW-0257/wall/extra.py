from pathlib import Path
src=Path('test.py').read_text().split('for n in [48,72]:')[0]
exec(src.replace(" if mode=='sphere':", " if mode=='ripple':d=abs(x)-15-3*np.cos(2*np.pi*y/60)*np.cos(2*np.pi*z/60)\n if mode=='sphere':"))
for n in (48,72):
 trial('sphere',n,sub=16)
 trial('ripple',n,.15)
trial('slab',48,.015)
