"""Replay the three provisional studies which duplicated historical comparisons."""
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'tools'))
from replay_original_archive import replay
for line in (here/'verification-sha256.txt').read_text().splitlines():
    checksum,name=line.split('  ',1)
    row=replay(here/name,checksum)
    print(name,len(row['regenerated_files']),'regenerated outputs; verification only')
