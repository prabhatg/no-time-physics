"""Replay independently from the registered published summaries. Optional primary-source extraction."""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--target-pdf',type=Path)
a=p.parse_args()
with tempfile.TemporaryDirectory() as name:
    work=Path(name)
    for path in root.iterdir():
        if path.is_file() and path.name != 'history.bundle':shutil.copy2(path,work/path.name)
    def run(args):
        subprocess.run([sys.executable,*map(str,args)],cwd=work,check=True)
    def verify(name):
        if (root/name).read_bytes()!=(work/name).read_bytes():raise RuntimeError(name)
        print('PASS',name)
    if a.target_pdf:
        run(['extract.py',a.target_pdf.resolve(),'measurement.json']);verify('measurement.json')
    run(['forecast.py']);verify('forecast.json')
    run(['score.py','measurement.json','score.json']);verify('score.json')
    run(['plot.py']);verify('figure.svg')
