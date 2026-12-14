from pathlib import Path
src=Path('second.cpp').read_text()
for x in ['Aseries','U','want','T']:
 src=src.replace(x+'[6]',x+'[7]')
src=src.replace('n<=5','n<=6').replace('n<5','n<6').replace('n=5;n>=1','n=6;n>=1')
src=src.replace('vector<Op>{{"X0"', 'vector<Op>{{"Y1",{5,6,7},11,{}},{"X0"')
Path('eta.cpp').write_text(src)
