"""Apply the existing release prescription to the two exploratory final spectra."""
from pathlib import Path
code=Path('released.py').read_text().split("print('log10 BF")[0]
exec(code.replace("summary.log","last.log").replace("splitlines()[1:]","splitlines()"))
