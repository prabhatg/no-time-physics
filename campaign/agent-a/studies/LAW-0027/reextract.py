"""Verify both original ordinate extractions and the abscissae from a user-supplied source PDF."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("primary_pdf", type=Path)
    a = p.parse_args()
    root = Path(__file__).resolve().parent
    pdf = a.primary_pdf.resolve()
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != "e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b":
        p.error("The source PDF differs from the recorded NIST revision")
    steps = [("abscissae.py","velocities.csv"),
             ("readers/one/measure.py","readers/one/reader.json"),
             ("readers/two/measure.py","readers/two/reader.json")]
    for script, output in steps:
        data = subprocess.check_output([sys.executable,str(root/script),str(pdf)], cwd=root)
        if data != (root/output).read_bytes():
            raise ValueError(f"Extraction bytes differ: {output}")
        print("PASS", output, hashlib.sha256(data).hexdigest())
